# LiPA: how many labels does a per-group precision audit need?

Code, configuration and results for the manuscript *Limits of Label-Free Precision Monitoring under Distribution Shift: How Few Labels Does a Per-Group Audit Need?* (M. Vamsi Krishna and S. Sri Harsha, Koneru Lakshmaiah Education Foundation).

Archived version 1.0.0: https://doi.org/10.5281/zenodo.25832499

## Contents

| Path | What it is |
|---|---|
| `LiPA_full_run.ipynb` | The complete code in one notebook, with checkpoints. Sections 1–6 follow the study plan; sections 7–12 are exploratory; section 12 holds the analyses added for the journal revision; section 13 holds the second confirmatory study and the joint-shift analysis (steps 39 and 40). |
| `config.json` | Experimental configuration and random seeds. The notebook sets the same values in its cells; this file documents them. |
| `requirements.txt` | Package versions used (Python 3.13). |
| `plans/` | The study plan with hypotheses H1–H4, and the plan of the revision analyses, each written before the analyses were run. Neither was registered publicly. `confirmatory_plan.md` is the plan of the second study; it was pushed to this repository (commit e93d418) before the study's data were analysed. |
| `results/` | Every result table. |
| `figures/` | The figures of the paper. |

## Run it

The notebook runs on Kaggle, Google Colab or a local computer. A CPU is enough; nothing uses a GPU.

- **Kaggle:** import the notebook, set *Accelerator: None* and *Internet: On*, then run all cells.
- **Colab:** open the notebook, allow Drive access in Step 1, then run all cells.
- **Local:** `pip install -r requirements.txt jupyterlab`, open the notebook and run all cells.

It downloads about 1.2 GB of public data on the first run. Expect about 40 minutes. If the session stops, run Steps 0 and 1 again and then all cells; finished steps are skipped. For an exact match with the reported numbers use the pinned versions (`PIN = True` in Step 0). Other versions change individual figures slightly.

## Reproducibility check

On 2026-12-31 the complete notebook, including steps 37 to 40, was run from start to finish in an empty folder on a second computer (Linux, same package versions). The tables agreed with those in `results/`: all differences were below 0.0004, apart from the timing table. `v5_label_lower_bound.csv` was corrected in this version (the least number of labels for a claimed precision of 0.15 or 0.85 and an error of 0.15 is 35, not 34).

## Data (not redistributed here)

| Dataset | Source |
|---|---|
| Diabetes 130-US Hospitals 1999–2008 | UCI Machine Learning Repository, https://doi.org/10.24432/C5230J (CC BY 4.0) |
| Bank Marketing | UCI Machine Learning Repository, dataset 222 (CC BY 4.0) |
| ACS 2018 1-year person files: CA, TX, NY, FL, IL, PA, GA, WA; second study: AL, AZ, CO, CT, IA, IN, KY, LA, MA, MD, MI, MN, MO, NC, NJ, NV, OH, OK, OR, SC, TN, UT, VA, WI | U.S. Census Bureau, `www2.census.gov/programs-surveys/acs/data/pums/2018/1-Year/` |

SHA-256 of the files used:

```
f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a  diabetes130.zip
6194ade52892ddb0e41903f7d3b49399842f08eeebd42e6b19ee8e417affbf79  acs2018_ca.zip
4a337dd96f2b54ece03934a0125c493627abe3b6e6a4de766f96ccc802e8dfa9  acs2018_tx.zip
e7ff5ef8cf81e6422a216dbb33b8d7fc9ecc4df49252cccd4e82f6784db3e80a  acs2018_ny.zip
3a5bf5862db3a6b4988d36b7ed7da33fb7772bfd06cd7c731896baa2d7e9f2e1  acs2018_fl.zip
5a542d23d9a13824a59841d07fbd5268f76c4b605db28eae8a400734b68060ff  acs2018_il.zip
2df7108a3996b01cf3d3c9e00aadaeab009d611c2d3d1137c10ec33a641a624c  acs2018_pa.zip
12ea4227e8e9f1ecfe89089c79f06bbaff1b5e8679324458d42c5d45188ab2f3  acs2018_ga.zip
d4636db8e0ac80475e9b84b62d6517394802b1c90d5eacc99ab27bb1b28731e0  acs2018_wa.zip
e0bf5f5de5b846e2f18e9d90606637267d46dfa260e0f17bb12e605db5efbeb4  bank.zip
```

## From the paper to the files

| Paper | Files in `results/` |
|---|---|
| H1–H4 (Sections 4.1, 4.2, 4.4; Figures 2–4) | `table_H1.csv`, `table_H2_joint_coverage.csv`, `table_H3_labels.csv`, `table_H4_warning.csv`, `sim_results_long.csv`, `sim_warning_check.csv`, `sim_failure_control.csv`, `table_width_coverage_by_m.csv` |
| Errors on natural shifts (Table 3) | `r1_labelfree_all.csv`, `v3_real_labelfree.csv`, `r1_common_top20.csv`, `v3_auc.csv` |
| Diagnostics; tests between estimators (Section 4.1) | `r1_em_diagnostics.csv`, `r1_block_errors.csv`, `r2_block_tests.csv`, `v4_significance_tests.csv` |
| Label budgets, gap interval (Section 4.2) | `table_exact_binomial.csv`, `table_labels_width015_by_cell.csv`, `table_real_labels_width015.csv`, `table_real_exact_cp.csv`, `table_bonferroni_budget.csv`, `table_gap_newcombe.csv` |
| Wrong or missing labels, safeguards (Table 4) | `r1_audit_reliability.csv`, `v3_real_audit_robustness.csv`, `v3_sim_label_noise.csv` |
| Warning check (Section 4.4, Figure 4) | `v3_sim_warning_cp.csv`, `v3_warning_planning.csv`, `real_warning_check.csv` |
| Label-efficient alternatives (Table 5) | `r1_baselines.csv`, `table_ppi_ratio.csv`; fairness audits: `r2_betting_audit.csv`, `r2_bootstrap_audit.csv`; check against the code of their authors (`extra/check_author_code.py`): `r3_betting_code_check.csv`, `r3_bootstrap_code_check.csv` |
| Limits (Section 4.6, Table 6, Figures 5 and 6) | `v5_labelfree_limits.csv`, `v5_label_lower_bound.csv`, `v5_loo_budget.csv`, `r1_gamma_misspecified.csv`, `r1_gamma_from_audit.csv`, `r1_calibration_uncertainty.csv`, `r2_budget_after_reweighting.csv`, `r1_shift_grid.csv` |
| Second confirmatory study (Sections 3.6, 4.1, 4.4, 4.6, Table 2) | `r3_confirmatory_cells.csv`, `r3_confirmatory_tests.csv`, `r3_confirmatory_blocks.csv`, `r3_width_budget_all_precisions.csv` |
| Joint covariate and concept shift (Sections 3.5, 4.6) | `r3_joint_shift_cells.csv`, `r3_joint_shift_simulation.csv` |
| Small pools and many groups (Section 4.7, Table 7) | `r1_finite_pool.csv`, `r1_finite_pool_need.csv`, `r1_many_groups.csv` |
| Computing time (Section 4.8) | `v4_compute_cost.csv` (varies by machine) |

## AI assistance

The code, analyses, figures and drafts of the text were produced with Claude (Anthropic) under the authors' direction. The authors are responsible for the content.

## Licence

MIT License, see `LICENSE`. The public datasets that the notebook downloads keep their own terms.
