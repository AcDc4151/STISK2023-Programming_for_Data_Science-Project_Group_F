# Data card

Owner: `<HO JIA SYUEN 312523, role 1>`. Reviewed by: `<DING LEE ROU, role 2>`. Keep it to about one page. It describes the data you used, not your findings.

## 1. Provenance

| Dataset | Publisher | Link | Licence | Downloaded (from MANIFEST.json) |
|---|---|---|---|---|
| Monthly Formal Sector Wages by Sex, Ethnicity & Age | Department of Statistics Malaysia (DOSM) | <https://data.gov.my/data-catalogue/formal_wages> (file: `storage.dosm.gov.my/labour/formal_wages.csv`) | CC BY 4.0 | 2026-12-01 |

The dataset is published by DOSM through the data.gov.my catalogue. Our analysis uses the version recorded in `MANIFEST.json`.

## 2. What one row is

- **Raw file (data/raw/formal_wages.csv):** the number of formal-sector employees and their median monthly wage (RM) for one month and one demographic group. The group is the overall total, one sex, one ethnic group or one age group.

- **Processed file (data/processed/formal_wages_cleaned.csv):** the number of formal-sector employees and their median monthly wage (RM) for one observation month and one demographic group, with standardised demographic labels and additional year and month fields for analysis.

## 3. Coverage

- Time period: January 2022 to June 2026 (for the downloaded CSV).
- Frequency: Monthly.
- Number of rows: 972.
- Number of columns: 6.
- Population: Malaysian citizens working in the formal sector.
- Geographic coverage: Malaysia.
- For 2026, only data from January to June are available.

## 4. Fields used

| Column | Meaning | Type and unit | Missing values | Notes |
|---|---|---|---|---|
| `date` | Month of observation | Date, YYY-MM-DD | none | First day of each month |
| `sex` | Sex category | Categorical | none | | 
| `ethnicity` | Ethnic group | Categorical | none | |
| `age` | Age group | Categorical | none | | 
| `employees` | Number of formal employees | Integer | none | Employees with multiple jobs are counted once |
| `wages_median` | Median monthly wage | Integer, RM | none | Wages include bonuses, commissions and allowances. |

## 5. How the data were collected

The data are compiled from administrative records, primarily mandatory retirement savings contributions to the Employees Provident Fund (EPF) and social security contributions to the Social Security Organisation (SOCSO).

## 6. Checks and problems found

| Check or problem | Evidence | What we did | Why |
|---|---|---|---|
| Missing values | 0 missing values | Added a validation check to stops the pipeline if any missing values appear | Missing data could distort summaries and comparisons |
| Duplicate records | 0 duplicate records | Added a validation check for duplicate records | Duplicate rows would be counted twice |
| Dates | First day of all 54 monthly observations | Added date-format and validation check | Required for accurate time-series analysis |
| Demographic labels | 3 sex categories, 5 ethnicity categories and 12 age categories | Checked against expected values and standardised labels during cleaning | Unexpected labels would split demographic groups |
| Number ranges | Lowest wage RM1,200; lowest employees 57,800; none ≤ 0 | Added positive-value checks | Catches invalid employee counts or wage values |
| Partial year 2026 | Data available from January to June only | Documented in the data card | 2026 should not be treated as a complete year |

## 7. Limits and fair use

- **Can support:**
  - Analysing monthly and yearly trends in median wages within Malaysia's formal sector from January 2022 to June 2026.
  - Comparing median monthly wages between male and female employees.
  - Comparing median wages across different ethnic groups, including Bumiputera, Chinese, Indian and other groups.
  - Examining wage differences among different age groups.
  - Identifying changes and patterns in median wages over the observation period.
  - Comparing the number of formal employees across the available demographic categories.


- **Cannot support:** 
  - Explaining the actual causes of wage differences, such as education level, occupation, working experience, working hours or job position, because these variables are not included.
  - Making conclusions about individual employees because the dataset contains aggregated demographic information rather than individual employee records.
  - Analysing combined demographic groups, such as Chinese females aged 25-29, because sex, ethnicity and age are provided as separate breakdowns.
  - Representing the wages of all workers in Malaysia because the dataset focuses on Malaysian citizens in the formal sector and does not cover all types of employment.
  - Making conclusions about informal workers, self-employed individuals, gig workers and unpaid family workers.
  - Making comparisons at state, district or city level because geographical breakdowns are not provided.
  - Making conclusions about daily or hourly wages because the dataset reports monthly median wages.
  - Predicting future wage trends with certainty based only on historical observations.


- **Personal information:**
  - The dataset contains demographic information such as sex, ethnicity and age groups, which may be considered sensitive demographic characteristics. However, the dataset provides aggregated statistical information rather than identifiable individual employee records.
  - It does not contain personal identifiers such as employee names, identification numbers, contact details or residential addresses.
  - The analysis uses only aggregated wage and employee-count information for demographic comparisons. No attempt was made to identify individual employees or infer personal information.
  - The original dataset was kept unchanged, and only the necessary variables were used for data cleaning, analysis and visualisation. The findings are presented at group level to protect individual privacy and avoid misleading conclusions about specific demographic groups.