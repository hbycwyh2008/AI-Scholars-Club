# ML Project Roadmap — Student Colab Notebooks

Aligned to the 2026-10-27 AI Scholars Club real-data project roadmap (4 core projects, 3 topic labs, 1 RL lab plus R review). Projects 01–02 use standard Scikit-learn APIs for their core workflows; any hand-written mathematical implementations are reserved for separate second-pass concept labs. Later projects progressively introduce additional frameworks. Student notebooks deliberately omit core solutions. Use a personal Colab copy and submit evidence, not merely code. The teacher answers are distributed separately; never publish assessment solutions in this public repository.

**Project 01 Quickstart (integration pilot):** [four-task workflow notebook](01_Bike_Sharing_Regression_Quickstart.ipynb) · [Open in Colab](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/01_Bike_Sharing_Regression_Quickstart.ipynb). A minimal runnable practice and check-in pilot with provided preprocessing and tuning. It does not replace the full 19-task student workbook, required checkpoints, or mastery gate below.

| Unit | Course | Project | Colab |
|---|---|---|---|
| 01 | C1 Week 1–2 | [Bike Sharing Regression / 共享单车租借量预测](01_Bike_Sharing_Regression_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/01_Bike_Sharing_Regression_Student.ipynb) |
| 02 | C1 Week 3 | [Iris Binary Classification / 鸢尾花二分类](02_Iris_Binary_Classification_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/02_Iris_Binary_Classification_Student.ipynb) |
| 03 | C2 Week 1–2 | [Fashion-MNIST / 服装图片多分类](03_Fashion_MNIST_Multiclass_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/03_Fashion_MNIST_Multiclass_Student.ipynb) |
| R | C2 Week 3 (student optional / teacher required) | [Model Diagnosis and Improvement / 模型诊断与改进](R_Model_Diagnosis_Review_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/R_Model_Diagnosis_Review_Student.ipynb) |
| 04 | C2 Week 4 | [Iris Model Comparison / 分类模型比较](04_Iris_Model_Comparison_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/04_Iris_Model_Comparison_Student.ipynb) |
| 05 | C3 Week 1 | [Iris K-means / 花朵自动分组](05_Iris_KMeans_Clustering_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/05_Iris_KMeans_Clustering_Student.ipynb) |
| 06 | C3 Week 1 | [NAB Temperature Anomaly / 工业温度异常检测](06_NAB_Temperature_Anomaly_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/06_NAB_Temperature_Anomaly_Student.ipynb) |
| 07 | C3 Week 2 | [MovieLens Recommendation / 电影推荐](07_MovieLens_Recommendation_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/07_MovieLens_Recommendation_Student.ipynb) |
| 08 | C3 Week 3 (optional extension) | [Lunar Lander / 强化学习实验](08_Lunar_Lander_Reinforcement_Learning_Student.ipynb) | [![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hbycwyh2008/AI-Scholars-Club/blob/main/06_Starter_Notebooks/ML_Project_Roadmap/08_Lunar_Lander_Reinforcement_Learning_Student.ipynb) |

### Course 1 completion and topic audit

**Required topic checkpoints added to Projects 01 and 02:** after each project's 19-task core, complete its labeled C1 API-based mini-labs and conceptual questions. They cover model representation, cost, vectorization, SGD convergence/learning rate, feature engineering, polynomial regression, sigmoid interpretation, logistic loss, decision boundary, overfitting and **linear + logistic L2 regularization**, without handwritten algorithms. These additional labs are scheduled separately from the four 60-minute Bike Sharing core sessions. See [Course 1 Coverage Audit](C1_Week1-3_Coverage_Audit.md) for a lecture-to-task evidence matrix and explicit second-pass exclusions.

### Course 1 weekly focus

- **Week 1 — Introduction to Machine Learning and Univariate Linear Regression:** supervised vs. unsupervised learning, the regression model, Cost Function, Gradient Descent, and basic learning-rate intuition.
- **Week 2 — Regression with Multiple Input Variables:** multiple linear regression, vectorization, Gradient Descent in practice, Feature Scaling, checking convergence and choosing a learning rate, Feature Engineering, and Polynomial Regression.
- **Week 3 — Classification:** Logistic Regression, decision boundary, classification cost function, Gradient Descent, overfitting, and Regularization.

Project 01 is the applied integration project for Weeks 1–2. It focuses on regression and controlled optimization/feature experiments; **regularization is not a Bike Sharing Week 1–2 task**. Project 02 is the Week 3 **LogisticRegression** binary classification project: StandardScaler + Pipeline + DummyClassifier baseline + stratified 60/20/20 split + classification metrics + GridSearchCV over built-in L2 parameter C. Handwritten sigmoid, binary cross-entropy and gradient descent are **not** required; revisit them separately only after the API project is independently reproducible. Manual lab 01G is grouped under Week 3 as a short mathematical bridge to regularization.

R is a review of Projects 01–03 (**student optional; teacher required**). Projects 05–07 are selected extension labs; 08 is optional for the current NOAI/CAICP schedule. Finish 01 and 02 alongside Course 1 before staged mock exams. All external datasets require network access; teachers should pilot the Colab runtime before assignment.

### Per-project Model Diagnosis / 各项目模型诊断（2026-12-13）

**Student policy:** The eight projects 01–08 each have an **Optional — Model Diagnosis** block appended after the original tasks. It is **default-collapsed in Google Colab** through notebook metadata; GitHub-rendered instructions also use a collapsed `<details>` guide. The optional TODO code cell remains separate so students can implement it if they choose. **Not graded / not required for students.** The original required C1 mini-labs, project milestones and checks remain unchanged.

**Teacher policy:** Diagnose **every** project, including the optional RL extension when you undertake it. Each diagnosis must show (1) metric/baseline, (2) an error pattern, (3) a testable hypothesis, (4) one controlled validation experiment, and (5) a conclusion and limitation. Use the [Teacher Required Model Diagnosis Guide](Model_Diagnosis_Teacher_Guide.md); Bike Sharing Teacher includes a filled code example. The separate **R** review is **optional for students and required for the teacher**.

**Evaluation rule:** Train for fitting, validation/development for model diagnosis and changes, final test for one-time reporting; preserve temporal order where relevant. For clustering use silhouette and stability rather than class accuracy; for anomalies use event/timestamp-specific errors; for recommendation use rating error and coverage; for RL compare paired episode return distributions. Descriptive post-test error reporting does not authorize test-driven retuning.

### Model Analysis & Diagnosis — Course 2 Week 3

Use the [selected video and practice map](../../05_Resources/Model_Analysis_and_Diagnosis_Video_Map.md) alongside project R. Andrew Ng provides the core diagnostic concepts; selected Inria MOOC examples provide code practice; Stanford CS229 is an advanced extension. These resources do not add required experiments for students to Project 01; they support the teacher's required diagnosis practice.

### Project 01 — Classroom training schedule

[60-Minute Cumulative Training Plan](../../09_Teacher_Planning/Bike_Sharing_60min_Training_Plan.md): six code batches across two guided lessons, followed by one TODO-only lesson with framework-only practice and one blank-Notebook reconstruction lesson. Four 60-minute lessons (240 minutes); optional experiments remain separate.

### Writing a research report / 撰写实验报告

After completing Bike Sharing, use the [bilingual research report template](../../03_Templates/ML_Research_Report_Template_Bilingual.md) and [writing poster](../../08_Public_Documents/posters/ML_Research_Report_Writing_Guide.png) for a teacher-assigned report. Follow Proposal → Midterm Checkpoint → Final Report; use your own experiment evidence and disclose all AI assistance under the template's AI-use constraints. This is report-writing guidance, not a change to notebook tasks or scheduled mastery gates.
