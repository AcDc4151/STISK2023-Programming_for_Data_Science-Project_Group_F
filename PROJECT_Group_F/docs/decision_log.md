# Decision log

Record every decision that changes the data, the method or the scope, and every piece of instructor or peer feedback and what you did with it. Newest at the bottom.

| Date | Decision or feedback | Options considered | What we chose and why | Who |
|---|---|---|---|---|
| 02 Dec 2026 | Main dataset | Other DOSM and World Bank datasets; formal_wages | formal_wages from DOSM: public, CC BY 4.0, direct CSV link, 972 rows and 6 columns | Role 1: HO JIA SYUEN |
| 02 Dec 2026 | Study period | Manual upload; 2020–2025; the whole file | January 2022 to June 2026: this is all the file contains | Role 1: HO JIA SYUEN |
| 02 Dec 2026 | Employee counts are rounded to the nearest hundred until December 2025 | Compare counts across all months; avoid comparing them | Use wages as the main measure and do not compare employee counts across the two periods | Role 1: HO JIA SYUEN |
| 03 Dec 2026 | Represent demographic groups in the cleaned dataset | Create generic dimension/group columns; keep original demographic columns | Kept the original sex, ethnicity and age columns because they are clearer and already support all planned analyses and visualisations. | Role 2: DING LEE ROU |
| 03 Dec 2026 | Standardise demographic labels | Keep original labels; standardise labels during cleaning | Standardised labels to lowercase and removed whitespace so grouping and filtering remain consistent. | Role 2: DING LEE ROU |
| 03 Dec 2026 | Convert date values from text to datetime values | Keep dates as text; convert to datetime | Convert dates to datetime because yearly and monthly analyses require date operations. | Role 2: DING LEE ROU |
| 03 Dec 2026 | Create year and month fields | Extract fields during analysis only; create fields during cleaning | Added year and month during cleaning to simplify later analysis and visualisation steps. | Role 2: DING LEE ROU |
| 03 Dec 2026 | Store demographic variables as categories | Keep as text; convert to category | Converted sex, ethnicity and age to category type because they contain a limited set of repeated values and are frequently grouped. | Role 2: DING LEE ROU |
| xx Dec 2026 | Graph plan | Three graphs; five graphs | 	Five graphs (one per member) covering trend, comparison, distribution and relationship, as the brief required. | Team |
