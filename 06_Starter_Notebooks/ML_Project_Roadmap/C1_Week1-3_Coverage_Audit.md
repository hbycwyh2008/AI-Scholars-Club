# Course 1 Coverage Audit — Projects 01 + 02

> **Scope:** Andrew Ng / DeepLearning.AI / Stanford Online, Machine Learning Specialization **Course 1: Supervised Machine Learning — Regression and Classification** (Weeks 1–3). Official syllabus: https://www.coursera.org/learn/machine-learning . Updated 2026-12-12.
>
> **Teaching decision:** First-pass students **use standard NumPy / Pandas / Scikit-learn APIs** and explain mathematical intuition. No handwritten gradient descent, loss-function training loop, sigmoid function or full regression implementation is required. Those are a **second-pass mathematics track**, not missing API skills.

## What counts as “covered”

- **Practice**: a guided Scikit-learn API task / training experiment with visible output in a student notebook.
- **Concept**: a specific required reflection question or illustration. Students explain mathematical principles without implementing an optimizer.
- **Second pass**: handwritten derivations, explicit gradient calculations, original-course from-scratch programming assignments. Do not claim the two API projects replace these exercises.
- **Completion gate**: Project 01's 19-step core + C1-A/B/C/D; Project 02's 19-step core + C1-E/F/G/H; reproduce the main API pipeline independently. The extra checkpoints run **after** their respective 19-step mainlines and are separately schedulable, not part of the four 60-min Bike Sharing core lessons.

## Week 1 — Introduction to Machine Learning

| Official topic | Evidence in our two projects | Coverage |
|---|---|---|
| Supervised vs unsupervised learning; regression vs classification | Project 01 C1-D Q1, Project 02 C1-H Q1; regress/classification workflows | Concept + practice |
| Univariate linear regression; model representation \(f(x)=wx+b\) | Bike C1-A with one feature, C1-D Q2 | Practice + concept |
| Regression cost function and interpretation | Bike C1-A: Scikit-learn MSE / 2; C1-D Q4 | Practice + concept |
| Gradient descent intuition and parameter updates | Bike C1-B: Scikit-learn `partial_fit` iteration; C1-D Q5 | Practice (optimizer via API) + concept |
| Learning rate intuition | Bike Stage 04 experiment (additional) and required C1-B curves | Practice |

## Week 2 — Multiple Input Variables

| Official topic | Evidence | Coverage |
|---|---|---|
| Multiple linear regression | Bike mainline multi-feature X; C1-A multi-variable `LinearRegression` | Practice |
| NumPy vectorization | Bike C1-A model-prediction reconstruction using matrix multiplication, assertion against API `predict` | Practice (prediction only) |
| Gradient descent with multiple features | Bike multi-feature `SGDRegressor`, C1-B training convergence | Practice (library optimizer) + concept |
| Feature scaling | Bike Stage 03 C `ColumnTransformer/StandardScaler`, C1-B X and y scaling | Practice |
| Check gradient descent convergence | Bike C1-B epoch loss curve, C1-D Q5 | Practice + concept |
| Choosing learning rate | Bike C1-B; mainline GridSearchCV `eta0` search | Practice |
| Feature engineering | Bike Stage 04 optional; required C1-C interaction/polynomial features | Practice |
| Polynomial regression | Bike C1-C `PolynomialFeatures` + `LinearRegression` | Practice |
| Scikit-learn linear regression | Bike C1-A standard API | Practice |

## Week 3 — Classification & Regularization

| Official topic | Evidence | Coverage |
|---|---|---|
| Logistic Regression | Iris Stage 03 D1/D2/E1/E2 | Practice |
| Classification probability and sigmoid interpretation | Iris C1-E `decision_function`, `predict_proba`, threshold | Practice (API) + concept |
| Decision boundary | Iris C1-F `DecisionBoundaryDisplay.from_estimator` | Practice |
| Logistic loss / cross-entropy | Iris C1-E `log_loss`; C1-H Q3 | Practice + concept |
| Cost minimization / gradient-based optimization | Bike C1-B SGD API, Iris C1-H Q4 about solver. Note logistic `lbfgs` != hand-written SGD. | Concept + practical API |
| Overfitting / underfitting and generalization | Bike C1-C train/val RMSE; Iris C1-G train/val F1 and log loss | Practice + concept |
| Addressing overfitting with regularization | Bike C1-C Ridge, Iris C1-G C sweep; reflections | Practice |
| Regularized linear regression | Bike C1-C `Ridge(alpha=10)` as Week 3 bridge | Practice |
| Regularized logistic regression | Iris Stage 05 `GridSearchCV(model__C)`, C1-G train/val/weight norm | Practice |

## API and conceptual boundaries

1. **Vectorization** does not mean implementing an optimizer. Students demonstrate `X @ w + b` for inference and use efficient Scikit-learn operations for fitting.
2. **Logistic `log_loss`** is the *unregularized* data-fit cost metric; Scikit-learn's regularized training objective includes a penalty, so `log_loss` need not match the optimized objective exactly.
3. **Linear regularization** belongs to Week 3. Project 01's core remains Week 1–2; its C1-C checkpoint explicitly serves as a post-core Week 3 bridge.
4. **Loss curves** from `partial_fit` show training cost, not generalization; the train/val split is retained for selection and final test remains untouched.
5. **Not guaranteed:** This mapping covers all the **major technical lecture topics and tool-oriented practices**, not an exact reproduction of the official weekly programming assignments. Fine-grained derivations, chain rule, closed-form gradients and hand-written code are explicitly deferred to the separate second-pass mathematics track.
6. **Classroom scope:** The two student notebooks supply prompts and API imports, not completed solutions. The Bike Sharing teacher notebook includes matching example code for the C1 checkpoints; the Iris instructor answer key was not generated as part of this change.

## Teacher verification

- [ ] Bike mainline 19 core code tasks run in order after loading the public UCI Bike Sharing `day.csv` dataset.
- [ ] Bike C1-A, B and C show metrics and convergence plots; no test-set use.
- [ ] Iris mainline 19 core tasks run in order using the built-in Iris dataset.
- [ ] Iris C1-E, F and G show classification loss, boundary and regularization comparison without using test data.
- [ ] Every C1-D/H concept response meets the stated criteria.
- [ ] Rebuild both core pipelines without copying the answer code; imports may be looked up.
- [ ] Restart the runtime and run completed cells top to bottom; record package versions and model outputs.
