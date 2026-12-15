# Wage Trends and Salary Differences in Malaysia's Formal Sector

**Course:** STISK2023 Programming for Data Science  
**Team:** Group F (member names, matric numbers and roles are recorded in `docs/proposal.md`)  
**Target audience:** Final-year university students preparing to enter formal employment in Malaysia  
**Product:** Option B, a graph page: `product/graphs.html` (opens in a web browser without Python)

## Project overview

This project analyses monthly formal-sector wages in Malaysia using publicly available data published by the Department of Statistics Malaysia (DOSM) through data.gov.my.

The project examines wage trends, differences between male and female employees, and wage variations across age groups from January 2022 to June 2026. The findings provide final-year university students with wage benchmarks to help them develop realistic salary expectations when entering the workforce.

The analysis is presented through a self-contained Quarto HTML graph page containing visualisations, numerical findings, interpretations and data limitations.

## Research questions

1. How have median monthly wages in Malaysia's formal sector changed from 2022 to 2026?
2. How do median monthly wages in Malaysia's formal sector differ by gender and age group?

## How to run

Follow the instructions below to set up the Python environment, install the required dependencies and execute the complete project pipeline.

### Software requirements

- Python 3.11 or newer, compatible with the package versions in `requirements.txt`
- Quarto 1.6 or newer
- A web browser to view the final HTML graph page

