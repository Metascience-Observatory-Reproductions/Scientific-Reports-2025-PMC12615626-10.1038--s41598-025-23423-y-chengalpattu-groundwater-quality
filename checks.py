"""Consistency checks on Table 7 of PMC12615626 that need no random-number generator, except
check 4, which compares the paper's nitrate regression with the generated (unaltered) values.

Run:  python checks.py      (needs numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table7.csv", encoding="utf-8")))
col = {c: np.array([float(r[c]) for r in rows]) for c in rows[0]}
NIT = "NITRATE (mg/l)"
ALTERED = [12, 13, 16, 18, 20]          # Locations whose NITRATE cell does not equal the generated value

# the uniform intervals of the recipe in replay.py
BOUNDS = {"pH": (7, 9.5), "EC (uS/cm)": (3000, 7000), "Total Hardness (mg/l)": (600, 1600),
          "Calcium": (150, 500), "Magnesium (mg/l)": (80, 200), "TDS (mg/l)": (1500, 3000),
          "CHLORIDE (mg/l)": (500, 2000), "SALINITY (PSU)": (2.5, 6), "SODIUM (mg/l)": (200, 700),
          "POTASSIUM (mg/l)": (20, 60), NIT: (60, 120), "SULPHATE (mg/l)": (400, 1000),
          "FLUORIDE (mg/l)": (2, 6), "TP (mg/l)": (2, 6), "Total Alkalinity (mg/l)": (300, 900),
          "Veg Cover": (10, 70), "Soil Cover": (5, 50), "Urban Cover": (20, 90), "Temp": (25, 40),
          "Rainfall": (50, 300)}


def fivenum(x):
    """Tukey's five-number summary (R's fivenum): min, lower hinge, median, upper hinge, max."""
    x = np.sort(x)
    n4 = np.floor((len(x) + 3) / 2) / 2
    d = np.array([1, n4, (len(x) + 1) / 2, len(x) + 1 - n4, len(x)]) - 1
    return 0.5 * (x[np.floor(d).astype(int)] + x[np.ceil(d).astype(int)])


def ols(y, xs):
    X = np.column_stack([np.ones(len(y))] + xs)
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    res = y - X @ b
    n, p = X.shape
    sse = res @ res
    sst = ((y - y.mean()) ** 2).sum()
    s2 = sse / (n - p)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    t = b / se
    F = (sst - sse) / (p - 1) / s2
    return dict(b=b, se=se, t=t, p=2 * stats.t.sf(abs(t), n - p), R2=1 - sse / sst,
                adjR2=1 - (sse / sst) * (n - 1) / (n - p), rse=np.sqrt(s2), F=F,
                pF=stats.f.sf(F, p - 1, n - p), ssr=sst - sse, sse=sse, sst=sst, df=(p - 1, n - p),
                five=fivenum(res))


def show(name, fit, labels, published):
    print(f"   {name}: n = {sum(fit['df']) + 1}, df = {fit['df']}")
    print(f"   {'predictor':<12}{'estimate':>11}{'SE':>9}{'t':>8}{'p':>7}   | published estimate, SE, t, p")
    for lab, b, se, t, p, pub in zip(labels, fit["b"], fit["se"], fit["t"], fit["p"], published["coef"]):
        print(f"   {lab:<12}{b:>11.3f}{se:>9.3f}{t:>8.3f}{p:>7.3f}   | {pub}")
    print(f"   R2 {fit['R2']:.3f}, adj R2 {fit['adjR2']:.3f}, residual SE {fit['rse']:.3f}, "
          f"F {fit['F']:.3f}, p {fit['pF']:.3f}   | published {published['fit']}")
    print(f"   SS regression {fit['ssr']:.3f}, residual {fit['sse']:.3f}, total {fit['sst']:.3f}   | published {published['ss']}")
    print(f"   residuals, Tukey five-number summary {', '.join(f'{v:.3f}' for v in fit['five'])}   | published {published['five']}")


print("1. Every value lies inside its column's uniform interval, except two altered NITRATE cells.")
for c, (lo, hi) in BOUNDS.items():
    out = [(int(l), v) for l, v in zip(col["Location"], col[c]) if not lo <= v < hi]
    print(f"   {c:<24} [{lo}, {hi}): min {col[c].min():g}, max {col[c].max():g}"
          + (f"; outside: {out}" if out else ""))

print("\n2. Tables 8-11 (sulphate BO-MLR) are an ordinary least-squares fit to Table 7 Locations 1-10,")
print("   with 'Sprawl' = Urban Cover.")
s = slice(0, 10)
X8 = ["Total Hardness (mg/l)", "SODIUM (mg/l)", "POTASSIUM (mg/l)", "CHLORIDE (mg/l)", "Urban Cover", "Temp", "Rainfall"]
show("SULPHATE", ols(col["SULPHATE (mg/l)"][s], [col[c][s] for c in X8]),
     ["Constant", "Hardness", "Sodium", "Potassium", "Chloride", "Sprawl", "Temperature", "Rainfall"],
     {"coef": ["1304.379, 338.831, 3.85, 0.061", "0.391, 0.183, 2.133, 0.167", "-0.578, 0.260, -2.225, 0.156",
               "6.62, 5.546, 1.194, 0.355", "-0.028, 0.082, -0.336, 0.769", "-2.964, 1.679, -1.766, 0.220",
               "-17.393, 8.065, -2.156, 0.164", "-1.204, 0.501, -2.402, 0.138"],
      "fit": "0.913, 0.608, 82.74, 2.993, 0.273", "ss": "143,412.681, 13,691.862, 157,104.544",
      "five": "-45.987, -31.841, -2.457, 14.041, 66.179"})

print("\n3. Tables 12-15 (nitrate BO-MLR) are an ordinary least-squares fit to Table 7 Locations 11-20,")
print("   using the published NITRATE values, including the five altered cells.")
s = slice(10, 20)
X12 = ["EC (uS/cm)", "TDS (mg/l)", "Urban Cover", "Temp", "Rainfall"]
L12 = ["Constant", "EC", "TDS", "Sprawl", "Temperature", "Rainfall"]
P12 = {"coef": ["108.646, 20.285, 5.356, 0.006", "0.014, 0.003, 4.764, 0.009", "-0.025, 0.004, -5.983, 0.004",
                "-1.582, 0.256, -6.187, 0.003", "-0.821, 0.441, -1.860, 0.136", "0.303, 0.064, 4.763, 0.009"],
       "fit": "0.936, 0.856, 5.573, 11.675, 0.017", "ss": "1813.06, 124.24, 1937.299",
       "five": "-4.839, -1.713, -1.127, 2.180, 6.907"}
show("NITRATE (published)", ols(col[NIT][s], [col[c][s] for c in X12]), L12, P12)

print("\n4. The same nitrate regression with the generated NITRATE values (the five cells unaltered):")
rs = np.random.RandomState(42)
u = rs.random_sample(750)
nit_gen = np.round(60 + 60 * u[625:648], 2)   # NITRATE column of the recipe, draws 625-647
show("NITRATE (generated)", ols(nit_gen[s], [col[c][s] for c in X12]), L12, P12)

print("\n5. The five NITRATE cells that do not reproduce differ from the generated value by whole tens,")
print("   with the units digit and both decimals unchanged; all five lie in Locations 11-20, the rows of")
print("   the nitrate regression.")
for loc in ALTERED:
    i = loc - 1
    print(f"   Location {loc}: published {col[NIT][i]:.2f}, generated {nit_gen[i]:.2f}, "
          f"difference {col[NIT][i] - nit_gen[i]:+.2f}")
print(f"   altered cells in Locations 11-20: {sum(11 <= l <= 20 for l in ALTERED)} of {len(ALTERED)}")

print("\n6. Which 10-row windows of Table 7 give the published total sums of squares")
print("   (Table 10: 157,104.544 for sulphate; Table 14: 1937.299 for nitrate)?")
for name, y, target in (("SULPHATE", col["SULPHATE (mg/l)"], 157104.544), ("NITRATE published", col[NIT], 1937.299),
                        ("NITRATE generated", nit_gen, 1937.299)):
    hits = [f"{k + 1}-{k + 10}" for k in range(len(y) - 9)
            if abs(((y[k:k + 10] - y[k:k + 10].mean()) ** 2).sum() - target) < 0.001]
    print(f"   {name}: Locations {', '.join(hits) if hits else 'none'}")
