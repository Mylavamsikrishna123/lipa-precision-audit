---
title: "Label-free versus label-light precision audits of deployed classifiers under shift — Research Plan"
type: plan
created: 2026-12-11
updated: 2026-12-11
status: pre-registered
preregistered_by: "MVK, chat instruction 'proceed and do all' (2026-12-11 14:57 IST), after the design and council decision were presented"
methodology: quantitative
author: mixed
design: "[[ppv-audit-shift-design]]"
---

# Label-free versus label-light precision audits — Research Plan

**Research Question:** When a frozen binary classifier meets a shifted population, when do label-free estimates of per-group precision (PPV) go wrong, and how many audit labels make per-group PPV intervals valid and usefully narrow?

**Hypotheses (pre-registered, immutable):**
- **H1 (failure map).** Each label-free estimator has per-group absolute PPV error ≤ 0.03 (median over pools) under the shift its assumption covers, and > 0.05 under at least one shift its assumption does not cover (within-group concept shift or joint shift).
- **H2 (validity).** The design-based audit with betting confidence intervals reaches Holm-corrected joint coverage ≥ 0.95 across groups in every simulated cell (Monte Carlo tolerance: ≥ 0.93 counts as meeting it at 300 audits per cell).
- **H3 (budget).** An audit of at most 200 labels per group gives a mean 95% interval width ≤ 0.15 in every simulated cell.
- **H4 (warning).** A discrepancy check (label-free estimate outside the audit's 90% betting interval at m = 50) detects ≥ 80% of cells where the label-free error exceeds 0.10, with false alarms in ≤ 10% of cells where the error is below 0.02.

**Exploratory (no hypothesis):** what PPI adds over a plain audit (CLT and betting widths), and the real-data results until data access exists.

**Falsification Criteria:**
- H1 is refuted if every label-free estimator stays within 0.05 in every shift, or if an estimator exceeds 0.03 under its own assumption.
- H2 is refuted if any cell has joint coverage < 0.93.
- H3 is refuted if any cell needs more than 200 labels per group for width ≤ 0.15.
- H4 is refuted if detection < 0.80 or false alarms > 0.10.

**Stop Criterion:** Simulation grid as specified below, fixed seed 20261211; real data: the three named datasets, one pre-specified split each.
**Method:** Synthetic two-group populations with controlled shifts; frozen logistic-regression and gradient-boosted classifiers; four label-free estimators; design-based audit of the flagged target pool with i.i.d. draws, betting (hedged-capital, Waudby-Smith & Ramdas) and CLT intervals; Holm across groups.
**Output target:** article (TCSST)
**Language:** en

---

## Data Sources

- Synthetic generator (in notebook), fixed seed — on disk once run.
- Diabetes 130-US hospitals (UCI) — *blocked in cloud workspace*; run on MVK's computer or after the host is allowed.
- ACS PUMS via folktables (census.gov) — *blocked in cloud workspace*; same.
- BRFSS (cdc.gov) — *blocked in cloud workspace*; optional.

## Simulation grid (pre-registered)

- Populations: 8 features, 2 groups, X | Y, A Gaussian; source prevalence 0.30 in both groups; source n = 20,000; target pool n = 30,000.
- Shifts (severity low / high):
  - none;
  - covariate: target resampled with weight exp(β·x₁), β ∈ {0.5, 1.0} (P(Y | X) unchanged);
  - label: group prevalences (0.15, 0.45) and (0.08, 0.60);
  - concept: positives of group 1 shifted toward negatives by δ ∈ {0.3, 0.6} (P(X | Y) changed in one group);
  - joint: covariate (β = 0.5) + label (0.15, 0.45) + concept (δ = 0.3).
- Classifiers: logistic regression; histogram gradient boosting. Threshold 0.5.
- Pools: 3 independent target pools per cell; 300 audits per pool and budget.
- Audit budgets m per group: 25, 50, 100, 200, 400.

## Estimators

Label-free: (1) source PPV; (2) importance-weighted source PPV (domain-classifier density ratio, clipped at the 99th percentile); (3) confidence-based (mean calibrated source posterior over flagged target, CBPE-style); (4) label-shift corrected (Saerens EM per group).
Audit: (5) audit-only, betting CI; (6) audit-only, CLT CI; (7) PPI (λ = 1, surrogate = estimator 4's posteriors), CLT; (8) PPI, betting CI.

## Tasks

### Task 1: Novelty re-check
**Files:** `input/ideas/novelty-check.md`
- [ ] Read in full Asiaee 2026, Kivimäki 2026, Białek 2025, van der Laan 2026, Zhang 2026, Lee 2025
- [ ] Update the novelty file for the benchmark framing; flag any paper that already reports label-free PPV failure against audit budget

### Task 2: Simulation grid
**Files:** `output/data-analysis/ppv_audit_benchmark.ipynb`, `output/data-analysis/results/sim_*.csv`
- [ ] Implement generator, shifts, estimators, betting and CLT intervals
- [ ] Failure control: audit drawn from source flagged pool must lose coverage under shift
- [ ] Run grid; save per-cell tables (error, coverage, joint coverage, width, labels-for-width, warning rates)

### Task 3: Real data
**Files:** same notebook, section "Real data"; `results/real_*.csv`
- [ ] Diabetes-130: source = emergency admissions, target = elective/other; groups = sex; outcome = readmission < 30 days
- [ ] ACS Income: source = CA 2018, target = TX 2018 and CA 2021 (if available); groups = sex
- [ ] Run once data access exists; same estimators, m grid, seeds

### Task 4: Figures and tables
**Files:** `output/data-analysis/results/fig_*.png`
- [ ] Failure map (error by shift × estimator); coverage/width vs m; labels-for-width table; warning check ROC-style table

### Task 5: Draft
**Files:** `output/article/manuscript.docx`
- [ ] Outline (thesis, claim chain); sections; ≤ 25 references; 150–250-word abstract; TCSST template

### Task 6: Review
**Files:** `output/article/reviews/`
- [ ] Constructive and adversarial reviews by separate sessions; citation check; fix or log each Major issue

## Verification

- [ ] Every number in the manuscript traced to a named CSV column
- [ ] H1–H4 each stated as supported, refuted or inconclusive
- [ ] Failure control loses coverage under shift
- [ ] Notebook runs end-to-end from a fresh kernel with fixed seed
- [ ] Both review passes logged

## Deviations Log

- 2026-12-11 · real-data hosts refused by the cloud workspace network; real-data task deferred to MVK's machine or to allowed hosts.
- 2026-12-11 · MVK allowed the hosts; real data run in the workspace. Diabetes-130 (one encounter per patient) and ACS Income re-implemented from the folktables definition without the package (same filters and target). ACS target CA 2021 dropped; only TX 2018 used.
- 2026-12-11 · Joint coverage computed with Bonferroni (α/2 per group) simultaneous intervals instead of Holm: Holm applies to tests, and for simultaneous intervals reduces to Bonferroni here.
- 2026-12-11 · Diabetes-130 classifiers flagged < 5% of validation cases at threshold 0.5, so the pre-specified fallback (top 20% of validation scores) was used.
- 2026-12-11 · Hypothesis outcomes (simulation): H1 supported; H2 supported (min joint coverage 0.98 over 240 cells); H3 refuted (28 of 32 group cells need 400 labels for mean betting width ≤ 0.15); H4 refuted (detection 0.628 over 129 cells, below 0.80; false alarms 0.015 over 181 cells, within 0.10). Source files: table_H1.csv, table_H2_joint_coverage.csv, table_H3_labels.csv, table_H4_warning.csv.
- 2026-12-11 · Internal review (constructive + adversarial, separate AI sessions; not peer review; reports: review-constructive.md, review-adversarial.md) led to exploratory additions, all marked as post-review in the manuscript: exact Clopper–Pearson and Wilson intervals (table_exact_binomial.csv), fine-grid label budgets (table_labels_width015_by_cell.csv, table_real_labels_width015.csv), Newcombe gap interval (table_gap_newcombe.csv), PPI ratio by audit size (table_ppi_ratio.csv), real-data descriptives and EM prevalence diagnosis (table_real_descriptives.csv, table_real_diagnostics.csv), Diabetes sensitivity excluding death/hospice discharges. The pre-registered H1–H4 outcomes are unchanged. The Diabetes threshold fallback was in the analysis code before the real-data run but not in this plan; it is reported as a deviation. A false claim in draft v1 (PPI narrows the betting interval at all sizes) was corrected in v2.
