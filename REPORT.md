# Canyon View RFI analysis

The October 30, 2026 export contained 250 RFIs. The source inventory was 221 closed, 17 open, and 12 void. Excluding the 12 void entries leaves 238 submissions for analysis. The 221 closed RFIs averaged **8.40 calendar days** to answer.

## Response time

Structural was the fastest discipline at **5.17 days** across 35 closed RFIs. Fire Protection was the slowest at **11.26 days** across 19. By assignee, the Structural Engineer averaged **4.97 days** across 33 RFIs, and the Owner averaged **17.25 days** across 8. The discipline and assignee groups measure different things. For example, a Structural RFI can be assigned to the Owner.

![Average calendar days to answer by discipline](outputs/avg_days_by_discipline.png)

[Response by discipline](outputs/response_by_discipline.csv) · [Response by assignee](outputs/response_by_assigned_to.csv)

## Overdue open RFIs

**13 of 17 open RFIs** were past due on October 30, 2026. An open RFI counts as past due when its required date is earlier than the export date. The oldest was **RFI-079**, due April 2 and **211 days overdue**. The full list is sorted by days overdue, oldest first. [Overdue open RFIs](outputs/overdue_open_rfis.csv)

## Monthly submissions

The 238 non-Void submissions span November 2025 through October 2026. **May 2026 was the busiest month**, with 32 submissions. [Monthly submission counts](outputs/monthly_submissions.csv)

## Duplicate check

The source log had no repeated RFI IDs and no identical rows. It had **19 pairs** with matching subject text within 14 calendar days, including same-day submissions. RFI-034 and RFI-035 share a date, submitter, and subject, making them a strong pair for manual review. RFI-044 and RFI-047 have the same submitter and slab joint layout subject five days apart. The earlier one was void, so the second may have replaced it. On a live project, compare the full questions, drawing references, locations, and revision history before deciding. [Possible duplicate pairs](outputs/possible_duplicate_questions.csv)

## Reproduce and verify

With the packages in `requirements.txt` installed, run `python rfi_analysis.py`. The script reads the original CSV and writes its results to `outputs/`.

For the Structural check, open the CSV in Excel, enter `days` in M1, and fill `=IF(I2="","",I2-B2)` from M2 through M251. Format column M as a number. Use `=AVERAGEIFS(M2:M251,C2:C251,"Structural",J2:J251,"Closed")`. The 35 matching rows total 181 calendar days, so the average is 5.17142857 days.

## Which three overdue RFIs should go first at the OAC meeting?

At Canyon View’s October 30, 2026 owner–architect–contractor (OAC) meeting, I would escalate **RFI-139, RFI-243, and RFI-248**. The age-only ranking would instead select **RFI-079, RFI-093, and RFI-124**. All three choices change when the ranking accounts for recorded impacts and priority.

I ranked the 13 overdue open RFIs by claimed schedule-impact days (most first), then whether the log recorded a cost impact of Yes, then priority (High, Medium, Low), then calendar days overdue (most first). RFI ID breaks ties. All 13 show zero claimed schedule-impact days. I treated TBD as unresolved and kept it visible in the comparison. This is a meeting-triage rule. The project team would still need to check the work sequence and confirm the impacts.

| Escalation rank | RFI and subject | Assigned to | Days overdue | Priority | Recorded cost | Reason |
| ---: | --- | --- | ---: | --- | --- | --- |
| 1 | RFI-139, VAV box access clearance in Room 425 | MEP Engineer | 149 | Medium | Yes | An older cost-flagged issue. Ask for a clearance decision and a cost estimate. |
| 2 | RFI-243, receptacle heights in Exam 104 | MEP Engineer | 1 | Low | Yes | The cost flag moves it up despite its recent due date. Ask what work or cost is affected. |
| 3 | RFI-248, window sill height in Room 334 | Architect | 1 | High | TBD | The sole High-priority overdue item. Ask for the height decision and clarification of the cost flag. |

The oldest-first list would start with **RFI-079 (211 days)**, **RFI-093 (190 days)**, and **RFI-124 (163 days)**. I would still follow up on these aged items and ask whether any is blocking scheduled work. RFI-124 warrants a check against the earlier fire riser room clearance RFIs.

Run `python rfi_analysis.py` and then `python escalation_analysis.py` to reproduce the [comparison of all 13 overdue RFIs](outputs/overdue_escalation_comparison.csv). For an independent check, find RFI-139 in the original CSV. Its required date is June 3, 2026. In Excel, `=DATE(2026,10,30)-DATE(2026,6,3)` should return **149**. The same row shows Medium priority and Yes for cost impact.
