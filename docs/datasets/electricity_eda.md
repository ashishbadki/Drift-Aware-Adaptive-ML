# Electricity dataset: exploratory data analysis

Analysis date: 24 December 2026  
Input: `data/raw/electricity.csv`  
Scope: all rows in the local CSV; statistics are descriptive and use the full dataset.

## Coverage of the requested EDA topics

| Topic | Coverage in this report |
| --- | --- |
| Dataset overview | Data and interpretation; dataset dimensions and schema |
| Missing values and duplicates | Quality and structure |
| Schema and numerical validation | Data and interpretation; quality and structure |
| Target distribution | Target and associations |
| Daily sequence structure | Daily sequence structure |
| Chronological reconstruction | Chronological reconstruction and its limits |
| Feature distribution analysis | Numeric distributions |
| Temporal feature analysis | Variation across the supplied sequence |
| Feature relationships and correlation | Target and associations |
| Outlier and anomaly investigation | Numeric distributions; outlier and anomaly investigation |
| EDA report and conclusions | Executive findings; research conclusions and recommendations |

## Executive findings

- The dataset has **45,312 observations**, eight predictors and a binary target. There are no missing values, infinite numeric values, exact duplicate rows or duplicate predictor combinations.
- The target is moderately imbalanced: **57.55% DOWN** and **42.45% UP**. Always predicting DOWN gives 57.55% accuracy on this entire file; this is a descriptive reference, not a held-out score.
- The normalized `date` field decreases five times and has 11 values shared by two different `day` codes. It is not a reliable unique day identifier or a verified chronological sorting key. Preserve the original sequence as supplied, but verify its chronology against original source metadata before interpreting it as time.
- The `UP` rate varies considerably across period and day codes, and feature distributions vary across consecutive file segments. These are useful signals for drift research, but do not establish concept drift or causation.
- Price and demand are associated with the target. Before modeling, establish when each feature becomes available relative to the prediction target; contemporaneous prices could leak target information.

## Data and interpretation

The project's download script identifies OpenML dataset 151 as the source. This report analyzes the local exported CSV rather than independently verifying its provenance or original timestamps. The numeric fields other than `day` lie in [0, 1]; the CSV contains normalized values, not directly interpretable physical units. The exact normalization, day-code mapping, target construction, and feature availability should be confirmed from the original metadata. No calendar dates can be recovered confidently from this file alone.

| Column | Type | Distinct values | Interpretation from name |
| --- | --- | ---: | --- |
| date | float | 933 | Normalized date-like value |
| day | integer | 7 | Day code, 1–7 |
| period | float | 48 | Normalized within-day period |
| nswprice | float | 4,089 | NSW price |
| nswdemand | float | 5,266 | NSW demand |
| vicprice | float | 3,798 | Victoria price |
| vicdemand | float | 2,846 | Victoria demand |
| transfer | float | 1,878 | Transfer measure |
| class | string | 2 | UP or DOWN target |

## Quality and structure

All nine columns have zero nulls; all eight numeric columns have zero infinite values. There are zero exact duplicates and zero duplicates after removing `class`. There are no constant columns. All seven normalized numeric columns fall within [0, 1]; `day` ranges from 1 to 7. These checks do not establish whether the measurements are accurate or whether placeholders have been encoded as ordinary values.

There are 944 distinct (`date`, `day`) groups. Each has 48 rows and 48 distinct `period` values. Of 933 distinct `date` values, 922 occur in 48 rows and 11 occur in 96 rows, each with two different day codes. Consequently, grouping by `date` alone merges some groups. A complete group by these fields is a structural observation, not proof that every real-world day is present.

The original row order has five decreases in `date`, at zero-based row indices 25,488, 34,896, 35,232, 36,240 and 40,704. The last is a decrease from 1.000000 to 0.867307. Sorting by `date` may interleave distinct sequences and should not be used as a chronology repair without source validation. The original order is useful for reproducible sequence-based exploration, but its chronology also remains unverified.

## Daily sequence structure

Divide the file, in its supplied order, into consecutive blocks of 48 rows, starting at row 0. There are exactly 944 such blocks. Every block contains one `date` value, one `day` value and 48 strictly increasing period values. Since the entire file has only 48 distinct period values, each block contains the same complete set. The 943 block-to-block transitions all advance the day code by one, with wraparound from 7 to 1: there are 809 transitions of +1 and 134 transitions of −6. This is strong internal evidence of a regular day-code sequence, though it does not prove that calendar days are complete or that the source contains no missing whole weeks.

## Chronological reconstruction and its limits

A reproducible **candidate relative sequence** can be constructed from the supplied file order: assign `block_id = row_index // 48` and use the increasing `period` within each block. Retain the original row index, normalized `date` and `day` as separate columns. This preserves the observed daily and period sequence, including all five date decreases, without inventing calendar dates or rearranging records. The regular day-code transitions support this candidate order; they do not validate its real-world chronology, elapsed gaps, or mapping to calendar dates.

