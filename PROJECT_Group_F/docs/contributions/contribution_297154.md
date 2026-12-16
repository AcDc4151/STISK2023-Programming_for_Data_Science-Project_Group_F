# Contribution statement: `NAJMEE KAYEM` (`297154`)

**Role:** `Role 4: Graphs lead`  **My graph or panel:** `Graph 4: Median Monthly Wages Across Age Groups (2026)`

## What I built

I coordinated shared chart styling and quality assurance across all figures. In `src/visualise.py` and `run_all.py`, I wrote the Graph 4 function plotting a horizontal bar chart of 2026 median monthly formal-sector wages across 11 age groups. I also prepared its caption, alt text, and numerical findings for `product/graphs.qmd`, and updated `docs/graph_checklist.md`.

## My graph or panel

Graph 4 answers Question 1 by comparing median wages across career stages. I chose a horizontal bar chart so all 11 age labels read clearly without overlapping, rejecting a vertical chart where labels crowd the axis. Wages follow an inverted-U pattern: starting at RM1,700 for workers below 20, peaking at RM4,050 for ages 45–49, and declining to RM3,000 for ages 65 and above.

## What I reviewed

I reviewed teammates' visualisations in `outputs/figures/` against `docs/graph_checklist.md`, checking zero baselines, colour-blind-safe palettes, `RM` units, and text readability. I flagged missing chart elements during early integration, and all five figures now pass every check.

## A decision I can defend

I ordered bars chronologically by age group rather than sorting by wage value. While sorting highlights rankings faster, chronological ordering preserves the life-cycle progression from youth entry to retirement. A limitation is that readers must scan across bars to compare non-adjacent groups.