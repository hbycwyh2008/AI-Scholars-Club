# Bike Sharing Regression — 60-Minute Cumulative Training Plan

Updated: 2026-12-12. L2 · Andrew Ng ML Course 1 Week 1–2.

## Goal and scope

Independently rebuild the complete 19-cell core ML workflow with standard scikit-learn APIs. Use the [Student Notebook](../06_Starter_Notebooks/ML_Project_Roadmap/01_Bike_Sharing_Regression_Student.ipynb) ([Open in Colab](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/01_Bike_Sharing_Regression_Student.ipynb)). The existing DEFINE → PLAN → TRY → ITERATE → REFLECT → TRANSFER framework, exact task order and variable names remain unchanged.

Prerequisites: basic Python, Pandas and the Week 1–2 mathematical mini labs. Run the supplied Dataset Setup; do not memorize download or notebook styling code. Do not reteach model mathematics during coding drills unless a misunderstanding blocks progress. API imports, signatures and parameter names may be looked up; focus on reconstructing the workflow rather than memorizing syntax.

## Six code batches (not six separate lessons)

| Batch | Exact notebook tasks | Core cells |
|---|---|---:|
| 1 | 1 Load the Dataset; 2 EDA; 3 Prepare Dates | 3 |
| 2 | A1 Prepare Features; A2 Split the Data | 2 |
| 3 | B1 Train the Baseline; B2 Evaluate the Baseline | 2 |
| 4 | C Data Preprocessing; D1 Create the Regression Model; D2 Build a Pipeline; E1 Train the Model; E2 Validate and Compare | 5 |
| 5 | F1 Prepare Validation Split; F2 Define the Parameter Grid; F3 Hyperparameter Tuning; F4 Select the Best Model | 4 |
| 6 | G1 Train the Final Baseline; G2 Predict the Test Set; G3 Final Evaluation | 3 |

Dataset Setup and provided self-check cells are not counted as independent coding tasks.

## Six lessons × 60 minutes (360 minutes total)

| Lesson | Focus and scaffolding | Target by end |
|---|---|---|
| 1 | Guided batches 1–3, attempt → correct → rebuild | Data acquisition, EDA, dates, features, chronological split and baseline validation (7 cells) |
| 2 | Rebuild lesson 1; guided batch 4 | Full initial model through E2 (12 cumulative cells) |
| 3 | Rebuild lessons 1–2; guided batches 5–6 | Complete core workflow through final testing (19 cumulative cells) |
| 4 | TODO-only reconstruction | All 19 cells without viewing the teacher solution; detailed TODOs allowed |
| 5 | Framework-only reconstruction | All 19 cells from task headings and framework, without detailed TODOs |
| 6 | Blank Notebook independent reconstruction | Recreate the complete workflow, including its order and required decisions, without a provided task skeleton |

These are target timings for students with Python foundations, not a demonstrated classroom completion guarantee. Advance based on observed reconstruction ability rather than attendance.

### Lesson 1 — Data to baseline

| Minutes | Activity |
|---|---|
| 0–20 | Batch 1: load, EDA, date conversion, duplicate-date check, chronological sort and reset index. |
| 20–35 | Batch 2: categorical/numerical features, X/y, 60/20/20 chronological split and provided self-check. |
| 35–50 | Batch 3: DummyRegressor, validation predictions, RMSE and MAE. |
| 50–60 | Hide teacher code; rebuild batches 1–3 with TODOs, run and correct. If time is short, finish the reconstruction before adding the next batch. |

### Lesson 2 — Initial model

| Minutes | Activity |
|---|---|
| 0–15 | Reconstruct batches 1–3 with TODOs (without teacher code). |
| 15–30 | C: ColumnTransformer, StandardScaler, OneHotEncoder. |
| 30–45 | D1–D2: SGDRegressor, TransformedTargetRegressor and named Pipeline. |
| 45–55 | E1–E2: fit, predict, evaluate and compare validation metrics. |
| 55–60 | Independently reconstruct or correct batch 4's weakest code cells. |

### Lesson 3 — Tune and test

| Minutes | Activity |
|---|---|
| 0–20 | Cumulative reconstruction of batches 1–4; use TODOs and API reference, not the teacher code. |
| 20–40 | Batch 5: concat train/validation, PredefinedSplit, parameter grid, GridSearchCV and best estimator. |
| 40–50 | Batch 6: retrain baseline on train + validation, predict and evaluate the final test set. |
| 50–60 | Rebuild the weakest F/G cells and record validation/test results and remaining issues. Do not tune based on test performance. |

### Lessons 4–6 — Gradual removal of scaffolding

Each 60-minute session: 5 minutes recall/plan, 45 minutes independent reconstruction, 10 minutes run/check/correct. In lesson 4 use the Student Notebook's detailed TODOs. In lesson 5 retain only the project framework and task headings (no detailed TODOs). In lesson 6 start a new empty Notebook; the dataset setup may be supplied and official API documentation or a cheat sheet may be used in every lesson. Rebuild without copying the teacher solution or previous completed cells.

## Checkpoints and feedback

- After each batch: student runs cells, checks outputs, corrects errors, and reconstructs the relevant code. Teacher checks actual code, not verbal recall alone.
- Batch 1: distinguish attributes and methods; correct `pd.to_datetime(df["dteday"])`, column-specific duplicate count and `sort_values("dteday").reset_index(drop=True)`; store transformed data back in the correct variable.
- Batch 2: verify 438/146/147 chronological rows; exclude target leakage columns.
- Batches 3–4: verify baseline and initial model validation predictions use the same split and metrics; preprocessing is fitted through the Pipeline.
- Batches 5–6: validation only for selecting settings; the chosen model is refitted on train + validation, and the test set is evaluated only at the end.
- If students cannot reconstruct within the target time, prioritize independent correction and move unfinished work to the next session before adding new material. Do not remove later independent practice to maintain the calendar.

## Optional experiments and further analysis

Stage 04 learning-rate comparison, scaling ablation, PolynomialFeatures, time-aware cross-validation, joint search and residual plots remain optional extensions, not prerequisites for the six core lessons. The required three-value learning-rate grid search remains in the core route. Regularization remains Course 1 Week 3. Use the [Model Analysis & Diagnosis resource map](../05_Resources/Model_Analysis_and_Diagnosis_Video_Map.md) alongside Project R in Course 2 Week 3 for deeper model analysis.

**Teaching decision:** the first three lessons progressively extend a single workflow instead of assigning an hour to each small batch. The last three lessons test reconstruction with reduced guidance. This project-specific schedule does not change the club's general lesson length or promotion standards.
