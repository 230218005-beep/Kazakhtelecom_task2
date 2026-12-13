# Kazakhtelecom — Project 2 Task 2: Data Analytics

## Business question
Can peak-hour workload explain longer manual-review queues, and is an international spoofing indicator associated with confirmed fraud in an illustrative call-level dataset?

## Company context and public evidence
1. Orda.kz (20 Apr 2026), reporting Kazakhtelecom's statement about approximately 6% interception and the staffing challenge: https://en.orda.kz/kazakhstan-begins-intercepting-fraudulent-calls-10166/
2. Kazakhstan Ministry of Internal Affairs / gov.kz, 2025: more than 19 million spoofed calls blocked with telecom operators: https://www.gov.kz/memleket/entities/qriim/press/news/details/1137255?lang=ru
3. National Bank of Kazakhstan (11 Jun 2025), Anti-Fraud Center context and telephone fraud: https://nationalbank.kz/en/news/informacionnye-soobshcheniya/17702
4. Kcell (8 Sep 2026), 30,000+ suspicious calls redirected to Kazakhtelecom's anti-fraud call center: https://kcell.kz/press-releases/2063

Source access date: 13 December 2026.

## Bottleneck
Manual review capacity: suspicious calls queue for human review, particularly when traffic is high.

## Hypotheses
- H1 test: H0 mean queue wait is equal in peak and off-peak; H1 peak mean is higher. Welch independent-samples t-test.
- H2 test: H0 confirmed-fraud proportions are equal with/without international spoof indicator; H1 proportions differ. Pearson chi-square test.
- Significance level: alpha = 0.05.

## Dataset disclosure
**All call-level records are simulated** using NumPy random seed 42. Public sources establish the business context only; they do not supply individual call data. Do not represent these rows or test results as actual Kazakhtelecom performance.

## Repository structure
- `data/data_raw.csv` — raw simulated data with controlled data-quality issues
- `data/data_clean.csv` — cleaned dataset
- `data/data_dictionary.csv` — column definitions, types, units, ranges and missing-value handling
- `notebooks/analysis.ipynb` — reproducible analysis
- `analysis.py` — standalone statistical tests
- `reports/data_note.pdf` — sources, simulation, cleaning, bias and limitations
- `reports/memo.pdf` — one-page management memo

## Reproduce
Install `pandas`, `numpy`, `scipy`, `jupyter`, then open `notebooks/analysis.ipynb` or run `python analysis.py` from the repository root.

## Cleaning summary
- Parsed timestamps and numeric fields.
- Removed 3 duplicate call IDs.
- Imputed missing values in selected numeric fields using medians.
- Checked valid ranges and binary flags.
- Derived `peak_period`.

## Important limitations
The data is synthetic and designed to demonstrate hypothesis testing. The fraud label generation uses the spoof indicator and related risk signals, so H2 is not independent empirical evidence. Real operational use requires anonymized company call logs and independently verified labels.
