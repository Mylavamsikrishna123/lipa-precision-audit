# Plan for the confirmatory study and the joint-shift analysis (TCSST-26-922)
Written 2026-12-31 and pushed before any of the data named in part M was downloaded into the analysis or any result below was computed. (Three small state files were requested once to test that the server answers; their contents were discarded.) Everything listed is reported, whatever the outcome. Seed 20261234.

## M. Confirmatory study on states not used before (R1.4, R1.5, R2.6, R2.7)
Data: ACS 2018 one-year person files of 24 states that appear nowhere in the paper so far: AL, AZ, CO, CT, IA, IN, KY, LA, MA, MD, MI, MN, MO, NC, NJ, NV, OH, OK, OR, SC, TN, UT, VA, WI. A random permutation of this alphabetical list with seed 20261234 is cut into 12 consecutive pairs (source, target). No state is used twice, so the 12 populations share neither source nor target.
Tasks: income and public coverage, defined as in the paper. Groups: sex. Classifiers, split, calibration, threshold rule and the seven estimators: exactly the code of notebook step 30. 12 x 2 x 2 x 2 = 96 cells of pair, task, classifier and group. An error means the absolute error of a label-free estimate in a cell; a check means the exact 90% Clopper-Pearson warning check, with exact alarm probabilities.

Confirmatory hypotheses:
- C1 (H4 with the Clopper-Pearson interval, 50 labels): mean alarm probability >= 0.80 over estimator x cell combinations with error > 0.10, and <= 0.10 over those with error < 0.02.
- C2: the same with 100 labels.
- C3: each of the seven estimators has an error above 0.10 in at least one cell.
- C4: the seven estimators differ (Friedman statistic, permutation of estimators within the 12 populations after averaging over tasks, classifiers and groups, p < 0.05), and label-shift EM and BBSE have the two worst mean ranks.
- C5: a fixed budget of 1.5 (score calibration) misses the true precision in at least 10% of the cells.
- C6: the upper limit on the odds change computed from an audit of 100 labels is at least the true change with probability >= 0.90 in every cell (exact binomial calculation).
Reported without a hypothesis: errors by estimator; cells covered at budgets 1.25, 2 and 3; checks at 160 labels; the test without EM and BBSE.

The label budgets for interval width need no data: expected width and coverage of the exact interval are functions of the precision alone. We compute the number of labels for a mean width of 0.15 over a grid of all precisions from 0.01 to 0.99.

## L. Joint covariate and concept shift (R2.2). Exploratory
Proposition 3 defines the budget on the odds given all features, after conditioning on the observed target features. Checks:
- Simulation with known outcome probability: the covariate shifts of the paper (beta 0, 0.5, 1) combined with odds shifts of known size (common factor, and independent factors per case, budget 1.5). Share of runs in which the true expected precision lies in the feature-level range, the reweighted score range and the original score range, and their widths. 200 runs.
- Real data, all 274 cells: feature-level range from a source outcome model (logistic stacking, on the validation set, of the logits of logistic regression, gradient boosting and a random forest, with a group intercept). Half-width at budgets 1.5 and 2, budget needed, and coverage, against the score range and the reweighted score range.
- Range when at most a share 0.25 or 0.5 of the flagged cases shifts: half-width at budgets 1.5 and 2.

## N. Audit code of the original authors (R1.9). Exploratory
- Betting audit: wealth paths of our code against `methods.py` of github.com/bchugg/auditing-fairness on 200 random sequences.
- Bootstrap audit: package `fairaudit` 0.0.1 (confidence intervals, `prob_bound` rescaling, w_0 = infinity, 500 bootstrap samples) on the 36 pairs and the 14 race x sex sets at 50 and 200 labels per group, 100 repetitions, on the same draws as LiPA: joint coverage and mean width.

## Note added after the study
Parts L and M were run as planned. Part N (comparison with the audit code of the original authors) was not run: executing third-party code was not permitted in the working environment. The paper states that both fairness audits are re-implementations.
