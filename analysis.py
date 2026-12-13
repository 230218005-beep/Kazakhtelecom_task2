"""
Kazakhtelecom Task 2 — reproducible analysis
Synthetic educational dataset. Random seed: 42.
Run: python analysis.py
"""
import pandas as pd
from scipy import stats

df = pd.read_csv("data/data_clean.csv", parse_dates=["call_timestamp"])
peak = df.loc[df["peak_period"] == "Peak", "queue_wait_min"]
offpeak = df.loc[df["peak_period"] == "Off-peak", "queue_wait_min"]
t_stat, p_t = stats.ttest_ind(peak, offpeak, equal_var=False)
print("H1: Peak vs off-peak queue wait")
print("Peak mean:", peak.mean(), "Off-peak mean:", offpeak.mean())
print("Welch t-statistic:", t_stat, "p-value:", p_t)

table = pd.crosstab(df["international_spoof_flag"], df["confirmed_fraud"])
chi2, p_chi, dof, expected = stats.chi2_contingency(table)
print("\\nH2: International spoof indicator vs confirmed fraud")
print(table)
print("Chi-square:", chi2, "df:", dof, "p-value:", p_chi)
