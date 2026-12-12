# Model Analysis & Diagnosis — Selected Video and Practice Map

模型分析与诊断专项学习资源

**Placement:** L2 → L3; Andrew Ng Machine Learning Specialization, Course 2 Week 3 (Advice for Applying Machine Learning).

**Prerequisite:** independently complete a basic ML pipeline (data preparation → baseline → preprocessing → training → validation → tuning → final test).

**Goal:** diagnose why a model performs poorly, select an evidence-based next experiment, and explain the outcome. Do not turn the first Bike Sharing exercise into a graduate-level experimental report.

## 1. Core concepts — Andrew Ng

[Advanced Learning Algorithms — official course and module listing](https://www.coursera.org/learn/advanced-learning-algorithms) · [Week 3 classroom](https://www.coursera.org/learn/advanced-learning-algorithms/home/week/3)

Start with these selected lectures (95 minutes in total). The official module lists 17 videos, totaling 174 minutes. Access to videos/labs may require enrollment.

| Selected lecture topic | Minutes | Learning objective |
|---|---:|---|
| Choosing the next experiment | 4 | Decide what to investigate rather than tuning blindly. |
| Evaluating a model | 10 | Measure performance with held-out data. |
| Model selection and data splits | 14 | Separate fitting, selection and final testing. |
| Diagnosing bias and variance | 11 | Recognize underfitting and overfitting. |
| Regularization and bias/variance | 10 | Relate regularization to generalization. |
| Establishing a baseline | 9 | Compare performance against a meaningful reference. |
| Learning curves | 12 | Interpret the effect of training-set size. |
| Revisiting next-step decisions | 9 | Use diagnostic evidence to choose an intervention. |
| Iterative ML development | 8 | Form a repeatable experimental workflow. |
| Error analysis | 8 | Identify recurring failure patterns. |

Recommended companion labs (30 minutes each, optional in the original course): model evaluation/selection and bias/variance diagnosis.

## 2. Deeper experimental thinking — Stanford CS229

[Lecture 12 — Debugging ML Models and Error Analysis (Autumn 2018)](https://www.youtube.com/watch?v=ORrStCArmP4) · approximately 79 minutes.

[Official CS229 syllabus](https://cs229.stanford.edu/syllabus-autumn2018.html)

Focus on distinguishing optimization issues from generalization issues, interpreting learning curves, investigating errors, and using controlled ablations to prioritize improvements. This is an advanced extension for L3 students and a useful bridge toward graduate ML work. It does not replace the core course.

## 3. Practical implementation — Inria Scikit-learn MOOC

[Full course contents](https://inria.github.io/scikit-learn-mooc/toc.html) — open course materials with videos, examples and exercises.

| Module | Selected resource | What to practice |
|---|---|---|
| M2 — Selecting the best model | [Validation and learning curves](https://inria.github.io/scikit-learn-mooc/overfit/overfit_validation_learning_curves_index.html) | Compare training and validation errors; vary model complexity and training sample size. |
| M2 | [Module 2 video and exercise index](https://inria.github.io/scikit-learn-mooc/toc.html) | Underfitting, overfitting, bias/variance and Exercise M2.01. |
| M3 — Hyperparameter tuning | [Grid-search example](https://inria.github.io/scikit-learn-mooc/python_scripts/parameter_tuning_grid_search.html) | Search candidate parameters with an appropriate validation strategy. |
| M3 | [Analysis of hyperparameter search results — video](https://inria.github.io/scikit-learn-mooc/tuning/parameter_tuning_parallel_plot_video.html) | Interpret search results rather than reporting only the winning configuration. |

API references for independent rebuilding: [learning_curve](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.learning_curve.html), [validation_curve](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.validation_curve.html), [GridSearchCV](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GridSearchCV.html).

## 4. What students should be able to analyze

| Diagnostic skill | Question | Evidence |
|---|---|---|
| Baseline and metrics | Is the model better than a meaningful reference? | Same validation split and metrics |
| Bias / variance | Does the model underfit or overfit? | Training and validation errors, interpreted together |
| Learning curve | Could more training data help? | Errors versus training-set size |
| Validation / complexity curve | Does changing model complexity improve generalization? | Errors versus one hyperparameter |
| Error analysis | Which cases are predicted poorly? | Validation residuals or misclassified examples, grouped by relevant features |
| Ablation study | Does a feature or preprocessing change help? | Controlled comparison on identical splits |
| Model comparison | Which algorithm offers the best trade-off? | Comparable validation metrics, runtime and limitations |

Use appropriate metrics for the task. Curves are diagnostic evidence, not definitive proofs of bias/variance causes. In time-ordered projects preserve chronology; use a chronological holdout or TimeSeriesSplit as appropriate. Never tune on the final test set.

## 5. Recommended progression and practice

1. **L2 core:** Andrew Ng selected lectures and the existing [Model Diagnosis and Improvement review (R)](../06_Starter_Notebooks/ML_Project_Roadmap/R_Model_Diagnosis_Review_Student.ipynb). Interpret errors and propose a justified next step.
2. **L2 applied:** follow selected M2/M3 MOOC examples, then independently rebuild the relevant diagnostic code using standard APIs.
3. **L3 extension:** Stanford CS229 Lecture 12; apply controlled experiments to an already completed project. Keep the first [Bike Sharing](../06_Starter_Notebooks/ML_Project_Roadmap/01_Bike_Sharing_Regression_Student.ipynb) core exercise unchanged.
4. **Research readiness:** compare model families, study learning and complexity curves, measure training/inference runtime, state hypotheses and limitations, and write an evidence-based report. These skills are relevant to graduate ML preparation (including CS7641), not a claim of equivalence to its full syllabus or assignments.

### Suggested experiment record (reusable)

| Hypothesis | One change | Fixed conditions | Validation metric / plot | Interpretation | Next action |
|---|---|---|---|---|---|
| | | | | | |

**Completion evidence:** a reproducible notebook, a diagnostic plot or comparison table, and a short explanation of what the evidence supports and what it does not. First reproduce the core pipeline, then diagnose; no additional optional experiments are required for the first Bike Sharing pass.

**Status:** resource map, not a new executable lab. Links to the three primary course sources were checked when preparing this guide; actual playback or enrollment access was not tested. The learning objectives and suggested sequence are the club's instructional recommendations.