For an actual chronological reconstruction, compare these block identifiers, day codes and reset boundaries with original dated records and documented preprocessing. Obtain authoritative dates and join using a verified record key or documented mapping, checking all 944 blocks and 48 periods per block. Investigate whether resets arise from encoding, source concatenation or another process. Neither sorting the normalized `date` nor assigning successive calendar days is justified by the CSV alone. Until externally validated, sequence-window analyses below describe **file order** and must not be presented as verified time or calendar-based drift.

## Numeric distributions

Summary statistics below use sample standard deviation; prices, demand and transfer are normalized.

| Feature | Mean | Std | Min | 25% | Median | 75% | 95% | Max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| date | 0.4991 | 0.3403 | 0 | 0.0319 | 0.4563 | 0.8805 | 0.9080 | 1 |
| day | 4.0032 | 1.9987 | 1 | 2 | 4 | 6 | 7 | 7 |
| period | 0.5000 | 0.2948 | 0 | 0.2500 | 0.5000 | 0.7500 | 0.9574 | 1 |
| nswprice | 0.0579 | 0.0400 | 0 | 0.0351 | 0.0487 | 0.0743 | 0.1066 | 1 |
| nswdemand | 0.4254 | 0.1633 | 0 | 0.3091 | 0.4437 | 0.5360 | 0.6840 | 1 |
| vicprice | 0.0035 | 0.0102 | 0 | 0.0023 | 0.0035 | 0.0035 | 0.0059 | 1 |
| vicdemand | 0.4229 | 0.1210 | 0 | 0.3723 | 0.4229 | 0.4693 | 0.6411 | 1 |
| transfer | 0.5005 | 0.1534 | 0 | 0.4149 | 0.4149 | 0.6057 | 0.8018 | 1 |

Both price distributions have long upper tails: the 99th percentile is 0.1599 for `nswprice` and 0.0094 for `vicprice`, while each reaches 1. Using the 1.5 × IQR rule flags 890 NSW price, 83 NSW demand, 3,683 Victoria price, 6,052 Victoria demand and 420 transfer observations. These are statistical flags, not confirmed errors; repeated values and skew make the rule especially sensitive. Investigate them rather than automatically removing them. The repeated central values in Victoria price and demand and transfer merit source-level investigation for possible filling or other preprocessing; their cause cannot be established from these summaries.

## Target and associations

| Class | Count | Share |
| --- | ---: | ---: |
| DOWN | 26,075 | 57.55% |
| UP | 19,237 | 42.45% |

Mean normalized NSW price is 0.0755 for UP and 0.0448 for DOWN; mean NSW demand is 0.4889 versus 0.3786. Victoria demand means are 0.4559 and 0.3986, and transfer means are 0.4787 and 0.5166, respectively. These are associations, not causal effects.

Pearson correlations with an UP indicator are 0.379 for NSW price, 0.334 for NSW demand, 0.234 for Victoria demand, 0.155 for period, −0.122 for transfer, and 0.065 for Victoria price. The day and date correlations are −0.048 and −0.006; numeric correlation is a limited summary for categorical day and potentially nonlinear patterns. Among predictors, NSW and Victoria demand correlate at 0.669, Victoria demand and transfer at −0.556, and period and NSW demand at 0.446. Correlation does not detect all dependencies.

The UP share ranges from 39.46% for day code 6 to 47.99% for day code 1. Across the 48 period values, it ranges from 4.98% at period 0.127660 to 69.28% at period 0.382979. Day codes are left unmapped because their weekday meanings have not been verified. Consecutive labels in the supplied row order match 85.33% of the time; this is descriptive and is not a valid predictive baseline unless the previous label is actually available at prediction time.

## Variation across the supplied sequence

The table divides the file into ten approximately equal, consecutive row blocks. It does not sort on `date`; row indices are zero-based and inclusive. Differences can reflect time, ordering artifacts, or other changes. Full-data comparisons are exploratory, not formal drift tests.

| Block | Row indices | UP % | Mean NSW price | Mean transfer |
| ---: | --- | ---: | ---: | ---: |
| 1 | 0–4,531 | 39.56 | 0.0727 | 0.4149 |
| 2 | 4,532–9,063 | 45.45 | 0.0685 | 0.4149 |
| 3 | 9,064–13,594 | 48.38 | 0.0752 | 0.4149 |
| 4 | 13,595–18,125 | 41.38 | 0.0616 | 0.4294 |
| 5 | 18,126–22,656 | 39.99 | 0.0454 | 0.5564 |
| 6 | 22,657–27,187 | 41.73 | 0.0414 | 0.4746 |
| 7 | 27,188–31,718 | 39.11 | 0.0390 | 0.6511 |
| 8 | 31,719–36,249 | 38.69 | 0.0407 | 0.5844 |
| 9 | 36,250–40,780 | 45.09 | 0.0715 | 0.5562 |
| 10 | 40,781–45,311 | 45.16 | 0.0627 | 0.5086 |

