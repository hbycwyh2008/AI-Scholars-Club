# AI Scholars Club

AI Scholars Club is a multi-year AI development pathway built around four fixed competency levels:

```text
L1 — Understand & Code
→ L2 — Build
→ L3 — Solve Unseen Problems
→ L4 — Create New Knowledge
```

The club is **output-based, evidence-driven, project-based, and progressively more independent**. External courses are resources inside the pathway; completing a course is never the promotion criterion.

## Canonical Level Framework

| Level | Title | Core Goal | Promotion Evidence |
|---|---|---|---|
| **L1** | AI Literacy & Python Foundations | Understand AI and write basic Python | AI literacy evidence + Python coding task + simple task identification |
| **L2** | Applied Machine Learning | Build complete ML workflows | Reproducible ML project + explanation of model/metric choices |
| **L3** | Advanced AI & Competition | Solve unfamiliar AI/ML problems | Unseen/competition-style challenge + reproducible solution + decision log |
| **L4** | AI Research | Create new knowledge through research | Paper reading + reproduction + modified experiment + research-style report |

See **[AI Scholars Club Course Plan](AI-Scholars-Club_Course-Plan.md)** for the frozen Input → Training → Output → Evidence specification.

## L1 Core Resources

L1 is intentionally low-barrier. Students may enter with **no AI background and no prior Python experience**.

### AI Literacy
- **Elements of AI** — conceptual spine for AI literacy and basic AI problem-solving ideas.
- **Melanie Mitchell, _Artificial Intelligence: A Guide for Thinking Humans_** — selected readings for AI ideas, history, capabilities, limitations, and critical discussion.

### Programming
1. **CodeHS — Introduction to Python Programming**
2. **CodeHS — Advanced Python and AI Programming**

The sequence is **basic Python → advanced Python/AI programming**. CS50P, Web Game Programming Foundations, and Software Design, Development & AI are **not** the L1 programming spine.

## Level Progression

### L1 — AI Literacy & Python Foundations
**Understand & Code**

Students learn AI literacy, basic AI concepts/history, responsible use and limitations, simple task identification, and Python fundamentals.

### L2 — Applied Machine Learning
**Build**

Students learn NumPy/Pandas, EDA, classical ML, validation, metrics, baselines, feature reasoning, error analysis, and reproducible scikit-learn workflows.

### L3 — Advanced AI & Competition
**Solve Unseen Problems**

Students move into deep learning, PyTorch, CV/NLP, model selection, tuning, ensembling, error analysis, and Kaggle/IOAI-style unfamiliar tasks.

### L4 — AI Research
**Create New Knowledge**

Entry is qualification/invitation-based. Students read selected landmark papers, reproduce prior results, formulate a small research question or modification, design experiments, analyse evidence, and produce a research-style report/poster/presentation. L4 does not need to run every year.

## Promotion Rule

```text
Course completion ≠ level completion.
Output + evidence = level completion.
```

A resource stays in the curriculum only if it materially improves the target output of that level.

## Shared Classroom Model

```text
Learn → Practice → Rebuild → Share
```

Typical evidence includes code, notebooks, GitHub history, experiment logs, task-identification records, model comparisons, presentations, and project retrospectives.

## Competition Role

NOAI / IOAI / Kaggle work belongs primarily in **L3** after students can already build and evaluate an ML workflow. Competition resources may appear earlier only as carefully scoped practice; they do not replace the level prerequisites.

See the **[NOAI / Bohrium Competition Practice Guide](07_Competition_Projects/NOAI_Bohrium_Practice_Guide.md)** for selected practice links, recommended timing, and skills to assess.

## Interactive ML & DL Manual Calculation Labs

A supplementary practice resource with 23 experiments: the original 14 (L2: 01–09; L3: 10–14), plus 9 linear regression mini labs (01A–01I). The desktop sidebar and its groups can collapse independently; the mobile selector is grouped. Lab 01 retains the original V8 interactive training and automatic iteration, now with explicit whiteboard-style computation chains and per-edge derivative inputs. Gradient-based mini labs use the same sequence: prediction, error, squared loss, local derivatives, chain products, batch gradient, simultaneous parameter updates.

**Course 1 Week 1:** 01 — univariate linear regression, Cost Function, and Gradient Descent.

**Course 1 Week 2:** 01A (multiple linear regression and vectorization) → 01B (learning-rate selection and convergence) → 01C (scaling formulas) → 01D (scaling and gradient descent) → 01E (feature engineering) → 01F (polynomial regression). The [Bike Sharing project](06_Starter_Notebooks/ML_Project_Roadmap/01_Bike_Sharing_Regression_Student.ipynb) integrates the Week 1–2 methods.

**Course 1 Week 3:** 01G (L2 regularization) supports the Logistic Regression and overfitting unit; the [Iris Binary Classification project](06_Starter_Notebooks/ML_Project_Roadmap/02_Iris_Binary_Classification_Student.ipynb) applies L2 regularization in logistic regression. 01H (cross-validation) and 01I (error analysis) remain optional extensions, not Week 1–2 requirements.

- [Complete 23-lab HTML source](docs/manual-labs/index.html) — download and open in a browser for offline use.
- Online classroom URL after GitHub Pages is enabled: `https://hbycwyh2008.github.io/AI-Scholars-Club/manual-labs/`
- Teacher setup: repository **Settings → Pages → Deploy from a branch → main → /docs → Save**.

Use the labs for conceptual demonstrations first, then independent manual calculation. They supplement, rather than replace, the existing level output and evidence requirements.

## Repository Navigation

- **[Course Plan](AI-Scholars-Club_Course-Plan.md)** — canonical L1–L4 framework
- [Course Overview](00_Course_Overview/README.md)
- [Learning Outcomes](00_Course_Overview/Learning_Outcomes.md)
- [Teacher Start Here](TEACHER_START_HERE.md)
- [Student Start Here](STUDENT_START_HERE.md)
- [Class Missions](02_Class_Missions/README.md)
- [Resources](05_Resources/)
- [Assessment](04_Assessment/)

The superseded grade-based pathway is preserved in the pre-cleanup archive branch. Remaining session-based materials are reusable teaching and compatibility resources only; the **L1–L4 framework is the sole progression model**.


## ML Project Roadmap — Google Colab

[Real-data projects aligned to Andrew Ng Course 1–3](06_Starter_Notebooks/ML_Project_Roadmap/README.md) — student editions with explanations, TODO tasks, experiments and evidence checks. Complete Projects 01–02 during Course 1; review project R and model comparison during Course 2.

## Model Analysis & Diagnosis — L2/L3

[Selected videos and practice map](05_Resources/Model_Analysis_and_Diagnosis_Video_Map.md) — Andrew Ng Course 2 Week 3, Stanford CS229 Lecture 12, and the Inria Scikit-learn MOOC (Modules 2–3). Study model diagnosis after the basic pipeline; use project R for practice and keep advanced experiments separate from the first Bike Sharing pass.
