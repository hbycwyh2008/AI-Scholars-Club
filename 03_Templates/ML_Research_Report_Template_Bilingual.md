# Machine Learning Research Report Template | 机器学习实验报告模板

Use this blank template for your own research project. Replace all prompts and placeholders with your work; keep the evidence and reasoning visible. Start with the Proposal, update the Checkpoint, then write the Final Report and Overview. Do not fill unfinished results with guesses.

请复制本模板到自己的项目仓库，用自己的文字、实际代码与实验结果完成。先写 Proposal，再提交 Checkpoint，最后完成 Final Report 和 Overview。未得到的数据不要编造。本模板适用于回归、分类及其他 ML 项目；不相关的部分注明原因，不强制每个项目同时做监督学习与无监督学习。

- [Bilingual writing poster / 双语写作海报](../08_Public_Documents/posters/ML_Research_Report_Writing_Guide.png)
- [Teacher's structural example / 教师报告结构示例](https://hbycwyh2008.github.io/Bike-Sharing-ML-Research/) — learn the structure, not the answers; do not copy its analysis or scores.
- [Club AI Use Policy / 社团 AI 使用规则](../01_Student_Start/05_AI_Use_Policy.md)

## 00. Overview | 项目概览

Complete the summary after finishing the experiments. / 实验结束后再完成摘要。

- **Project title / 项目名称:** [ ]
- **Student or team ID and individual contribution / 学生或团队编号及个人贡献:** [ ]
- **Research question / 研究问题:** [ ]
- **Dataset and task / 数据集与任务:** [ ]
- **Methods and main finding / 方法与主要发现:** [ ]
- **Notebook and repository links / Notebook 与仓库链接:** [ ]

## 01. Research Proposal | 研究提案

Submit before the experiments; keep your original hypotheses when revising the plan. / 开始实验前提交；修订计划时保留原始假设。

### 1. Introduction & motivation | 引言与研究动机
[What problem matters, to whom, and why? / 为什么研究这个问题？对谁有意义？]

### 2. Problem definition | 问题定义
- **Prediction or analysis unit / 预测或分析单位:** [ ]
- **Input features X / 输入特征:** [ ]
- **Target y or unsupervised goal / 目标变量或无监督目标:** [ ]
- **Task type and success criterion / 任务类型与成功标准:** [ ]

### 3. Research questions & hypotheses | 研究问题与假设

State testable expectations *before* seeing the experimental results. / 在看到实验结果之前提出可检验的预期。

| Hypothesis / 假设 | Expected outcome & reason / 预期结果及理由 | Test & evidence needed / 检验方法与所需证据 |
|---|---|---|
| H1 | [ ] | [ ] |
| H2 (if relevant / 若适用) | [ ] | [ ] |

### 4. Methods & planned experiments | 方法与实验设计
- **Dataset and inspection plan / 数据来源、样本量、数据检查计划:** [ ]
- **Data split and leakage prevention / 数据划分与防止泄漏:** [ ]
- **Preprocessing and features / 预处理与特征:** [ ]
- **Baseline and candidate models / 基线与候选模型:** [ ]
- **Primary evaluation metric, unit, and direction / 主评价指标、单位、越大或越小越好:** [ ]

| Experiment / 实验 | One main change / 主要改变 | What stays fixed / 控制变量 | Evidence to collect / 收集证据 |
|---|---|---|---|
| E1 (baseline / 基线) | [ ] | [ ] | [ ] |
| E2 | [ ] | [ ] | [ ] |
| E3 (optional / 选做) | [ ] | [ ] | [ ] |

### 5. Planned results & discussion | 预期结果与讨论
[What might support or contradict each hypothesis? What will you do if an experiment fails? / 哪些结果可能支持或不支持假设？实验失败后如何调整？]

### 6. Timeline & roles | 时间表与分工

Adapt the milestones to the teacher's schedule. / 根据老师安排调整，不代表额外必修课时。

| Milestone / 阶段 | Deliverable / 交付物 | Due date & owner / 时间与负责人 |
|---|---|---|
| Week 1 | Proposal and data plan / 提案与数据计划 | [ ] |
| Week 2 | Baseline and first experiments / 基线与初步实验 | [ ] |
| Week 3 | Checkpoint and improvements / 中期检查与改进 | [ ] |
| Week 4 | Final report and reproducibility / 最终报告与复现 | [ ] |

## 02. Midterm Checkpoint | 中期检查

- **Completed tasks and evidence links / 已完成任务及证据链接:** [ ]
- **Data inspection findings and changes / 数据检查发现及调整:** [ ]
- **Initial validation results / 初步验证结果:** [ ]
- **Unexpected outcomes, errors, and next steps / 意外结果、错误与下一步:** [ ]
- **Revised plan and reasons / 修订的计划及原因:** [ ]

| Model or experiment / 模型或实验 | Train metric / 训练指标 | Validation metric / 验证指标 | Observation / 观察 |
|---|---:|---:|---|
| Baseline / 基线 | [ ] | [ ] | [ ] |
| Candidate / 候选模型 | [ ] | [ ] | [ ] |

Keep the final test set untouched during model selection and tuning. / 模型选择和调参阶段不得使用最终测试集。

## 03. Final Report | 最终报告

### 1. Introduction & research question | 引言与研究问题
[Restate the question, motivation and original hypotheses. / 重述问题、动机及原始假设。]

### 2. Data & preprocessing | 数据与预处理
[Source, sample count, features, target, missing values, excluded features, split rationale, transformations and fit scope. / 说明来源、样本量、特征、目标、缺失值、排除的特征、划分依据、预处理操作及拟合范围。]

For forecasting, preserve temporal order; exclude features unavailable when making the prediction. / 时间预测按时间顺序划分，排除预测时无法获得的特征。

| Split / 划分 | Number of samples / 样本数 | Purpose / 用途 |
|---|---:|---|
| Training / 训练 | [ ] | Fit models and preprocessing / 拟合模型及预处理 |
| Validation / 验证 | [ ] | Compare and select settings / 比较模型与选择参数 |
| Test / 测试 | [ ] | Final held-out evaluation / 最终独立评估 |

For unsupervised projects, explain an appropriate evaluation design rather than inventing targets or splits. / 无监督项目需说明适用的评价设计，不要虚构标签或划分。

### 3. Methods & model selection | 方法与模型选择
[Explain the simple baseline, models, hyperparameters, controlled changes, and why the selected model was chosen from validation results. / 说明简单基线、模型、超参数、控制变量以及根据验证结果选择模型的理由。]

### 4. Results & evidence | 实验结果与证据

Use your actual outputs. Label metrics, units, and whether higher or lower is better. Include readable figures with captions and interpretation. / 使用实际运行结果，标明指标、单位和优劣方向，加入有标题、图注及解释的图表。

**Development results / 开发阶段结果**

| Model / 模型 | Train / 训练 | Validation / 验证 | Decision & reason / 决策及理由 |
|---|---:|---:|---|
| Baseline / 基线 | [ ] | [ ] | [ ] |
| Candidate 1 / 候选模型 1 | [ ] | [ ] | [ ] |
| Candidate 2 (optional / 选做) | [ ] | [ ] | [ ] |

**Final held-out comparison / 最终独立测试比较**

After freezing the selected configuration, refit both the baseline and selected model on train + validation when appropriate. Evaluate both on the same untouched test set, using the same metric. Do not change the model based on these test results. / 选定配置后，在适用时将基线模型和选定模型都用训练集与验证集合并重训，然后在同一个未使用的测试集上用同一指标比较。不能根据测试结果继续调参。

| Final model / 最终模型 | Test metric / 测试指标 | Interpretation / 解释 |
|---|---:|---|
| Refitted baseline / 重训基线 | [ ] | [ ] |
| Refitted selected model / 重训选定模型 | [ ] | [ ] |

[Insert figure(s), caption(s), and a short evidence-based interpretation. / 插入图表、图注和基于证据的解释。]

### 5. Hypothesis evaluation | 假设验证

Report unsupported or inconclusive hypotheses honestly. An unsupported hypothesis is a research finding, not a reason to fabricate results. / 诚实报告不支持或证据不足的假设；不支持本身也是研究发现，不能因此编造结果。

| Hypothesis / 假设 | Actual evidence (table or figure) / 实际证据 | Supported, not supported, or inconclusive / 支持、不支持或证据不足 | Explanation / 解释 |
|---|---|---|---|
| H1 | [ ] | [ ] | [ ] |
| H2 (if applicable / 若适用) | [ ] | [ ] | [ ] |

### 6. Error analysis & limitations | 误差分析与局限

[Where does the model fail? Provide an actual error example or error slice. What explanation is plausible, and what is still uncertain? / 模型在哪些情形下表现不好？给出实际误差实例或分组分析。哪些原因有证据、哪些仍是推测？]

### 7. Conclusion & next steps | 结论与后续研究
- **Answer to the research question / 对研究问题的回答:** [ ]
- **Strongest evidence / 最有力的证据:** [ ]
- **Main limitation / 主要局限:** [ ]
- **One next experiment and why / 下一项实验及理由:** [ ]

## 04. References | 参考资料

[Dataset source, documentation, papers or learning resources actually used; list links and access dates. / 列出实际使用的数据集、文档、论文及学习资源、链接和访问日期。]

## 05. Reproduce | 复现实验

- **Dataset source/version and license / 数据集来源、版本与许可:** [ ]
- **Notebook or code path / Notebook 或代码路径:** [ ]
- **Environment, package versions, random seed / 环境、软件版本、随机种子:** [ ]
- **Instructions from a clean runtime / 从干净环境开始的运行步骤:** [ ]
- **Expected outputs / 应能复现的输出:** [ ]

## 06. AI Use & Academic Integrity | AI 使用约束与学术诚信

**You own the scientific decisions and the report. AI may assist learning, but it must not do your research or independent work for you. / 学生对研究决策、代码、报告和证据负责。AI 可以辅助学习，但不能替代学生完成研究与独立任务。**

| Permitted after your own attempt / 先独立尝试后允许 | Prohibited / 禁止 |
|---|---|
| Ask for a concept explanation, a limited hint, or documentation guidance. / 询问概念、有限提示或文档用法。 | Ask AI to interpret the assignment, define the research problem, or formulate the hypotheses on your behalf. / 让 AI 替你理解题目、定义研究问题或提出研究假设。 |
| Show your own code and error, then ask for help locating its cause; verify the fix and explain it yourself. / 先展示自己的代码及报错，再请 AI 帮助定位；自行验证并讲清修改。 | Ask AI to generate complete solutions, notebooks, experimental designs, model choices, or substitute for independent reconstruction. / 让 AI 生成完整答案、Notebook、实验设计或代做模型选择、独立重建。 |
| Ask AI to review code or a draft you already understand, and identify unclear parts without writing the substantive content for you. / 请 AI 审阅自己理解的代码或已写草稿，指出不清楚的地方，不代写实质内容。 | Ask AI to write the proposal, interpret results, evaluate hypotheses, produce the discussion, limitations or conclusion for you. / 让 AI 代写提案、解读结果、验证假设、讨论、局限性或结论。 |
| Use AI for spelling, grammar, formatting, or faithful translation of your own completed writing; check that meaning and evidence stay unchanged. / 对自己完成的文字进行拼写、语法、排版或忠实翻译，并核对意思和证据未变。 | Fabricate datasets, scores, graphs, citations, experiment logs, or use AI-generated claims as experimental evidence. / 编造数据、分数、图表、引用、实验记录，或把 AI 给出的说法当作实验证据。 |

- **Independent work / 独立作业:** AI is not allowed during independent reconstruction, assessment, quizzes, or competitions unless the teacher or official rules expressly allow that use. Follow the stricter applicable rule. / 独立重建、测验、考核及竞赛默认不得使用 AI，除非教师或官方规则明确允许；以更严格的适用规则为准。
- **Verification / 验证:** Run the code yourself, trace what changed, reproduce the evidence, and be prepared to explain every important decision without AI. If you cannot explain or verify an AI suggestion, do not submit it as your own work. / 自己运行代码、追踪修改、复现证据，并能不依赖 AI 解释每项重要决策。无法解释或验证的建议，不得作为自己的成果提交。
- **Privacy & attribution / 隐私与署名:** Never upload private student information, credentials, restricted assessment materials, or confidential data to AI tools. Cite sources actually consulted; AI is not a substitute for a verifiable reference. / 不向 AI 上传学生隐私、账号凭据、受限考核材料或机密数据；引用实际查阅的可核实来源。
- **Transparency / 透明披露:** Record all AI assistance, including language polishing and translation. If none was used, explicitly declare it. Keep supporting prompts and relevant responses for the teacher if requested; do not publish private information. / 记录所有 AI 辅助，包括语言润色和翻译；未使用则明确声明。保留必要提示词与回复供教师核查，不公开隐私信息。
- **When unsure / 不确定时:** Ask the teacher before using AI in a way not covered here. / 超出上述范围时，先向老师确认。

### Mandatory website submission rule | 网站提交强制规则

**NO PASTE — manually type all student work in the website. Pasting into a student answer, notebook code, or research-report field is a violation of this course's academic integrity policy. / 禁止粘贴：网站内的学生答案、Notebook 代码与实验报告必须本人逐字输入。向这些填写区粘贴内容，属于本课程学术诚信违规。**

- Do not paste text or code from AI, websites, classmates, documents, repositories, or external IDEs, including content you previously wrote yourself. / 不得从 AI、网页、同学、文档、仓库或外部 IDE 粘贴文字与代码，即使该内容此前由自己撰写。
- Read the poster, template, documentation and permitted hints as references; enter your own work directly in the website. Do not paste the template or any generated response into answer or report fields. / 海报、模板、文档及允许的提示仅供阅读参考，学生应在网站内直接输入自己的成果，不得将模板或生成内容粘贴到作答区或报告区。
- Do not bypass the rule through automated insertion, scripted input, or manually transcribing another person's or AI-generated solution as your own. / 不得通过自动填入、脚本输入等方式规避规则，也不得将他人或 AI 生成的答案手动照抄为自己的成果。
- Disclosure does not authorize prohibited copying or pasting. / 披露 AI 使用情况不能使被禁止的复制、粘贴行为变得合规。

### AI usage log | AI 使用记录

Complete one row per assisted task; add rows as necessary. / 每项 AI 辅助任务填写一行，可增加行。

| Date & tool / 日期及工具 | My own attempt / 自己先做了什么 | Prompt or purpose / 提示词或用途 | AI suggestion / AI 建议 | What I accepted or rejected & why / 采纳或拒绝及理由 | Verification / 如何验证 |
|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

**Student declaration / 学生声明:** [I wrote the substantive research, ran the experiments, verified the results, and disclosed all AI assistance; or state that no AI was used. / 我的研究实质内容由本人完成，实验由本人运行并验证，已如实披露所有 AI 辅助；若未使用 AI，请注明。]

## Submission checklist & suggested rubric | 提交清单与建议评分标准

- [ ] My question and hypotheses are testable. / 研究问题与假设可检验。
- [ ] I compared against a fair baseline and prevented data leakage. / 与公平的基线比较，防止数据泄漏。
- [ ] Tables and figures come from my own reproducible experiments. / 表格及图形来自我实际运行、可复现的实验。
- [ ] I assessed each hypothesis, explained limitations, and answered the original question. / 逐项验证假设、说明局限并回答原问题。
- [ ] My notebook, references, and AI use disclosure are complete. / Notebook、参考资料及 AI 使用记录齐全。
- [ ] I manually entered my own student work on the website; I did not paste or bypass input rules. / 我在网站内亲自输入自己的成果，未粘贴或规避输入规则。

| Criterion / 评价维度 | Points / 分值 |
|---|---:|
| Research question & hypotheses / 研究问题与假设 | 15 |
| Experimental design & fairness / 实验设计与公平性 | 20 |
| Implementation & reproducibility / 实现与可复现性 | 15 |
| Results & evidence / 结果与证据 | 15 |
| Analysis & hypothesis evaluation / 分析与假设验证 | 25 |
| Conclusion & writing / 结论与表达 | 10 |
| **Total / 总分** | **100** |

This is a suggested club rubric, not an official university grading scheme. AI disclosure and independent explanation are submission requirements. / 此为社团建议评分标准，并非大学官方评分标准。AI 披露与独立解释能力为提交要求。
