# Reproducing data in "Prediction of nitrate and sulphate dynamics in groundwater under spatiotemporal effects of urban growth using attention optimized models" with a random number generator

## Summary

- **455 of the 460 value cells of Table 7** ("Water quality parameters of Chengalpattu district")
  equal, to the printed 2 decimals, draws from NumPy's legacy generator after
  `np.random.seed(42)` (equivalently MATLAB's `rng(42); rand`). All 20 columns are covered: 15
  water-quality parameters, three land-cover percentages, temperature and rainfall.
- Each column is `np.random.uniform(low, high, n)` with round limits, such as pH on [7, 9.5) and
  EC on [3000, 7000). All columns come from one seed-42 stream in the table's column order.
- The other 5 cells are all NITRATE values. Each differs from the generated value by exactly
  −10, −20, +20, −30 or +20, with the units digit and both decimals unchanged.
- The paper presents Table 7 as field and laboratory measurements of groundwater samples. It does
  not say that any value was simulated.
- The paper's two regressions (Tables 8–15) are ordinary least-squares fits to 10 rows of this
  table, and `checks.py` reproduces every published coefficient, statistic and residual
  summary. The nitrate fit uses Locations 11–20, which hold all five altered NITRATE cells. With
  the generated values in those cells, the same regression gives R² 0.346 and p = 0.814; the
  paper reports R² 0.936 and p = 0.017.

**Paper.** Dinesh Kumar Selvarangam, S. Jayalakshmi, S. S. Ramakrishnan. "Prediction of nitrate
and sulphate dynamics in groundwater under spatiotemporal effects of urban growth using attention
optimized models." *Scientific Reports* 15, 39760 (2025), published 13 November 2025.
[doi:10.1038/s41598-025-23423-y](https://doi.org/10.1038/s41598-025-23423-y) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12615626).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 7 has 23 numbered locations and 20 value columns. `table7.csv` transcribes it from the
Europe PMC XML; the article PDF prints the same values.

- **Caption:** "Water quality parameters of Chengalpattu district."
- **Methods** (section "Linking sprawl growth and microclimate to groundwater degradation"): "The
  water samples are collected from Chengalpattu district from the coastline to inland and analyse
  the diversity of water conditions across the region." It continues: "In addition to collecting
  samples for lab testing, quick on-site checks were done using Lutron and Eutech handheld
  meters." Then: "Table 7 shows the Water quality parameters of Chengalpattu district."
- **Abstract:** "The above features have been combined with field-based measurements from
  sprawl-affected areas in the Chengalpattu region."
- **Data availability:** "The datasets used during the current study are available from the
  corresponding author on request."

No sentence in the article describes any Table 7 value as simulated, synthetic or illustrative.

## Finding

The whole table follows from one seeded NumPy program (`replay.py`):

```python
import numpy as np

np.random.seed(42)
table7 = {}
n = 24
table7["Veg Cover"]   = np.random.uniform(10, 70, n)     # draws 0-23
table7["Soil Cover"]  = np.random.uniform(5, 50, n)      # draws 24-47
table7["Urban Cover"] = np.random.uniform(20, 90, n)     # draws 48-71
np.random.uniform(size=n)                                # draws 72-95: a fourth column, not in Table 7
table7["Temp"]        = np.random.uniform(25, 40, n)     # draws 96-119
table7["Rainfall"]    = np.random.uniform(50, 300, n)    # draws 120-143
np.random.random_sample(231)                             # draws 144-374: not in Table 7
n = 25                                                   # water-quality columns, draws 375-749
table7["pH"]                     = np.random.uniform(7, 9.5, n)
table7["EC (uS/cm)"]             = np.random.uniform(3000, 7000, n)
table7["Total Hardness (mg/l)"]  = np.random.uniform(600, 1600, n)
table7["Calcium"]                = np.random.uniform(150, 500, n)
table7["Magnesium (mg/l)"]       = np.random.uniform(80, 200, n)
table7["TDS (mg/l)"]             = np.random.uniform(1500, 3000, n)
table7["CHLORIDE (mg/l)"]        = np.random.uniform(500, 2000, n)
table7["SALINITY (PSU)"]         = np.random.uniform(2.5, 6, n)
table7["SODIUM (mg/l)"]          = np.random.uniform(200, 700, n)
table7["POTASSIUM (mg/l)"]       = np.random.uniform(20, 60, n)
table7["NITRATE (mg/l)"]         = np.random.uniform(60, 120, n)
table7["SULPHATE (mg/l)"]        = np.random.uniform(400, 1000, n)
table7["FLUORIDE (mg/l)"]        = np.random.uniform(2, 6, n)
table7["TP (mg/l)"]              = np.random.uniform(2, 6, n)
table7["Total Alkalinity (mg/l)"] = np.random.uniform(300, 900, n)

# Table 7 prints the first 23 draws of each column, to 2 decimals
for name, values in table7.items():
    print(name, np.round(values[:23], 2))
```

- **Ranges.** Every column is uniform between round limits. All 455 reproduced cells lie inside
  their column's interval. The two NITRATE values below 60 (54.55 and 42.69) are among the five
  altered cells (`checks.py`, item 1).
- **Rows.** Table 7 prints the first 23 draws of each column. The recipe draws 24 values per
  land-cover or climate column and 25 per water-quality column; the remaining draws are not
  printed.
- **Order.** The water-quality columns take consecutive blocks of the stream in exactly the order
  Table 7 prints them. The land-cover and climate columns come first in the stream, although the
  table prints them last.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m`. Both list the five
NITRATE cells that differ and exit non-zero if any other cell fails. `replay.py` ends with:

    455 of 455 Table 7 cells reproduced exactly at 2 decimals (5 further NITRATE cells are not).

## Published vs generated values

Eight of the 20 columns, for the first and last rows, Location 11 and every row with an altered
NITRATE cell (in bold). `compare.csv` has all 460 cells with the generator's exact output.

<table>
<tr><th rowspan="2">Location</th><th colspan="2">pH</th><th colspan="2">EC (uS/cm)</th><th colspan="2">TDS (mg/l)</th><th colspan="2">NITRATE (mg/l)</th><th colspan="2">SULPHATE (mg/l)</th><th colspan="2">Urban Cover</th><th colspan="2">Temp</th><th colspan="2">Rainfall</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>1</td><td>7.80</td><td>7.80</td><td>3412.50</td><td>3412.50</td><td>2547.24</td><td>2547.24</td><td>82.13</td><td>82.13</td><td>452.15</td><td>452.15</td><td>58.27</td><td>58.27</td><td>32.84</td><td>32.84</td><td>251.86</td><td>251.86</td></tr>
<tr><td>2</td><td>9.11</td><td>9.11</td><td>6610.21</td><td>6610.21</td><td>2304.14</td><td>2304.14</td><td>87.75</td><td>87.75</td><td>722.26</td><td>722.26</td><td>32.94</td><td>32.94</td><td>31.41</td><td>31.41</td><td>274.02</td><td>274.02</td></tr>
<tr><td>11</td><td>9.01</td><td>9.01</td><td>4277.25</td><td>4277.25</td><td>2420.12</td><td>2420.12</td><td>86.84</td><td>86.84</td><td>613.66</td><td>613.66</td><td>23.17</td><td>23.17</td><td>31.16</td><td>31.16</td><td>154.35</td><td>154.35</td></tr>
<tr><td>12</td><td>7.71</td><td>7.71</td><td>6800.25</td><td>6800.25</td><td>2127.36</td><td>2127.36</td><td><b>81.96</b></td><td><b>91.96</b></td><td>991.91</td><td>991.91</td><td>42.77</td><td>42.77</td><td>36.33</td><td>36.33</td><td>105.53</td><td>105.53</td></tr>
<tr><td>13</td><td>7.44</td><td>7.44</td><td>6802.43</td><td>6802.43</td><td>2899.09</td><td>2899.09</td><td><b>54.55</b></td><td><b>74.55</b></td><td>763.46</td><td>763.46</td><td>47.21</td><td>47.21</td><td>28.43</td><td>28.43</td><td>79.97</td><td>79.97</td></tr>
<tr><td>16</td><td>9.48</td><td>9.48</td><td>4793.78</td><td>4793.78</td><td>1539.55</td><td>1539.55</td><td><b>81.20</b></td><td><b>61.20</b></td><td>491.72</td><td>491.72</td><td>44.97</td><td>44.97</td><td>27.42</td><td>27.42</td><td>130.8</td><td>130.8</td></tr>
<tr><td>18</td><td>7.93</td><td>7.93</td><td>4314.66</td><td>4314.66</td><td>2715.83</td><td>2715.83</td><td><b>42.69</b></td><td><b>72.69</b></td><td>496.41</td><td>496.41</td><td>57.99</td><td>57.99</td><td>37.12</td><td>37.12</td><td>225.75</td><td>225.75</td></tr>
<tr><td>20</td><td>7.85</td><td>7.85</td><td>6009.50</td><td>6009.50</td><td>1725.63</td><td>1725.63</td><td><b>87.19</b></td><td><b>67.19</b></td><td>571.06</td><td>571.06</td><td>76.15</td><td>76.15</td><td>38.07</td><td>38.07</td><td>292.95</td><td>292.95</td></tr>
<tr><td>23</td><td>8.07</td><td>8.07</td><td>3364.82</td><td>3364.82</td><td>2954.87</td><td>2954.87</td><td>100.75</td><td>100.75</td><td>448.14</td><td>448.14</td><td>74.06</td><td>74.06</td><td>38.39</td><td>38.39</td><td>174.31</td><td>174.31</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Ranges.** Each column's minimum and maximum lie inside the recipe's interval. Examples: pH
   7.06–9.48 on [7, 9.5), chloride 584.56–1999.58 on [500, 2000). The only exceptions are
   NITRATE 54.55 (Location 13) and 42.69 (Location 18), both altered cells.
2. **The sulphate regression is a fit to Locations 1–10.** Tables 8–11 report a "BO-MLR" model of
   sulphate on hardness, sodium, potassium, chloride, sprawl, temperature and rainfall.
   - An ordinary least-squares fit to Table 7's Locations 1–10, with Urban Cover as "Sprawl",
     gives every published estimate, standard error, t and p (for example the constant
     1304.379 ± 338.831). It also gives R² 0.913, adjusted R² 0.608, residual SE 82.74, F 2.993
     and p 0.273.
   - It matches the ANOVA sums of squares (143,412.681 / 13,691.862 / 157,104.544) and the
     five-number summary of residuals (−45.987, −31.841, −2.457, 14.041, 66.179).
   - These ten rows are all generator values.
3. **The nitrate regression is a fit to Locations 11–20, with the altered values.** Tables 12–15
   regress nitrate on EC, TDS, sprawl, temperature and rainfall.
   - The same kind of fit to Locations 11–20, using the published NITRATE column, gives every
     published number: for example the constant 108.646 ± 20.285, R² 0.936, adjusted R² 0.856,
     F 11.675 and p 0.017.
   - It also matches the sums of squares (1813.06 / 124.24 / 1937.299) and the residual summary
     (−4.839, −1.713, −1.127, 2.180, 6.907).
   - Of all 14 ten-row windows, only Locations 1–10 give the published total sum of squares for
     sulphate, and only Locations 11–20 give it for nitrate (`checks.py`, item 6).
4. **With the generated NITRATE values the nitrate regression does not hold.** The same fit with
   the five cells at their generated values gives R² 0.346, F 0.423 and p = 0.814. The coefficient
   p-values become 0.272–0.920, against 0.003–0.136 published. Table 12 is read in the text as
   showing that "EC, TDS, sprawl, and rainfall significantly contribute to nitrate variability".
5. **All five altered cells lie in the nitrate regression's rows.** The differences are −10.00
   (Location 12), −20.00 (13), +20.00 (16), −30.00 (18) and +20.00 (20). Each changes only the
   tens digit; the units digit and both decimals are the generator's.

## Not explained

- **The five NITRATE cells** at Locations 12, 13, 16, 18 and 20. They are not equal to the
  generated value, and each differs from it by a whole number of tens. Possible explanations
  include editing after generation or a different source for these cells; this repository cannot
  tell which.
- **Draws 72–95.** These come between Urban Cover and Temp in the stream and match no Table 7
  column. The paper names humidity among its microclimatic variables but prints no humidity values.
- **Draws 144–374.** There are 231 draws between Rainfall and pH with no counterpart in the
  tables. An equivalent reading is two runs of `np.random.seed(42)`: one for the land-cover and
  climate columns (draws 0–143), and one that first takes 375 draws (15 columns × 25) and then
  draws the water-quality columns.
- **Which 10 rows.** The paper does not say why each regression uses 10 of the 23 Locations, or
  why the rows differ between sulphate and nitrate.

## Open checks

- The paper has no supplementary data file.
- No earlier version (thesis, preprint or conference paper) by the same authors was found in a web
  search on the first author's name and the study topic. A thesis at Anna University could still exist.
- Figures 9–12 (residual histograms and probability plots) were not compared with the
  regressions' residuals.
- Table 16 and the abstract's percentages ("50% increase in built-up area linked to approximately
  75% higher nitrate and 60% higher sulphate levels") were not traced to Table 7. Both fitted
  Sprawl coefficients in Tables 8 and 12 are negative (−2.964 and −1.582).

## Technical notes

- Stream positions (0-based draws after `np.random.seed(42)`): Veg Cover 0–23, Soil Cover 24–47,
  Urban Cover 48–71, an unprinted column 72–95, Temp 96–119, Rainfall 120–143; then pH 375–399,
  EC 400–424 and so on in steps of 25, up to Total Alkalinity 725–749.
- `np.random.uniform(low, high, n)` in NumPy's legacy `RandomState` is `low + (high − low) * u`
  with `u` the 53-bit `random_sample()` double. MATLAB's `rng(42)` seeds the same Mersenne Twister
  the same way, so `low + (high − low) * rand(n, 1)` gives bit-identical values (`replay.m`). The
  paper says some maps were "prepared using MATLAB R2024a"; this repository cannot tell which of
  the two languages produced Table 7.
- The screen reported the FLUORIDE column from Location 2 onward (22 values) and NITRATE for
  Locations 1–11 (11 values). Location 1's FLUORIDE value (5.93) is draw 675 and reproduces too, as
  do NITRATE Locations 14, 15, 17, 19, 21, 22 and 23.
- The residual summaries in Tables 11 and 15 are Tukey's five-number summary (R's `fivenum`):
  with 10 residuals the quartiles are the 3rd and 8th sorted values.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as
data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that
language), so you do not need to trust any detection tool: run them and compare the output with
the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this
write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every cell
it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output.
It does not show how they got there. There can be innocent explanations, such as a placeholder
table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The
sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 7, column 'pH' | `np.random.seed(42)`, then `7 + 2.5 * np.random.random_sample(398)` | `rng(42)`, then `7 + 2.5 * rand(398, 1)` | 375–397 | 23 of 23 |
| F1B2 | Table 7, column 'EC (uS/cm)' | `np.random.seed(42)`, then `3000 + 4000 * np.random.random_sample(423)` | `rng(42)`, then `3000 + 4000 * rand(423, 1)` | 400–422 | 23 of 23 |
| F1B3 | Table 7, column 'Total Hardness (mg/l)' | `np.random.seed(42)`, then `600 + 1000 * np.random.random_sample(448)` | `rng(42)`, then `600 + 1000 * rand(448, 1)` | 425–447 | 23 of 23 |
| F1B4 | Table 7, column 'Calcium' | `np.random.seed(42)`, then `150 + 350 * np.random.random_sample(473)` | `rng(42)`, then `150 + 350 * rand(473, 1)` | 450–472 | 23 of 23 |
| F1B5 | Table 7, column 'Magnesium (mg/l)' | `np.random.seed(42)`, then `80 + 120 * np.random.random_sample(498)` | `rng(42)`, then `80 + 120 * rand(498, 1)` | 475–497 | 23 of 23 |
| F1B6 | Table 7, column 'TDS (mg/l)' | `np.random.seed(42)`, then `1500 + 1500 * np.random.random_sample(523)` | `rng(42)`, then `1500 + 1500 * rand(523, 1)` | 500–522 | 23 of 23 |
| F1B7 | Table 7, column 'CHLORIDE (mg/l)' | `np.random.seed(42)`, then `500 + 1500 * np.random.random_sample(548)` | `rng(42)`, then `500 + 1500 * rand(548, 1)` | 525–547 | 23 of 23 |
| F1B8 | Table 7, column 'SALINITY (PSU)' | `np.random.seed(42)`, then `2.5 + 3.5 * np.random.random_sample(573)` | `rng(42)`, then `2.5 + 3.5 * rand(573, 1)` | 550–572 | 23 of 23 |
| F1B9 | Table 7, column 'SODIUM (mg/l)' | `np.random.seed(42)`, then `200 + 500 * np.random.random_sample(598)` | `rng(42)`, then `200 + 500 * rand(598, 1)` | 575–597 | 23 of 23 |
| F1B10 | Table 7, column 'POTASSIUM (mg/l)' | `np.random.seed(42)`, then `20 + 40 * np.random.random_sample(623)` | `rng(42)`, then `20 + 40 * rand(623, 1)` | 600–622 | 23 of 23 |
| F1B11 | Table 7, column 'SULPHATE (mg/l)' | `np.random.seed(42)`, then `400 + 600 * np.random.random_sample(673)` | `rng(42)`, then `400 + 600 * rand(673, 1)` | 650–672 | 23 of 23 |
| F1B12 | Table 7, column 'TP (mg/l)' | `np.random.seed(42)`, then `2 + 4 * np.random.random_sample(723)` | `rng(42)`, then `2 + 4 * rand(723, 1)` | 700–722 | 23 of 23 |
| F1B13 | Table 7, column 'Total Alkalinity (mg/l)' | `np.random.seed(42)`, then `300 + 600 * np.random.random_sample(748)` | `rng(42)`, then `300 + 600 * rand(748, 1)` | 725–747 | 23 of 23 |
| F1B14 | Table 7, column 'Veg Cover' | `np.random.seed(42)`, then `10 + 60 * np.random.random_sample(23)` | `rng(42)`, then `10 + 60 * rand(23, 1)` | 0–22 | 23 of 23 |
| F1B15 | Table 7, column 'Soil Cover' | `np.random.seed(42)`, then `5 + 45 * np.random.random_sample(47)` | `rng(42)`, then `5 + 45 * rand(47, 1)` | 24–46 | 23 of 23 |
| F1B16 | Table 7, column 'Urban Cover' | `np.random.seed(42)`, then `20 + 70 * np.random.random_sample(71)` | `rng(42)`, then `20 + 70 * rand(71, 1)` | 48–70 | 23 of 23 |
| F1B17 | Table 7, column 'Temp' | `np.random.seed(42)`, then `25 + 15 * np.random.random_sample(119)` | `rng(42)`, then `25 + 15 * rand(119, 1)` | 96–118 | 23 of 23 |
| F1B18 | Table 7, column 'Rainfall' | `np.random.seed(42)`, then `50 + 250 * np.random.random_sample(143)` | `rng(42)`, then `50 + 250 * rand(143, 1)` | 120–142 | 23 of 23 |
| F1B19 | Table 7, column 'FLUORIDE (mg/l)' | `np.random.seed(42)`, then `2 + 4 * np.random.random_sample(698)` | `rng(42)`, then `2 + 4 * rand(698, 1)` | 676–697 | 22 of 22 |
| F1B20 | Table 7, column 'NITRATE (mg/l)' | `np.random.seed(42)`, then `60 + 60 * np.random.random_sample(636)` | `rng(42)`, then `60 + 60 * rand(636, 1)` | 625–635 | 11 of 11 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table7.csv` | Table 7 as published (23 Locations × 20 columns), transcribed from the Europe PMC XML |
| `replay.py` | regenerates Table 7 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any unexpected mismatch |
| `replay.m`, `mt19937_seed42_state.txt` | the same recipe in MATLAB (`rng(42)`); GNU Octave loads the seed-42 state from the text file |
| `checks.py` | ranges, the refitted regressions of Tables 8–15, and the altered NITRATE cells |
| `compare.csv` | per Location and column: published value, generated value (the generator's exact output) and diff (published − generated) |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | local reference material; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research has not received any funding from any source."
