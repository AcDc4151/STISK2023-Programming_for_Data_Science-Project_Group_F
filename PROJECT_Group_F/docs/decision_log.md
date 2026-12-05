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
| 05 Dec 2026 | Which rows answer RQ1 and RQ2 | Average the demographic rows ourselves; use the published total rows | RQ1 uses sex=both, ethnicity=overall, age=overall. RQ2 uses male and female with ethnicity=overall and age=overall. Medians of subgroups cannot be averaged into a correct overall median. | Role 3: HENG JING HOE |
| 05 Dec 2026 | Summary of many monthly medians | Mean; median | Median of the monthly medians as the typical value, because December values stand above November in every full year. Mean, standard deviation, minimum and maximum are also saved. This is not the median wage of all workers over the period. | Role 3: HENG JING HOE |
| 05 Dec 2026 | Comparing 2026 (January to June) with earlier years | Compare full-year figures; compare the same months | Compare the same months in every year, and June with June for the overall change, so the part-year and the December rise do not distort the result. | Role 3: HENG JING HOE |
| 05 Dec 2026 | Definition of the gender gap | RM only; % of female median; % of male median | Gap = male median minus female median (RM), also as % of the male median. Computed month by month, then summarised. | Role 3: HENG JING HOE |
| 05 Dec 2026 | Graph 3 design | Plain box plot; violin plot; box plot with every month shown | Box plot with all monthly points, hatching and different markers. The y-axis does not start at zero (a box plot shows position and spread, not bar length) and a note on the graph says so. | Role 3: HENG JING HOE |
| 05 Dec 2026 | Relationship between male and female medians | Correlation of levels only; also correlation of month-to-month changes | Report both, because a shared upward trend inflates the correlation of levels. | Role 3: HENG JING HOE |
| 05 Dec 2026 | Inflation | Adjust with a second CPI dataset; report nominal wages | Report nominal wages and say so, to keep the project to one dataset. | Role 3: HENG JING HOE |
| 05 Dec 2026 | Checking the numbers | Read through the tables by eye; recompute independently | src/verify.py recomputes key results from the raw file with the Python standard library and stops the pipeline on any mismatch. | Role 3: HENG JING HOE |
