# Data Quality Log

Every decision about the data goes here, with the date and the reason.

## 2026-12-04: Raw load

Loaded 7 Kaggle CSVs into schema `raw` in database `homecredit`. All columns stored as text, no cleaning applied. Loader: `python/load_data.py`.

| Table | Rows loaded |
|---|---|
| application_train | 307,511 |
| previous_application | 1,670,214 |
| bureau | 1,716,428 |
| bureau_balance | 27,299,925 |
| POS_CASH_balance | 10,001,358 |
| credit_card_balance | 3,840,312 |
| installments_payments | 13,605,401 |

Row counts match the published Home Credit Default Risk table sizes.

## Decisions

| Date | Decision | Reason |
|---|---|---|
| 2026-12-04 | `application_test.csv` not loaded | No `TARGET` column, so it can't be used for segments, scoring or the simulator. Keeping it out also prevents accidental leakage. |
| 2026-12-04 | `sample_submission.csv` not loaded | Kaggle submission template, not data. |
| 2026-12-04 | `HomeCredit_columns_description.csv` not loaded | Data dictionary, not data. Read in Pandas when needed. File is cp1252-encoded, not UTF-8. |
| 2026-12-04 | All raw columns loaded as text | A bad value in a numeric column would fail the whole load. Types are cast in `staging`, where failures can be logged. |