"""Regenerate Table 7 of PMC12615626 from np.random.seed(42).

Paper: "Prediction of nitrate and sulphate dynamics in groundwater under spatiotemporal effects of
urban growth using attention optimized models", Scientific Reports 15, 39760 (2025).
https://doi.org/10.1038/s41598-025-23423-y

Table 7 ("Water quality parameters of Chengalpattu district.", transcribed in table7.csv) has 23
locations and 20 value columns. Every column is np.random.uniform(low, high, n) from one seed-42
stream, printed to 2 decimals:
  - 6 land-cover / microclimate columns of n = 24 draws (draws 0-143), one of which is not printed;
  - 231 draws (144-374) that do not appear in the table;
  - 15 water-quality columns of n = 25 draws (draws 375-749), in the table's column order.
The table prints the first 23 draws of each column. 455 of the 460 cells reproduce exactly; 5
NITRATE cells differ from the generated value by a whole number of tens (listed in EXPECTED_MISS).

The same stream is MATLAB's rng(42); rand (see replay.m).

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero on any mismatch
                             in a cell it reports as reproduced)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(42)
gen = {}
n = 24
gen["Veg Cover"] = np.random.uniform(10, 70, n)          # draws   0-23
gen["Soil Cover"] = np.random.uniform(5, 50, n)          # draws  24-47
gen["Urban Cover"] = np.random.uniform(20, 90, n)        # draws  48-71
not_printed = np.random.uniform(size=n)                  # draws  72-95: no column of Table 7
gen["Temp"] = np.random.uniform(25, 40, n)               # draws  96-119
gen["Rainfall"] = np.random.uniform(50, 300, n)          # draws 120-143
not_identified = np.random.random_sample(231)            # draws 144-374: not in Table 7
n = 25
WATER = [("pH", 7, 9.5), ("EC (uS/cm)", 3000, 7000), ("Total Hardness (mg/l)", 600, 1600),
         ("Calcium", 150, 500), ("Magnesium (mg/l)", 80, 200), ("TDS (mg/l)", 1500, 3000),
         ("CHLORIDE (mg/l)", 500, 2000), ("SALINITY (PSU)", 2.5, 6), ("SODIUM (mg/l)", 200, 700),
         ("POTASSIUM (mg/l)", 20, 60), ("NITRATE (mg/l)", 60, 120), ("SULPHATE (mg/l)", 400, 1000),
         ("FLUORIDE (mg/l)", 2, 6), ("TP (mg/l)", 2, 6), ("Total Alkalinity (mg/l)", 300, 900)]
for col, low, high in WATER:
    gen[col] = np.random.uniform(low, high, n)           # draws 375-399, 400-424, ..., 725-749

# Published cells that do NOT equal the generated value (Location -> column); see README "Not explained".
EXPECTED_MISS = {(12, "NITRATE (mg/l)"), (13, "NITRATE (mg/l)"), (16, "NITRATE (mg/l)"),
                 (18, "NITRATE (mg/l)"), (20, "NITRATE (mg/l)")}

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table7.csv", encoding="utf-8")))
cols = [c for c in rows[0] if c != "Location"]
out, ok_by_col, miss, unexpected = [], {c: 0 for c in cols}, [], []
for i, r in enumerate(rows):
    loc = int(r["Location"])
    rec = {"Location": loc}
    for c in cols:
        g = float(gen[c][i])
        pub = float(r[c])
        reproduced = float(f"{g:.2f}") == pub      # printed to 2 decimals (trailing zeros sometimes dropped)
        d = pub - g
        rec[f"{c}_published"] = r[c]
        rec[f"{c}_generated"] = repr(g)
        rec[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
        if (loc, c) in EXPECTED_MISS:
            miss.append((loc, c, r[c], g))
            if reproduced:
                unexpected.append((loc, c, "listed as not reproduced but reproduces"))
        elif reproduced:
            ok_by_col[c] += 1
        else:
            unexpected.append((loc, c, f"published {r[c]}, generated {g:.4f}"))
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for c in cols:
    n_claimed = len(rows) - sum(1 for m in EXPECTED_MISS if m[1] == c)
    print(f"{c}: {ok_by_col[c]} of {n_claimed}")
print("\nNot reproduced (published vs generated, rounded to 2 decimals):")
for loc, c, pub, g in miss:
    print(f"  Location {loc}, {c}: published {pub}, generated {g:.2f}, difference {float(pub) - round(g, 2):+.2f}")
for u in unexpected:
    print("MISMATCH:", *u)
ok = sum(ok_by_col.values())
n_claimed = len(rows) * len(cols) - len(EXPECTED_MISS)
print(f"\n{ok} of {n_claimed} Table 7 cells reproduced exactly at 2 decimals "
      f"({len(EXPECTED_MISS)} further NITRATE cells are not).")
sys.exit(0 if ok == n_claimed and not unexpected else 1)
