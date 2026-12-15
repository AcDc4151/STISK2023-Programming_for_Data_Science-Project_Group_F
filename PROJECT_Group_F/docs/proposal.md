# Project proposal (Checkpoint 1)



## 1. Working title

Analysis of Wage Trends and Salary Differences Across Demographic Groups in Malaysia's Formal Sector
## 2. Who will use it, and what will they decide?

<!-- One named kind of user (a student choosing where to rent, a small shop owner pricing stock, a parent choosing a school...)
     and the decision your dashboard or graphs will help them make. -->

User: a final-year university student in Malaysia who is getting ready to enter formal employment.

Decision: What monthly wage to treat as a realistic expectation for formal-sector employment, based on how median monthly wages have changed since 2022 and how they differ by gender and age group.
  

## 3. Questions

<!-- Each question must be answerable with your data and must not ask "why" or "what causes".
     Good: "Which states had the largest rise in median rent between 2019 and 2024?"
     Not answerable: "Why are rents rising?"
     Keep them small enough to answer in three weeks. -->

1. How have median monthly wages in Malaysia's formal sector changed from 2022 to 2026?
2. How do median monthly wages in Malaysia's formal sector differ by gender and age group?

## 4. Data

| Dataset | Publisher | Link to the file (direct download) | Licence | Rows × columns | What one row is |
|---|---|---|---|---|---|
|Monthly Formal Sector Wages by Sex, Ethnicity & Age (formal_wages.csv) |Department of Statistics Malaysia (DOSM) |https://storage.dosm.gov.my/labour/formal_wages.csv |CC BY 4.0 |972 × 6 |The number of formal employees and their median monthly wage (RM) for one month and one demographic group (overall, one sex, one ethnic group or one age group) |

- Numeric columns you will use (at least two): employees, wages_median
- Category or date columns you will use (at least one): date, sex (plus ethnicity and age if needed)
- Three problems you have already seen in the data (missing values, inconsistent labels, odd values, mixed units...):
  1. Each row is broken down by at most one demographic category. For example, the dataset does not provide combined information for female employees of a specific ethnic group and age group.
  2. The latest 15 months of data may be revised when more complete EPF and SOCSO contribution records become available.
  3. Employee counts are rounded to the nearest hundred until December 2025, which may affect exact comparisons of employee numbers.
- Personal data check: does the data contain names, IC numbers, phone numbers, addresses or anything else about identifiable people?  
No. The dataset contains aggregated statistical information and does not include names, IC numbers, phone numbers or personal addresses. We will use only group-level information and will not attempt to identify individuals.

## 5. Product

- Option chosen: **B, graph page**
- Proposed layout sketch:

---
            WAGE TRENDS AND SALARY DIFFERENCES IN MALAYSIA'S
                              FORMAL SECTOR
                        January 2022 – June 2026
---------------------------------------------------------------
```

 KEY NUMBERS
 Overall wage trends and gender wage differences        Q1 & Q2
```
---------------------------------------------------------------
```
 GRAPH 1: Median Monthly Wage Trends by Gender
          Line Chart                                    Q1 & Q2

 GRAPH 2: Gender Wage Gap by Year
          Bar Chart (RM)                                  Q2

 GRAPH 3: Distribution of Monthly Median Wages by Gender
          Box Plot                                        Q2

 GRAPH 4: Median Monthly Wages by Age Group
          Horizontal Bar Chart                            Q2

 GRAPH 5: Wage Trends Across Age Groups and Years
          Heatmap                                       Q1 & Q2
```
---------------------------------------------------------------
```
 WHAT THIS SHOWS
 Four key numerical findings                            Q1 & Q2

 CONCLUSION
 Wage benchmarks for final-year university students

 ABOUT THE DATA
 Data source, licence, download date and limitations
```
---------------------------------------------------------------

Each graph will include a descriptive heading, figure caption, alternative text and numerical interpretation.

---------------------------------------------------------------

| Graph or panel | Kind (trend, comparison, distribution, relationship) | Question it answers | Owner |
|---|---|---|---|
| 1. Median Monthly Wage Trends by Gender               | Trend (Line chart)                                                     | Q1 & Q2                   | 	HO JIA SYUEN        |
| 2. Gender Wage Gap by Year                                                | Comparison (Bar chart)                                                                       | Q2                                                                                 | DING LEE ROU                   |
| 3. Distribution of Monthly Median Wages by Gender                                                | Distribution (Box plot)                                                                       | Q2                                                                                 | HENG JING HOE                               |
| 4. Median Monthly Wages Across Age Groups                                                                        | Comparison (Horizontal Bar Chart)                                                                                    | Q2                                                                                                                               | 	NAJMEE KAYEM                                            |
| 5. Wage Trends Across Age Groups and Years                                                                        | Two Categories (Heatmap)                                                                                    | Q1 & Q2                                                                                                                                | CHOH SIM YEN                                            |

## 6. Roles

| Member | Matric | Role (1–5) | Stage they review | Graph or panel they own |
|---|---|---|---|---|
| HO JIA SYUEN       | 312523       | 1. Data Lead           | Data collection and validation                  | Graph 1                        |
| DING LEE ROU                   | 311102       | 2. Cleaning Lead           | Data cleaning and analysis                  | Graph 2                        |
| HENG JING HOE                               | 312472       | 3. Analysis Lead           | Visualisation and presentation                  | Graph 3                        |
| NAJMEE KAYEM                                            | 297154       | 4. Graphs Lead           | Code testing and documentation                  | Graph 4                        |
| CHOH SIM YEN                                             | 310681       | 5. Product Lead           | Final integration and quality checking                  | Graph 5                        |


- How the team communicates, and where the shared code lives:
- WhatsApp for discussions, task updates and progress tracking. The shared code will be stored in the team's GitHub repository using the provided project starter kit. Each member will contribute to their assigned tasks and review the work before the final submission.