Python can be downloaded from [Python](https://www.python.org/downloads/).

Quarto must be installed separately from [Quarto](https://quarto.org/docs/get-started/).

The required Python packages and their exact versions are listed in `requirements.txt`.

### 1. Open the project folder

Open the `PROJECT_Group_F` folder in a terminal. This folder contains `run_all.py`, `fetch_data.py` and `requirements.txt`.

If starting from the repository root, run:

```bash
cd PROJECT_Group_F
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows (Command Prompt):

```cmd
.venv\Scripts\activate.bat
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### 4. Install the required Python packages

```bash
python -m pip install -r requirements.txt
```

### 5. Run the complete project

```bash
python run_all.py
```

The pipeline performs the following operations:

1. Checks the availability and integrity of the raw dataset.
2. Validates the raw data.
3. Cleans and prepares the dataset for analysis.
4. Generates analytical tables and numerical findings.
5. Verifies the calculated results.
6. Generates and saves the visualisations as PNG files.
7. Renders the Quarto graph page as a self-contained HTML file.

The pipeline stops and displays an error message if a required validation check fails.

**Optional: Run without rendering the HTML page**

To run the data processing, analysis and visualisation stages without rendering the Quarto HTML page, use:

```bash
python run_all.py --no-render
```

This command generates the processed dataset, analytical tables and PNG figures without updating the HTML graph page.


### 6. View the final product

After successful execution, open the following file in a web browser:

```text
product/graphs.html
```

The generated HTML file contains embedded resources and can be viewed without running Python or Quarto again.

## Expected outputs

The pipeline generates the following outputs using the supplied dataset.

| Output | Description |
|---|---|
| Raw dataset | 972 records |
| Data validation | 7 checks |
| Cleaned dataset | 972 records |
| Analysis tables | 8 summary tables |
| Result verification | 24 verification checks |
| Figures | 5 PNG visualisations |
| Final product | `product/graphs.html` |

The number of records and calculated results may change if a different dataset version is used.

## Visualisations

The project is designed to include five visualisations.

| Graph | Visualisation | Purpose |
|---|---|---|
| 1 | Monthly median wage trends by gender | Examine changes in male and female median wages over time. |
| 2 | Gender wage gap by year | Compare the median wage gap between male and female employees across years. |
| 3 | Monthly median wage distribution by gender | Examine the distribution and variability of monthly median wages by gender. |
| 4 | Median monthly wages by age group | Identify wage differences across age groups in the latest available year. |
| 5 | Monthly median wages by age group and year | Examine wage patterns across age groups and years using a heatmap. |

The visualisations are generated using Python functions in `src/visualise.py`. The Quarto graph page calls the same analysis and visualisation functions to maintain consistency between the saved figures and the final product.

## What is where

| File or folder | Description |
|---|---|
| `fetch_data.py` | Downloads the raw dataset and records its metadata in the manifest. |
| `run_all.py` | Executes the complete data processing, analysis, visualisation and rendering pipeline. |
| `requirements.txt` | Lists the required Python packages and their versions. |
| `.gitattributes` | Preserves LF line endings for the raw CSV file to prevent unintended changes during Git checkout. |
| `.gitignore` | Specifies files and folders excluded from Git tracking. |
| `src/config.py` | Defines project paths, configuration settings, wage column and demographic group ordering. |
| `src/load_check.py` | Reads and validates the raw dataset. |
| `src/clean.py` | Cleans and prepares the dataset for analysis. |
| `src/analyse.py` | Calculates descriptive statistics, summary tables, wage differences and key findings. |
| `src/visualise.py` | Contains the visualisation functions and shared figure-saving function. |
| `src/verify.py` | Independently verifies the calculated analytical results and key numerical findings. |
| `product/graphs.qmd` | Quarto source document for the graph page. |
| `product/graphs.html` | Rendered, self-contained HTML graph page. |
| `data/raw/` | Contains the original dataset and its manifest. |
| `data/processed/` | Contains the cleaned, analysis-ready dataset. |
| `outputs/tables/` | Contains generated analytical tables, validation results, verification results and numerical findings. |
| `outputs/figures/` | Contains PNG visualisations generated by the pipeline. |
| `docs/` | Contains project documentation, including the proposal, data card, decision log and contribution records. |

## Data

| File | Source | Licence | Downloaded |
|---|---|---|---|
| `data/raw/formal_wages.csv` | Monthly Formal Sector Wages by Sex, Ethnicity & Age, Department of Statistics Malaysia (DOSM), [data.gov.my](https://data.gov.my/data-catalogue/formal_wages) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | 2026-12-01 (see `MANIFEST.json`) |

### Dataset description

The dataset contains monthly information on the number of formal-sector employees and their median monthly wages in Malaysian Ringgit (RM), classified by demographic groups.

| Attribute | Description |
|---|---|
| Publisher | Department of Statistics Malaysia (DOSM) |
| Data source | data.gov.my |
| Coverage | January 2022 to June 2026 |
| Frequency | Monthly |
| Number of records | 972 |
| Number of columns | 6 |
| Number of months | 54 |
| Wage unit | Malaysian Ringgit (RM) |
| Population | Malaysian citizens employed in the formal sector |
| Licence | Creative Commons Attribution 4.0 International |

Further information about the dataset, validation checks, cleaning decisions and limitations is available in `docs/data_card.md`.

### Data integrity

The original raw dataset is preserved in `data/raw/` and must not be edited manually.

The file `data/raw/MANIFEST.json` records the dataset's source, retrieval timestamp, file size and SHA-256 checksum.

The project verifies the raw dataset against the recorded metadata before processing. The `.gitattributes` file preserves the original LF line endings of `formal_wages.csv` during Git checkout, reducing the risk of checksum mismatches across operating systems.

### Data limitations

- The dataset covers Malaysian citizens working in the formal sector and excludes informal and self-employed workers.
- Wages are expressed in nominal Malaysian Ringgit and are not adjusted for inflation.
- The latest available year, 2026, contains data from January to June only.
- Comparable months are used where necessary to ensure consistent comparisons between years.
- The latest 15 months of data may be revised by the publisher.
- Monthly median wages represent demographic groups and do not provide individual employee salary records.
- Differences between age groups do not establish individual salary progression or causal relationships.
- The findings provide general wage benchmarks and cannot guarantee individual starting salaries.
- Each record represents at most one demographic breakdown. The dataset does not support combined comparisons across gender, ethnicity and age within the same record.
- Employee counts were rounded to the nearest hundred until December 2025, which may affect precise comparisons of employment figures.

## Technical checklist: where our code does each item

| Course week | Item | Where (file and function) |
|---|---|---|
| 2 | Functions with docstrings | `src/analyse.py`, `age_year_table()` and `src/visualise.py`, `plot_age_year_heatmap()` and `save_figure()` |
| 3–4 | NumPy calculation | `src/analyse.py`, `trend_numbers()` (`np.diff`, `np.where`, `np.polyfit`) and `gender_comparison()` (`np.corrcoef`) |
| 5 | List or dictionary | `src/config.py`, `GROUP_ORDER` dictionary and `run_all.py`, `main()` (`figures` dictionary) |
| 6 | Select, filter, sort and reshape | `src/analyse.py`, `select_series()` (`isin`, `sort_values`) and `gender_gap_monthly()` (`pivot`) |
| 7 | Category type or table | `src/analyse.py`, `age_monthly()` (`pd.Categorical`) and `age_year_table()` (`pivot_table`) |
| 8 | Loop or conditional statements and checks that stop the pipeline | `run_all.py`, `main()` (loops through tables and figures) and `src/load_check.py`, `stop_if_failed()` (`if`, `raise ValueError`) |
| 9 | Read raw data, write processed data and outputs | `src/load_check.py`, `read_raw()` (`pd.read_csv`), `run_all.py`, `main()` (`to_csv`) and `src/analyse.py`, `save_analysis()` (`to_csv`, `write_text`) |
| 10 | String methods or regular expression | `src/clean.py`, `clean()` (`str.strip`, `str.lower`) and `src/load_check.py`, `check_raw()` (`str.fullmatch` for date format validation) |
| 11 | Descriptive statistics | `src/analyse.py`, `gender_distribution()` (`np.mean`, `np.percentile`, `np.std`, `np.min`, `np.max`) and `gender_comparison()` (`np.median`, `np.corrcoef`) |
| 12 | Graphs saved to files | `src/visualise.py`, `plot_*()` functions and `save_figure()` (`fig.savefig`), called by `run_all.py` to save PNG figures |
| 13 | Quarto document running Python code | `product/graphs.qmd` imports the project modules and executes analysis and visualisation functions |
| 14 | Self-contained HTML built by `run_all.py` | `run_all.py`, `main()` (`subprocess.run` for Quarto rendering) and `product/graphs.qmd` (`embed-resources: true`) generate `product/graphs.html` |

## Reproducibility

The project supports reproducibility through the following measures:

- Python package versions are recorded in `requirements.txt`.
- The original raw dataset is preserved.
- The dataset is verified using its recorded SHA-256 checksum.
- Project paths and configuration settings are centralised in `src/config.py`.
- A fixed random seed of 42 is used when positioning points in the wage distribution graph to ensure consistent point placement across repeated executions.
- Analysis and visualisation functions are shared between the processing pipeline and the Quarto graph page.
- The complete pipeline can be executed using `python run_all.py`.

## Extra packages

All required Python packages should be installed using `requirements.txt`.

Quarto is a separate software requirement and must be installed before rendering the HTML graph page.