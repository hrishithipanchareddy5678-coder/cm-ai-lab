"""Build tables and a chart for the Canyon View RFI log."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
AS_OF = pd.Timestamp("2026-10-30")
DATE_COLUMNS = ["date_submitted", "date_required", "date_answered"]


def load_log():
    return pd.read_csv(ROOT / "rfi_log.csv", parse_dates=DATE_COLUMNS)


def closed_with_days(log):
    # Only answered, closed RFIs contribute to response times.
    closed = log.loc[log["status"].eq("Closed") & log["date_answered"].notna()].copy()
    closed["days_to_answer"] = (closed["date_answered"] - closed["date_submitted"]).dt.days
    return closed


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    OUT.mkdir(exist_ok=True)
    log = load_log()
    active = log.loc[log["status"].ne("Void")]
    closed = closed_with_days(active)

    # Count answered RFIs and average their calendar-day durations.
    summaries = {}
    for group in ("discipline", "assigned_to"):
        summary = closed.groupby(group)["days_to_answer"].agg(
            answered_count="count", average_days="mean"
        ).sort_values("average_days", ascending=False)
        summary.to_csv(OUT / f"response_by_{group}.csv", float_format="%.2f")
        summaries[group] = summary

    # An open RFI is overdue only after its required date has passed.
    overdue = active.loc[
        active["status"].eq("Open") & active["date_required"].lt(AS_OF)
    ].copy()
    overdue["days_overdue"] = (AS_OF - overdue["date_required"]).dt.days
    overdue.sort_values(["days_overdue", "rfi_id"], ascending=[False, True]).to_csv(
        OUT / "overdue_open_rfis.csv", index=False
    )

    # Include months with zero submissions between the first and last month.
    months = active["date_submitted"].dt.to_period("M")
    monthly = months.value_counts().sort_index()
    if not monthly.empty:
        monthly = monthly.reindex(pd.period_range(monthly.index.min(), monthly.index.max(), freq="M"), fill_value=0)
    monthly.rename("submitted_count").to_csv(OUT / "monthly_submissions.csv", index_label="month")

    # Draw response times from longest to shortest, with values in days.
    data = summaries["discipline"]
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    bars = ax.barh(data.index, data["average_days"], color="#266D81")
    ax.invert_yaxis()
    ax.bar_label(bars, fmt="%.2f", padding=5)
    ax.margins(x=0.13)
    ax.set(title="Average RFI response time by discipline", xlabel="Calendar days")
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(OUT / "avg_days_by_discipline.png", dpi=165)
    plt.close(fig)

    print(f"Source rows: {len(log)}. Status inventory: {log['status'].value_counts().to_dict()}")
    print(f"Average response: {closed['days_to_answer'].mean():.2f} days.")
    print(f"Open and overdue: {len(overdue)}. Non-Void submissions: {monthly.sum()}.")


if __name__ == "__main__":
    main()
