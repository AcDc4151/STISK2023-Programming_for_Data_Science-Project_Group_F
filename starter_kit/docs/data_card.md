# Data card

Owner: `<HO JIA SYUEN 312523, role 1>`. Reviewed by: `<Ding Lee Rou, role 2>`. Keep it to about one page. It describes the data you used, not your findings.

## 1. Provenance

| Dataset | Publisher | Link | Licence | Download |
|---|---|---|---|---|
| Monthly Formal Sector Wages by Sex, Ethnicity & Age | Department of Statistics Malaysia (DOSM) | https://data.gov.my/data-catalogue/formal_wages | CC BY 4.0 |https://storage.dosm.gov.my/labour/formal_wages.csv |

## 2. What one row is

Raw file (data/raw/formal_wages.csv): the number of formal-sector employees and their median monthly wage (RM) for one month and one demographic group. The group is the overall total, one sex, one ethnic group or one age group.

Processed file (data/processed/formal_wages_cleaned.csv): written by src/clean.py. Its row description is added by the cleaning lead once the cleaning is final.


<!-- For each raw file and for data/processed/<file>.csv: "one row is ..." -->

## 3. Coverage

- Time period: January 2022 to June 2026 (for the downloaded CSV).
- Frequency: Monthly.
- Number of rows: 972.
- Number of columns: 6.
- Population: Malaysian citizens working in the formal sector.
- Geographic coverage: Malaysia.

<!-- Time period, places, groups; how many rows; anything missing from the coverage (gaps, years, states). -->

## 4. Fields used

| Column | Meaning | Type and unit |
|---|---|---|
| date | Month of observation | Date |
| sex | Sex category | Categorical |
| ethnicity | Ethnic group | Categorical |
| age | Age group | Categorical |
| employees | Number of formal employees | Integer |
| wages_median | Median monthly wage | Integer, RM |

## 5. How the data were collected

The data are compiled from administrative records, primarily mandatory retirement savings contributions to the Employees Provident Fund (EPF) and social security contributions to the Social Security Organisation (SOCSO).

<!-- What the publisher says about how and why the data were collected. Quote the page if it helps. -->

## 6. Checks and problems found

| Check or problem | Evidence (number of rows, example) | What we did | Why |
|---|---|---|---|
| Missing values | 0 of 5,832 cells | load_check.py stops the pipeline if any appear | A gap would distort trends |
| Duplicates | 0 repeats of (date, sex, ethnicity, age) | Same file | A repeat would be counted twice |
| Dates | 54 months, 2022-01-01 to 2026-06-01, all day 1 | Format and validity checks | Needed for correct trends |
| Labels | sex 3 values, ethnicity 5, age 12, no stray spaces | Checked against allowed lists	 | Wrong labels would split groups |
| Number ranges | Lowest wage RM1,200; lowest employees 57,800; none ≤ 0 | Positive-value check | Catches impossible values |
| One dimension at a time | 18 groups × 54 months; no row varies two dimensions | Check that stops the pipeline; one dimension per graph | Mixing would double-count |
| Rounded employee counts | 2022–2025 are multiples of 100; 107 of 108 rows for 2026 are not | Documented only | Periods are not like for like |
| Uneven monthly wages | RM2,764 (Nov 2024) then RM3,045 (Dec 2024) | Report trends over many months | One month can mislead                              |

## 7. Limits and fair use

- What this data **can** support:  
-Analysing monthly and yearly trends in median wages within Malaysia's formal sector from January 2022 to June 2026.
-Comparing median monthly wages between male and female employees.
-Comparing median wages across different ethnic groups, including Bumiputera, Chinese, Indian and other groups.
-Examining wage differences among different age groups.
-Identifying changes and patterns in median wages over the observation period.
-Comparing the number of formal employees across the available demographic categories.


- What this data **cannot** support (causes, individuals, places or times it does not cover):
-Explaining the actual causes of wage differences, such as education level, occupation, working experience, working hours or job position, because these variables are not included.
-Making conclusions about individual employees because the dataset contains aggregated demographic information rather than individual employee records.
-Analysing combined demographic groups, such as Chinese females aged 25-29, because sex, ethnicity and age are provided as separate breakdowns.
-Representing the wages of all workers in Malaysia because the dataset focuses on Malaysian citizens in the formal sector and does not cover all types of employment.
-Making conclusions about informal workers, self-employed individuals, gig workers and unpaid family workers.
-Making comparisons at state, district or city level because geographical breakdowns are not provided.
-Making conclusions about daily or hourly wages because the dataset reports monthly median wages.
-Predicting future wage trends with certainty based only on historical observations.


- Personal or sensitive information, and how it was handled: 
-The dataset contains demographic information such as sex, ethnicity and age groups, which may be considered sensitive demographic characteristics. However, the dataset provides aggregated statistical information rather than identifiable individual employee records.
-It does not contain personal identifiers such as employee names, identification numbers, contact details or residential addresses.
-The analysis uses only aggregated wage and employee-count information for demographic comparisons. No attempt was made to identify individual employees or infer personal information.
-The original dataset was kept unchanged, and only the necessary variables were used for data cleaning, analysis and visualisation. The findings are presented at group level to protect individual privacy and avoid misleading conclusions about specific demographic groups.