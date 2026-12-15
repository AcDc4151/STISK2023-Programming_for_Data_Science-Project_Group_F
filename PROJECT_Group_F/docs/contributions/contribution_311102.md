# Contribution statement: `DING LEE ROU` (`311102`)

**Role:** `Role 2: Cleaning lead`  
**My graph or panel:** `Graph 2: Gender Wage Gap by Year`

## What I built

I handled data validation and cleaning.

In src/load_check.py, I implemented checks for required columns, missing values, date validity, demographic categories, duplicates, and positive employee and wage values. The pipeline stops if a check fails, preventing invalid data from entering later analysis stages.

In src/clean.py, I standardised column names and demographic labels, converted dates, created year and month fields, set demographic variables as categorical data, and exported the cleaned dataset.

I also developed Graph 2, a bar chart showing the yearly gender wage gap among Malaysian citizens employed in the formal sector.


## My graph or panel

My graph contributes to Question 2 by focusing on the gender wage gap. It is a bar chart that compares yearly median wage gap values by gender. I considered a line chart, but the graph compares yearly summaries rather than monthly changes. 

The graph shows that the gap was highest in 2023 at RM100. It decreased from RM91 in 2022 to RM55.50 in 2026, while 2024 and 2025 both recorded RM82. The gap remained positive, meaning male median wages were consistently higher. Each year uses January to June data to ensure a consistent comparison.


## What I reviewed

I reviewed Role 1’s data acquisition documentation and data card, checking the source, coverage, field descriptions, data quality checks and limitations. I found that the processed dataset description needed updating to reflect the final cleaning process, so I revised the data card.


## A decision I can defend

I kept the original sex, ethnicity and age columns instead of generic dimension and group columns. This made filtering, validation and analysis clearer. A limitation is that combined demographic analyses may require additional data restructuring.