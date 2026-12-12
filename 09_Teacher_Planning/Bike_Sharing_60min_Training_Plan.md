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

## Four lessons × 60 minutes (240 minutes total)

| Lesson | Focus and scaffolding | Target by end |
|---|---|---|
| 1 | Guided batches 1–3, attempt → correct → rebuild | Data acquisition, EDA, dates, features, chronological split and baseline validation (7 cells) |
| 2 | Guided batches 4–6, attempt → correct → rebuild | Complete core workflow through final testing (19 cumulative cells) |
| 3 | TODO-only reconstruction, then fade to framework-only prompts | Independently reconstruct all 19 core cells; progressively remove detailed hints |
| 4 | Blank Notebook independent reconstruction | Recreate the complete workflow, including task order and required decisions, without a provided task skeleton |

These are target timings for students with Python foundations, not a demonstrated classroom completion guarantee. Advance based on observed reconstruction ability rather than attendance.

### Lesson 1 — Data to baseline

| Minutes | Activity |
|---|---|
| 0–20 | Batch 1: load, EDA, date conversion, duplicate-date check, chronological sort and reset index. |
| 20–35 | Batch 2: categorical/numerical features, X/y, 60/20/20 chronological split and provided self-check. |
| 35–50 | Batch 3: DummyRegressor, validation predictions, RMSE and MAE. |
| 50–60 | Hide teacher code; rebuild batches 1–3 with TODOs, run and correct. If time is short, finish the reconstruction before adding the next batch. |

### Lesson 2 — Initial model, tuning and final testing

| Minutes | Activity |
|---|---|
| 0–5 | Recall the first three batches and confirm the existing data and baseline outputs. |
| 5–30 | Batch 4: ColumnTransformer, StandardScaler, OneHotEncoder, SGDRegressor, TransformedTargetRegressor, named Pipeline, training and validation comparison. |
| 30–45 | Batch 5: concat train/validation, PredefinedSplit, parameter grid, GridSearchCV and best estimator. |
| 45–55 | Batch 6: retrain baseline on train + validation, predict and evaluate the final test set. |
| 55–60 | Rebuild or correct the weakest newly introduced cells. Record the outputs; do not tune on test results. |

### Lesson 3 — Full reconstruction with fading scaffolds

| Minutes | Activity |
|---|---|
| 0–5 | Recall the workflow in order without viewing the teacher solution. |
| 5–40 | Rebuild all 19 core cells in the Student Notebook using only TODOs and API references. |
| 40–55 | Hide detailed TODOs; reconstruct selected weak batches from task headings and the overall framework alone. |
| 55–60 | Run, check, correct and record remaining errors. |

Framework-only practice is integrated here rather than assigned an entire separate lesson. If full TODO-only reconstruction is unfinished, complete it before reducing prompts.

### Lesson 4 — Blank Notebook independent reconstruction

| Minutes | Activity |
|---|---|
| 0–5 | Independently outline the complete workflow and required decisions. |
| 5–50 | Rebuild the complete core workflow in a fresh blank Notebook. The dataset setup may be supplied; official API documentation and cheat sheets are allowed. Do not view the teacher solution, detailed TODOs, or copy previously completed cells. |
| 50–60 | Run, check and correct the workflow; verify the chronological split, validation-based selection and final test evaluation. |

Students who demonstrate the final independent reconstruction standard earlier may advance sooner. Students who need more time receive targeted practice; do not waive the independent reconstruction checkpoint.

## Checkpoints and feedback

- After each batch: student runs cells, checks outputs, corrects errors, and reconstructs the relevant code. Teacher checks actual code, not verbal recall alone.
- Batch 1: distinguish attributes and methods; correct `pd.to_datetime(df["dteday"])`, column-specific duplicate count and `sort_values("dteday").reset_index(drop=True)`; store transformed data back in the correct variable.
- Batch 2: verify 438/146/147 chronological rows; exclude target leakage columns.
- Batches 3–4: verify baseline and initial model validation predictions use the same split and metrics; preprocessing is fitted through the Pipeline.
- Batches 5–6: validation only for selecting settings; the chosen model is refitted on train + validation, and the test set is evaluated only at the end.
- If students cannot reconstruct within the target time, prioritize independent correction and move unfinished work to the next session before adding new material. Do not remove later independent practice to maintain the calendar.

## Optional experiments and further analysis

Stage 04 learning-rate comparison, scaling ablation, PolynomialFeatures, time-aware cross-validation, joint search and residual plots remain optional extensions, not prerequisites for the four core lessons. The required three-value learning-rate grid search remains in the core route. Regularization remains Course 1 Week 3. Use the [Model Analysis & Diagnosis resource map](../05_Resources/Model_Analysis_and_Diagnosis_Video_Map.md) alongside Project R in Course 2 Week 3 for deeper model analysis.

**Teaching decision:** the first two lessons progressively extend a single workflow instead of assigning an hour to each small batch. Lesson 3 combines TODO-only practice with framework-only remediation; lesson 4 verifies independent reconstruction. This project-specific schedule does not change the club's general lesson length or promotion standards.
