# AI 子领域补充资源地图（NOAI / IOAI）

> 面向 AI Scholars Club 的 L2–L3 学习与竞赛项目。资源按“先学什么、用什么资源、做出什么证据”整理。此文档是主线课程之后的专题补充，不要求把所有课程完整学完。
>
> **核对日期：2026-12-07。** 赛事范围以 NOAI / IOAI 官方最新大纲、当年赛题和平台说明为准。

## 先看结论：怎么排优先级

| 优先级 | 子领域 | Club 建议 | 学习到什么程度 |
|---|---|---|---|
| **先做** | 计算机视觉：分类与图像分割 | 与现有 CNN、PyTorch 和图像分类项目衔接；重点补分割 | 会读懂图像与 mask，理解像素级分类，能训练/微调一个简单分割模型，按 IoU 或 Dice 做验证并展示错误案例 |
| **先做** | 文本分类 / NLP 基础 | 与文本分类项目衔接 | 建立 TF-IDF 等简单基线；再理解预训练 Transformer 分类；会检查标签、类别不平衡与误分类 |
| **按赛题选做** | 音频分类 / 语音 | 作为一类时序信号专题 | 认识 waveform、采样率、频谱图；能复用预训练模型或训练一个小型音频分类器 |
| **概念了解 + 小实验** | 多模态 / CLIP | 与视觉主线结合，训练对“图文共同表示、零样本分类”的理解 | 能说明 CLIP 如何比较图像和文本表示，并做一个小型图文检索或零样本分类演示 |
| **概念了解** | 生成式 AI：GAN、Diffusion | 了解基本机制和适用任务；不要求从头训练大模型 | 能区分判别式与生成式任务；能解释 GAN 的生成器/判别器、Diffusion 的逐步去噪 |
| **有对应题目再学** | 时间序列 / 时序预测 | 当输入存在时间顺序、需要预测未来时再启用 | 会按时间切分训练/验证，构造滞后特征和基线，避免随机打乱导致的数据泄漏 |
| **作为任务视角** | AI for Science | 用真实题目练“读规则、找数据约束、设计验证” | 能将科学问题转换成预测/分类/优化任务，识别评价指标、数据限制和可行基线 |

### 与 NOAI 赛程的关系

NOAI 2027 官方学术大纲将 A/B 区列为第一轮（省选）内容，C/D 区列为第二轮（中国站）内容。第一轮先保证 Python、算法与查找排序、AI/ML 基础和大纲要求的概念；本页的分割、音频、生成式 AI 等专题，按最新大纲和实际题目选择，不应挤占第一轮基础训练时间。第二轮和 IOAI 方向再逐步扩展 CV、NLP、语音、生成式 AI 等建模实践。