The remaining feature means for the same blocks are shown below. The blocks differ by one row in size and do not necessarily align with daily boundaries. For example, NSW demand varies between 0.3465 and 0.5294 across these blocks, and Victoria demand between 0.3678 and 0.5097. The first three blocks have identical rounded Victoria price, Victoria demand and transfer means; repeated observations are examined below. These comparisons do not distinguish seasonal effects, preprocessing or drift.

| Block | Mean NSW demand | Mean Victoria price | Mean Victoria demand |
| ---: | ---: | ---: | ---: |
| 1 | 0.4691 | 0.0035 | 0.4229 |
| 2 | 0.3963 | 0.0035 | 0.4229 |
| 3 | 0.3465 | 0.0035 | 0.4229 |
| 4 | 0.3823 | 0.0036 | 0.4177 |
| 5 | 0.5176 | 0.0030 | 0.4596 |
| 6 | 0.3978 | 0.0028 | 0.3729 |
| 7 | 0.4042 | 0.0034 | 0.3678 |
| 8 | 0.4152 | 0.0025 | 0.4102 |
| 9 | 0.5294 | 0.0046 | 0.5097 |
| 10 | 0.3957 | 0.0043 | 0.4225 |

## Outlier and anomaly investigation

The most frequent Victoria price value, 0.003467, occurs 17,427 times (38.46%); Victoria demand value 0.422915 occurs 17,425 times (38.46%); and transfer value 0.414912 occurs 17,480 times (38.58%). By comparison, the most frequent NSW price and demand values occur in 0.85% and 0.07% of rows, respectively. This concentration warrants inspection of the original collection and preprocessing: the values may be valid or may reflect filling or another transformation, and the local data does not identify the cause.

At the normalized lower bound, NSW price has 29 zeros and Victoria price 35; each demand feature and transfer has one zero. Each of these five features has one observation at 1. These endpoints are not automatically errors, particularly with normalized data. The sole maximum NSW price occurs at row 27,345 and the sole maximum Victoria price at row 27,291; their original units and causes remain unknown. Review the observations and neighboring records against source documentation before making cleaning decisions. The IQR counts above flag unusual marginal values but do not identify multivariate anomalies or prove any individual record faulty.

## Research conclusions

The dataset is structurally complete at the level of the observed 48-row blocks, with moderate class imbalance, substantial period effects, correlated demand features and changes across file-order blocks. The repeated values and ambiguous normalized dates are material constraints for adaptive ML: a detector could react to collection or preprocessing changes as well as genuine changes in the market. Feature shifts and changing class rates are evidence to investigate, not proof that the relationship between features and target has changed. A credible drift study needs verified time ordering, a clearly defined prediction horizon, leakage-safe inputs and evaluation against fixed and adaptive baselines.

## Recommendations

1. Verify original timestamps, target definition, normalization and feature availability. Resolve the date resets before claiming a chronological evaluation or measuring real-world drift.
2. Once ordering is verified, use forward splits or rolling evaluation, with preprocessing fitted only on training data. Keep the final test period untouched. If target windows overlap, use an appropriate gap.
3. Compare majority-class and, only when feasible, previous-label baselines. Report balanced accuracy, per-class precision and recall, F1, confusion matrices and calibration alongside accuracy.
4. Track feature distributions and class rates by consecutive verified time windows, day and period. Test changes with methods appropriate for serial dependence; changes in marginal distributions alone do not prove concept drift.
5. Investigate repeated values, extreme prices, and possible preprocessing artifacts against the original source before deciding on cleaning or transformation. Do not remove outliers solely because of IQR flags.

## Reproduction

Read the CSV with pandas and use `describe(percentiles=[.01, .05, .25, .5, .75, .95, .99])`, `isna`, `duplicated`, `numpy.isinf`, `groupby`, `crosstab` and Pearson `corr`. For the sequence table, apply `numpy.array_split` to the original row indices into ten blocks; calculate the UP proportion and feature means within each. The existing `scripts/electricity_eda.py` contains additional exploratory checks; its date-sorted bins should not be interpreted as verified chronological periods given the resets.

For the candidate daily sequence, assign zero-based `block_id = numpy.arange(len(df)) // 48`, then check each block's `date` and `day` uniqueness, count and strictly increasing `period`; compare adjacent block day codes. For modes and endpoints, use `value_counts()` and equality to 0 and 1. IQR flags use values strictly outside `[Q1 - 1.5 * IQR, Q3 + 1.5 * IQR]` with pandas' default quantile interpolation. No observations were removed for this report.
