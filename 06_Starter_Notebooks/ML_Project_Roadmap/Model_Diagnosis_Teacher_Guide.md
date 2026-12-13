# Model Diagnosis — Teacher Required Guide / 教师必做诊断指南

**Applies to:** 8 ML projects in this directory (01–08). **Students:** OPTIONAL, default-collapsed diagnostic blocks. **Teacher:** REQUIRED after completing each project's core work. The separate **R — Model Diagnosis and Improvement** notebook is OPTIONAL for students but REQUIRED for teacher professional study.

## Non-negotiable diagnosis protocol / 每个项目必做

1. **Observe / 观察** — Record the actual baseline and model metrics on the same appropriate split; include uncertainty or sample size where relevant. Never fabricate scores.
2. **Locate failures / 定位问题** — Show one grounded artifact (residual/error plot, confusion matrix, cluster distribution, anomaly timeline, user-activity error table, or return-distribution chart).
3. **Hypothesize / 提出假设** — Explain *why* the failure may occur, distinguishing evidence from conjecture.
4. **Controlled experiment / 控制变量实验** — Change exactly one factor on training data, compare on validation or other appropriate held-out development observations. Keep split, seeds and metric fixed where possible.
5. **Interpret / 解释与反思** — State whether the data support the hypothesis, the limitations, and the next practical experiment.

**Teacher completion criteria:** One diagnosis table or plot; one inspectable error pattern; one hypothesis; one controlled comparison; a 3–5 sentence interpretation with no test-driven tuning. Reuse an existing experiment (e.g. Iris C1-G, tree-depth comparison) if it already supplies valid diagnosis evidence—do not require a duplicate run.

**Do not mix evaluation roles:** TRAIN for fitting; VALIDATION for diagnosis, selection and controlled experiments; TEST once for final reporting. Descriptive post-test review is fine, but any subsequent change makes the prior test exploratory rather than a new independent test. For unsupervised learning, do not use revealed species labels to choose K. For RL, separate development/validation seeds from final evaluation seeds.

## Required project-specific tasks / 项目专属必做内容

| Project | Required diagnosis evidence | One-factor intervention and decision |
|---|---|---|
| 01 Bike Sharing | Train vs validation RMSE; validation residual vs prediction; absolute errors grouped by `weathersit`; chronological drift discussion | Learning rate OR one causal feature change, fixed chronological split |
| 02 Iris Classification | Validation confusion matrix, FP/FN, misclassified petal measurements, baseline vs model F1 | Regularization `C` (can reuse existing C1-G) |
| 03 Fashion-MNIST | Keras train/validation loss curves; validation confusion matrix and wrong-image examples | Network width OR epochs OR learning rate at fixed split/seed |
| 04 Iris Model Comparison | Train/val F1 gap across logistic/tree/forest/boosting; tree depth plot | Decision-tree max_depth; shared Project 02 test is NOT fresh evidence |
| 05 Iris KMeans | Silhouette, cluster sizes, scaled-vs-raw comparison and stability | K OR scaling OR random seed; NO labels before model selection |
| 06 NAB Temperature | Validation false alarms/misses over time, precision/recall/F1; temporal error plot | Validation threshold OR past-only rolling feature with `shift(1)` |
| 07 MovieLens | Validation RMSE by method, user-activity/item-popularity error breakdown; coverage limitation | Neighbor count `k`; no held-out ratings in fit/similarity |
| 08 Lunar Lander | Paired validation-seed episode returns, mean/std, failure episodes | Training steps OR exploration fraction; final seeds untouched |

## Standard teacher evidence template / 每次复制填写

```text
Project:
Baseline / candidate / metric:
Data split and sample size:
Observed diagnostic figure/table:
Failure pattern (what the evidence actually shows):
Hypothesis (not yet established):
Controlled change / unchanged factors / validation metric:
Results before vs after:
Interpretation (support/refute/inconclusive):
Limitations / next experiment:
```

## Quick API map / 教师工具速查

- **Regression:** `sklearn.metrics.root_mean_squared_error`; `np.abs(y_val - model.predict(X_val))`; `pd.DataFrame(...).groupby(...)`; `plt.scatter(pred, residual)`.
- **Classification:** `sklearn.metrics.confusion_matrix`, `f1_score`, `classification_report`; `np.flatnonzero(y_val != prediction)`.
- **Neural nets:** `History.history` keys such as `loss`, `val_loss`; validation-set `confusion_matrix`.
- **Clustering:** `silhouette_score`, `np.bincount(labels)`, repeated seeds; hide ground truth until after unsupervised selection.
- **Anomaly detection:** temporal score plots; precision/recall tradeoffs; causal rolling features using previous data only.
- **Recommendation:** grouped rating residuals, sparsity and coverage; RMSE is NOT a top-N ranking measure.
- **Reinforcement learning:** compare paired episode returns over matched development seeds, then evaluate final policy on separate final seeds.

## Student policy / 学生负担控制

The new notebook sections are **OPTIONAL, default-collapsed in Google Colab** via notebook `metadata.colab.collapsed_sections`. They include prompts and an optional TODO cell but no published teacher answers. A student can finish the original core and its existing required course-completeness checkpoints without doing these sections. The standalone R notebook remains a deep-dive option for students.

**Teacher policy:** Do all eight project-specific diagnosis tasks when taking each project yourself. The 01 Bike Sharing Teacher notebook also includes an executable required example on TRAIN and VALIDATION. For Projects 02–08 the official student notebooks still intentionally contain no answer keys; this teacher guide is the required evaluation rubric, not a public solution bank.
