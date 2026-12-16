# Contribution statement: `HENG JING HOE` (`312472`)

**Role:** `Role 3: Analysis lead`  **My graph or panel:** `Graph 3: Distribution of monthly median wages by sex (box plot)`

## What I built

I wrote `src/analyse.py`. It selects the published overall, male and female series and builds the summary tables, key numbers and findings used on the graph page, including the tables behind Graphs 2, 4 and 5. NumPy does the main calculations: `np.diff` and `np.polyfit` for the trend, `np.percentile` for quartiles and `np.corrcoef` for the male–female relationship. I also wrote `src/verify.py`, which recalculates 24 key results from the raw file and stops the pipeline if any differ, and `plot_gender_wage_box` in `src/visualise.py`.

## My graph or panel

Graph 3 answers Q2. A box plot compares the centre and spread of two groups at once; I rejected a violin plot because its quartiles are harder to read. Every month is also drawn as a point. The male median was RM2,794.50 and the female RM2,700, with no outliers.

## What I reviewed

I reviewed all five graphs and checked every number in their text against `outputs/tables/`; all matched. For example, Graph 4's peak of RM4,050 at ages 45–49 is 2.38 times the RM1,700 for under-20s. The most important problem was that the page first rendered the starter kit's fuel example, so `run_all.py` failed. We switched to `graphs.qmd` and removed the example.

## A decision I can defend

I compared the same months instead of whole years, because December was above November in all four full years and 2026 has only six months. A limitation is that January–June comparisons leave out July–December.