- [NOAI 2027 官方学术大纲及说明](https://ioaic.org.cn/scientificcommittee)
- [IOAI 官方大纲 PDF（2026 年 11 月版）](https://ioai-official.org/wp-content/uploads/2026/11/IOAI_Syllabus.pdf)
- [IOAI Education Hub：官方资源与任务](https://ioai-official.org/resources/)

## 1. 计算机视觉（CV）：分类 → 分割 → 检测

CV 是 Club 的重点拓展板块。建议先把现有图像分类项目做扎实，再集中补图像分割；目标检测可以在课程与时间允许时作为后续专题。

### 学什么

1. **图像分类**：输入整张图，输出一个或多个类别；复习数据划分、增强、CNN、迁移学习与混淆矩阵。
2. **语义分割**：对每个像素预测类别，输出与输入图像对应的 mask。重点理解 image-mask 配对、像素标签、类别不平衡、IoU / Dice。
3. **目标检测（进阶）**：输出目标框和类别；认识单阶段/两阶段思路及 mAP。先会读结果与指标，暂不要求从头实现 YOLO/DETR。
4. **迁移学习**：用预训练 backbone / segmentation model 做微调；记录冻结层、学习率、数据增强等选择。

### 推荐资源与选看范围

- [Hugging Face Community Computer Vision Course](https://huggingface.co/learn/computer-vision-course/en/unit0/welcome/welcome)
  - **Unit 1 — Fundamentals of Computer Vision**：图像表示与视觉基础，建议看。
  - **Unit 2 — Convolutional Neural Networks**：CNN 基础，和 DL 专项衔接，选重点复习。
  - **Unit 6 — Basic CV Tasks**：分类、检测、分割任务概览，建议看。
  - [Image Segmentation](https://huggingface.co/learn/computer-vision-course/en/unit6/basic-cv-tasks/segmentation)：本轮重点。
  - 课程中的 [Transfer Learning for Image Segmentation Notebook](https://github.com/huggingface/computer-vision-course/blob/main/notebooks/Unit%203%20-%20Vision%20Transformers/transfer-learning-segmentation.ipynb)：用于跟做一个迁移学习实验。
  - **Unit 4 — Multimodal Models** 与 **Unit 5 — Generative Models**：分别对应下文 CLIP 和生成式 AI，先看概念章节。
- [Stanford CS231n Lecture 9 — CNN Architectures / Detection / Segmentation](https://www.youtube.com/watch?v=PTypu6GqEd4)：挑目标检测与分割相关部分观看；无需完整修完 CS231n。
- [U-Net 原始论文项目页](https://lmb.informatik.uni-freiburg.de/people/ronneber/u-net/)：理解 U-Net 的编码器—解码器结构和跳跃连接，不要求逐行复现论文。
- [Torchvision 官方模型列表](https://docs.pytorch.org/vision/stable/models.html)：查看可用的分类、检测和分割预训练模型。
- [PyTorch 官方迁移学习教程](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial)：用来复习迁移学习训练流程。
- [Torchvision transforms v2：检测/分割变换示例](https://docs.pytorch.org/vision/stable/auto_examples/transforms/plot_transforms_e2e.html)：核对图像与 mask/框同步变换，避免增强后标签错位。

### Club 实践证据

用一个小型、许可清楚的数据集完成语义分割 Notebook：检查图像与 mask 是否一一对应；显示若干原图、真实 mask 和预测 mask；跑通基线；计算 IoU 或 Dice；挑选失败样例并解释可能原因。**分割评价必须基于像素标签，不能把分类准确率直接当作分割效果。**

## 2. 自然语言处理（NLP）：先分类，再理解 Transformer

### 学什么

- 文本清洗、分词/Tokenization、标签与类别分布。
- TF-IDF + 逻辑回归等可解释基线。
- 预训练 Transformer 的输入、微调、验证与错误分析。
- 了解序列标注、翻译、摘要等任务的输入输出差异；按赛题选学。

### 推荐资源

- [Hugging Face NLP / LLM Course](https://huggingface.co/learn/llm-course/en/chapter1/1)
  - **Chapters 1–3**：Transformer 模型、Pipeline、预训练模型微调；建议主学。
  - **Chapters 5–7**：Datasets、Tokenizers、经典 NLP 任务；按文本分类或序列任务需要选学。
  - **Chapters 10–12**：高阶数据整理、LLM 微调与推理模型；当前竞赛准备不列为必修。
- [Stanford CS224N](https://web.stanford.edu/class/cs224n/)：大学高阶课程。只选词向量、注意力/Transformer、预训练语言模型相关讲座作教师/进阶生补充，不要求学生完整修读。
- [Natural Language Processing with Transformers（O’Reilly）](https://www.oreilly.com/library/view/natural-language-processing/9781098103231/)：作为查阅型教材，配合 Hugging Face 的代码，不要求逐章通读。

### Club 实践证据

做一个文本分类任务：先写 TF-IDF 基线，再微调预训练模型；两者用同一数据划分和指标比较；检查混淆矩阵及代表性误分类；说明计算量、效果和局限。

## 3. 音频与语音：从信号表示到分类

### 学什么

- waveform、采样率、振幅、时长和 spectrogram 的含义。
- 音频分类与自动语音识别（ASR）的区别。
- 训练/验证拆分时避免同一说话人或同一录音来源泄漏到两边。
- 能使用预训练模型完成推理；是否微调取决于数据规模和任务限制。

### 推荐资源

- [Hugging Face Audio Course](https://huggingface.co/learn/audio-course/en/chapter0/introduction)
  - **Unit 1 — Working with audio data**：建议看，理解音频数据与预处理。
  - **Unit 2 — A gentle introduction to audio applications**：建议看，观察分类、语音识别和音频生成任务。
  - **Unit 3 — Transformer architectures for audio**：挑分类/CTC/Seq2Seq 概念，按需选看。
  - **Unit 4 — Build a music genre classifier**：适合作为分类实践；可替换成俱乐部当前赛题数据。
  - **Unit 5 — Automatic Speech Recognition**：只在需要 ASR 时学习。
  - **Unit 6 — From text to speech**：了解生成语音即可，暂不作为核心实作。
- [IOAI 官方大纲](https://ioai-official.org/wp-content/uploads/2026/11/IOAI_Syllabus.pdf)：核对语音相关考查范围与术语。

### Club 实践证据

选择环境声/音乐等音频分类数据；先检查类别、时长和采样率，建立简单基线，再尝试预训练模型；报告类别指标和错误案例，并说明数据来源是否造成泄漏。

## 4. 多模态与 CLIP：图像和文字如何对齐

### 学什么

- 图像编码器与文本编码器分别把输入映射成向量表示。
- CLIP 通过图文配对学习相似度；可以用于图文检索与零样本分类。
- 了解它依赖数据分布与提示词，零样本预测并非“无需验证”。

### 推荐资源

- [Hugging Face CV Course — Unit 4: Multimodal Models](https://huggingface.co/learn/computer-vision-course/en/unit4/multimodal-models/pre-intro)：看多模态任务介绍及 CLIP 相关章节；代码实验选一个即可。
- [Hugging Face CV Course — Multimodal Tasks and Models](https://huggingface.co/learn/computer-vision-course/en/unit4/multimodal-models/tasks-models-part1)：看图文任务、视觉问答、图文生成等任务定义。

### Club 实践证据

选一组图像和候选文本标签，比较 CLIP 的零样本分类与已有图像分类模型；记录提示词、类别、失败样例。不要将 CLIP 等同于图像分割模型；若任务要求像素级输出，应选分割方法。

## 5. 生成式 AI：GAN 与 Diffusion 先理解任务机制

### 学什么

- 判别式模型预测标签/数值；生成式模型学习数据分布并生成样本。
- GAN 的生成器与判别器如何对抗训练。
- Diffusion 如何从噪声逐步去噪；理解训练/推理概念即可。
- 先阅读任务约束、预训练模型许可、算力和评测方式；当前不要求从零训练大型生成模型。

### 推荐资源

- [Hugging Face CV Course — Unit 5: Generative Models](https://huggingface.co/learn/computer-vision-course/en/unit5/generative-models/introduction/introduction)：统一了解生成式视觉模型。
- [Dive into Deep Learning — Generative Adversarial Networks](https://d2l.ai/chapter_generative-adversarial-networks/gan.html)：选读 GAN 的生成器/判别器和训练目标。
- [Hugging Face Diffusion Course](https://huggingface.co/learn/diffusion-course/en/unit0/1)：选导论及基础机制；完整从零训练部分不作为赛前必修。

### Club 实践证据

画出 GAN 或 diffusion 的训练/采样流程；能解释输入、输出、训练目标、评价困难和潜在失败模式。若赛事题目要求生成结果，再按任务补充代码实践。

## 6. 时间序列：只有数据按时间排列时才启用

### 学什么

- 区分一般随机样本与有时间顺序的数据。
- 建立 last-value / moving-average 等朴素基线，再构造滞后特征。
- 用过去预测未来；训练、验证按时间切分，不能随机打乱后再声称预测未来。
- 关注趋势、季节性、残差与预测误差。

### 推荐资源

- [Dive into Deep Learning — Time Series](https://d2l.ai/chapter_time-series/index.html)：按“数据结构、基线预测、预测评估”选读。
- [NOAI / Bohrium Competition Practice Guide](../07_Competition_Projects/NOAI_Bohrium_Practice_Guide.md)：按具体任务决定是否使用时序方法。

### Club 实践证据

对一份真实时间序列比较朴素基线与一种特征/模型改进；展示时间切分方式、预测曲线和误差。若任务不包含时间索引，不要为了“学时序”强行套用。

## 7. AI for Science：练习读懂科学任务，而不只是换模型

### 训练重点

把科学题目转成清楚的机器学习任务：预测对象是什么、可用数据有哪些、标签如何来、评价指标是什么、训练/推理有什么限制、怎样建立诚实基线。背景知识不足时先查定义与变量含义，不凭领域名词猜任务。

### 推荐资源

- [IOAI Education Hub](https://ioai-official.org/resources/)：优先使用官方收录的 NOAI / IOAI 任务与材料。
- [MIT 6.S191 — AI for Science](https://www.youtube.com/watch?v=rZACoZD8AG8)：用于了解 AI 如何和科学数据、模拟或发现任务结合；作为视野材料，不替代实际赛题。
- [NOAI / Bohrium Competition Practice Guide](../07_Competition_Projects/NOAI_Bohrium_Practice_Guide.md)：按任务训练规则审读、数据检查、基线、验证和提交。

## 建议的 club 学习顺序

1. 完成 ML/DL 主线中数据清理、模型评估、CNN/PyTorch 与训练验证流程。
2. 做图像分类复盘，再做一次小规模图像分割；保留数据检查、指标和错误分析证据。
3. 文本分类作为第二个模态迁移任务；先比较简单基线与预训练 Transformer。
4. 音频、CLIP、GAN/Diffusion、时间序列按官方大纲和实际赛题择一或择二补充，不把它们全部设成赛前必修。
5. 每次专题都要求学生说清楚：**任务是什么、数据/标签是什么、基线是什么、为什么选这个方法、怎样验证、失败在哪里**。

## 官方范围与资源说明

课程页、考试大纲和模型文档会更新；赛事年份的正式大纲、题目说明、环境限制和官方通知优先于本资源地图。资源页只是入口，学生不以“看完视频”作为完成标准。完成证据应包含可复现的 Notebook/代码、固定的数据划分、指标、错误案例和有证据的结论。
