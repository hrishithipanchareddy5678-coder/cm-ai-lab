"""Rank the overdue RFI export for an owner–architect–contractor meeting."""
import pandas as pd

from rfi_analysis import OUT


def main():
    # Generate this table with rfi_analysis.py before running the comparison.
    overdue = pd.read_csv(OUT / "overdue_open_rfis.csv")
    age_order = overdue.sort_values(["days_overdue", "rfi_id"], ascending=[False, True]).copy()
    age_order["age_only_rank"] = range(1, len(age_order) + 1)

    # Put claimed schedule days first, then recorded cost impact, priority, and age.
    age_order["has_recorded_cost_impact"] = age_order["cost_impact"].eq("Yes")
    age_order["priority_order"] = age_order["priority"].map({"High": 3, "Medium": 2, "Low": 1})
    ranked = age_order.sort_values(
        ["schedule_impact_days", "has_recorded_cost_impact", "priority_order", "days_overdue", "rfi_id"],
        ascending=[False, False, False, False, True],
    ).copy()
    ranked["escalation_rank"] = range(1, len(ranked) + 1)
    ranked[[
        "escalation_rank", "age_only_rank", "rfi_id", "subject", "assigned_to",
        "priority", "date_required", "days_overdue", "cost_impact", "schedule_impact_days",
    ]].to_csv(OUT / "overdue_escalation_comparison.csv", index=False)
    print("Escalation shortlist:", ", ".join(ranked["rfi_id"].head(3)))
    print("Age-only shortlist:", ", ".join(age_order["rfi_id"].head(3)))


if __name__ == "__main__":
    main()
