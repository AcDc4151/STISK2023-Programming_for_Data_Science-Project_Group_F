# Contribution statement: `HO JIA SYUEN` (`312523`)

**Role:** Role 1: Data Lead

**My graph or panel:** Graph 1: Median Monthly Wage Trends by Gender

## What I built

I wrote the `SOURCES` entry in `fetch_data.py` to download the DOSM wage dataset and record its source, licence, retrieval date and SHA-256 checksum in `MANIFEST.json`. I also prepared the project proposal and data card. For Graph 1, I contributed to the line chart design and plotting logic. The final implementation uses `gender_monthly()` in `src/analyse.py` and `plot_gender_wage_trend()` in `src/visualise.py`.

## My graph or panel

My graph answers Questions 1 and 2 by showing monthly wage trends and differences between male and female employees. I chose a line chart because it displays changes over time and allows direct comparison between genders. I rejected a yearly bar chart because it hides monthly fluctuations. From January 2022 to June 2026, male median wages increased from RM2,600 to RM3,000, while female median wages increased from RM2,527 to RM2,964. Male median wages were higher throughout all 54 months.

## What I reviewed

I reviewed Member 2's `src/load_check.py` and `src/clean.py`. All seven validation checks passed, and all 972 records were retained after cleaning. I found no issues requiring further correction.

## A decision I can defend

I initially considered displaying overall median wages with a 12-month moving average. However, comparing male and female wage trends better supports both research questions. One limitation is that group-level median wages cannot explain individual salary differences or establish their causes.