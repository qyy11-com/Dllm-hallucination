# 扩散语言模型幻觉论文笔记

最后核对：2026-12-15。由 `data/papers.json` 生成。

以下为基于原始摘要、论文文本或正式出版页面的简短归纳，并非逐篇复现报告。方法限制包括原文范围与编者建议；不将跨设置的指标直接排名。代码链接已追溯到作者资源，未进行实验复现。

## Text-only hallucination detection

<a id="tracedet"></a>

### TraceDet

[TraceDet: Hallucination Detection from the Decoding Trace of Diffusion Large Language Models](https://arxiv.org/abs/2510.01274)

- 作者：Chang, Shenxu; Yu, Junchi; Wang, Weixing; Chen, Yongqiang; Yu, Jialin; Torr, Philip; Gu, Jindong
- 来源日期：2025-09-30；发表状态：[ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/10272bfd0371ef960ec557ed6c866058-Abstract-Conference.html) (published)
- 贡献：把去噪过程视为 action trace，学习选择最有助于识别幻觉的子轨迹。
- 方法：基于跨步骤 token 熵训练子轨迹选择器与预测器。
- 实验依据：Table 1 reports detection AUROC on LLaDA and Dream, including TriviaQA and HotpotQA.
- 阅读边界：需要轨迹访问与检测器训练；检测分数本身不会修复答案。
- 核对来源：[来源 1](https://arxiv.org/abs/2510.01274) · [来源 2](https://github.com/chang-sx/TraceDet) · [来源 3](https://openreview.net/forum?id=4puxTouUSV) · [来源 4](https://arxiv.org/pdf/2510.01274) · [来源 5](https://proceedings.iclr.cc/paper_files/paper/2026/hash/10272bfd0371ef960ec557ed6c866058-Abstract-Conference.html)

<a id="tdgnet"></a>

### TDGNet

[TDGNet: Hallucination Detection in Diffusion Language Models via Temporal Dynamic Graphs](https://arxiv.org/abs/2602.08048)

- 作者：Hemmat, Arshia; Torr, Philip; Chen, Yongqiang; Yu, Junchi
- 来源日期：2026-02-08；发表状态：[EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2479/) (published)
- 贡献：将逐步变化的 token 注意力关系建模为时间动态图，聚合轨迹中的事实性线索。
- 方法：稀疏化注意力图、更新 token 记忆，再用时间注意力汇总；需训练图检测器。
- 实验依据：EMNLP Table 1 compares four QA tasks on LLaDA and Dream. The full paper evaluates four diffusion backbones.
- 阅读边界：初版 arXiv 与正式会议版的实验范围不同；比较结果时应使用同一版本。
- 核对来源：[来源 1](https://arxiv.org/abs/2602.08048) · [来源 2](https://aclanthology.org/2026.emnlp-main.2479/) · [来源 3](https://arxiv.org/pdf/2602.08048) · [来源 4](https://aclanthology.org/2026.emnlp-main.2479.pdf)

<a id="dynhd"></a>

### DynHD

[DynHD: Hallucination Detection for Diffusion Large Language Models via Denoising Dynamics Deviation Learning](https://arxiv.org/abs/2603.16459)

- 作者：Qian, Yanyu; Tan, Yue; Liu, Yixin; Yu, Wang; Pan, Shirui
- 来源日期：2026-03-17；发表状态：[Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.368/) (published)
- 贡献：过滤低信息量 token，学习参考去噪轨迹，用实际不确定性轨迹的偏离检测幻觉。
- 方法：把语义相关证据构建与去噪动态偏差学习结合，覆盖 token 与时间两个维度。
- 实验依据：Table 1 compares detection AUROC on LLaDA and Dream across three QA datasets.
- 阅读边界：需要学习参考证据与检测器；应报告跨数据集迁移和轨迹采集成本。
- 核对来源：[来源 1](https://arxiv.org/abs/2603.16459) · [来源 2](https://aclanthology.org/2026.findings-emnlp.368/) · [来源 3](https://arxiv.org/pdf/2603.16459) · [来源 4](https://aclanthology.org/2026.findings-emnlp.368.pdf) · [来源 5](https://github.com/qyy11-com/DynHD)

<a id="hive"></a>

### HIVE

[HIVE: Hidden-Evidence Verification for Hallucination Detection in Diffusion Large Language Models](https://arxiv.org/abs/2604.26139)

- 作者：Zhao, Guoshenghui; Yu, Tan; Zhao, Weijie
- 来源日期：2026-04-28；发表状态：Preprint
- 贡献：选择去噪步骤与网络层中的隐藏证据，以连续前缀向验证语言模型提供轨迹信息。
- 方法：压缩隐藏状态并学习证据选择；验证器输出幻觉分数及结构化诊断。
- 实验依据：Table 1 reports AUROC and AUPRC on Dream and LLaDA for HotpotQA, NQOpenLike and TriviaQA.
- 阅读边界：需额外验证器及训练；诊断文本不等于外部事实证据，版本间摘要和作者顺序有变化。
- 核对来源：[来源 1](https://arxiv.org/abs/2604.26139) · [来源 2](https://arxiv.org/pdf/2604.26139)

<a id="lldm-uq"></a>

### D-CoCoA

[Uncertainty Quantification for Large Language Diffusion Models](https://arxiv.org/abs/2605.14570)

- 作者：Vazhentsev, Artem; Smirnov, Vladislav; Li, David; Panov, Maxim; Baldwin, Timothy; Shelmanov, Artem
- 来源日期：2026-05-14；发表状态：[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150791) (accepted)
- 贡献：把去噪中间答案的语义变化、重掩码行为和步数作为幻觉风险信号。
- 方法：结合轨迹差异与似然构建 D-CoCoA，并比较单轨迹与重复采样方案。
- 实验依据：Section 4 tests selective generation on LLaDA-1.5, Dream, ReFusion and DiffusionGemma across eight datasets, including TriviaQA and CoQA.
- 阅读边界：任务涵盖问答、摘要和翻译。选择性生成的拒答排序指标不能直接等同于二分类 AUROC。
- 核对来源：[来源 1](https://arxiv.org/abs/2605.14570) · [来源 2](https://neurips.cc/virtual/2026/poster/150791) · [来源 3](https://arxiv.org/pdf/2605.14570) · [来源 4](https://github.com/mbzuai-nlp/uq-for-lldms) · [来源 5](https://mbzuai-nlp.github.io/uq-for-lldms/) · [来源 6](https://neurips.cc/Downloads/2026)

<a id="tre"></a>

### TRE

[TRE: Training-Free Hallucination Detection for Diffusion Language Models](https://arxiv.org/abs/2607.22661)

- 作者：Weng, Pengcheng; Qian, Yanyu; Tan, Yue; Liu, Yixin
- 来源日期：2026-06-29；发表状态：[EACL 2027 (author-reported)](https://yixinliu233.github.io/publications/) (accepted)
- 贡献：仅使用一次生成中正在解除 mask 的 token 熵，以后期权重汇总为幻觉风险。
- 方法：Temporal-weighted Revealing Entropy：无参数、无需检测器训练或重复采样。
- 实验依据：Table 1 evaluates one-run detection on LLaDA and Dream at different denoising budgets.
- 阅读边界：免训练仍需读取逐步分布。权重与评测协议的泛化需要单独检查。会议归属见作者出版列表，待正式会议录复核。
- 核对来源：[来源 1](https://arxiv.org/abs/2607.22661) · [来源 2](https://www.preprints.org/manuscript/202606.2166) · [来源 3](https://yixinliu233.github.io/publications/) · [来源 4](https://arxiv.org/pdf/2607.22661)

<a id="demts"></a>

### DeMTS

[DeMTS: Denoising Trajectories as Multivariate Time Series for Hallucination Detection in Diffusion Language Models](https://arxiv.org/abs/2608.14632)

- 作者：Zhang, Xin; Wang, Yili; Tan, Yue; He, Xin; Qian, Yanyu; Liu, Yixin; Chang, Yi; Pan, Shirui; Wang, Xin
- 来源日期：2026-07-24；发表状态：[AAAI 2027 (author-reported)](https://yixinliu233.github.io/publications/) (accepted)
- 贡献：保留 token × 去噪步骤的二维结构，将轨迹转换为潜变量上的多元时间序列。
- 方法：轨迹保持的 token-to-variable 分配配合动态变量关系与时间编码，训练幻觉预测器。
- 实验依据：Table 1 compares AUROC at 64 and 128 steps on TriviaQA, HotpotQA and CSQA.
- 阅读边界：学习到的变量并非天然固定的语义实体。会议归属见作者出版列表，待正式会议录复核。
- 核对来源：[来源 1](https://arxiv.org/abs/2608.14632) · [来源 2](https://www.preprints.org/manuscript/202608.0350) · [来源 3](https://yixinliu233.github.io/publications/) · [来源 4](https://arxiv.org/pdf/2608.14632)

<a id="sparse-token-informativeness"></a>

### Sparse Token Informativeness

[Hallucination Detection in Diffusion Language Models via Sparse Token Informativeness](https://openreview.net/forum?id=l8dP3SS3RI)

- 作者：Anonymous
- 来源日期：2026-09-17；发表状态：Anonymous submission (archived abstract)
- 贡献：研究事实答案如何在生成结束前通过少量关键 token 的确定过程显现。
- 方法：分别衡量一次提交对已确定上下文与剩余掩码位置带来的不确定性变化。
- 实验依据：The authors describe sparse information-gain signals for early factual commitment. Their abstract does not name the evaluated backbones.
- 阅读边界：作者摘要未列出具体模型和数据集，暂不作性能比较。 依据归档作者摘要，未核到全文或正式录用信息。
- 核对来源：[来源 1](https://openreview.net/forum?id=l8dP3SS3RI) · [来源 2](https://datasets-server.huggingface.co/rows?dataset=nielsr%2Ficlr-2027-reviews&config=submissions&split=train&offset=24054&length=1)

<a id="drifty"></a>

### Drifty

[Heterogeneous Uncertainty Along Denoising Traces Signals Hallucinations in Diffusion Language Models](https://openreview.net/forum?id=wZ8JYpzooO)

- 作者：Anonymous
- 来源日期：2026-09-18；发表状态：Anonymous submission (archived abstract)
- 贡献：研究 token 熵随去噪步骤变化的差异是否比平均熵更能揭示幻觉。
- 方法：从一条确定性生成轨迹提取 37 个特征，用正则化逻辑回归进行分类。
- 实验依据：The abstract reports single-trajectory classification on three diffusion models and three closed-book QA benchmarks.
- 阅读边界：特征为解析计算，分类器仍需要监督训练。 依据归档作者摘要，未核到全文或正式录用信息。
- 核对来源：[来源 1](https://openreview.net/forum?id=wZ8JYpzooO) · [来源 2](https://datasets-server.huggingface.co/rows?dataset=nielsr%2Ficlr-2027-reviews&config=submissions&split=train&offset=30813&length=1)

## Diffusion language models as text verifiers

<a id="diffscore"></a>

### DiffScore

[DiffScore: Text Evaluation Beyond Autoregressive Likelihood](https://arxiv.org/abs/2605.11601)

- 作者：Lai, Wen; Shen, Yingli; Jin, Dingnan; Cui, Qing; Zhou, Jun; Sun, Maosong; Fraser, Alexander
- 来源日期：2026-05-12；发表状态：[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149202) (accepted)
- 贡献：让扩散模型根据来源文档重构摘要，以检查内容是否有来源支持。
- 方法：区分由原文重构摘要所测的事实一致性，与反向重构所测的内容覆盖度。
- 实验依据：The LLaDA-8B study evaluates summary consistency on SummEval and QAGS. The appendix explains the hallucination probe on page 16.
- 阅读边界：这是扩散模型作为外部评分器的研究。收录依据仅为摘要事实一致性实验。
- 核对来源：[来源 1](https://arxiv.org/abs/2605.11601) · [来源 2](https://neurips.cc/virtual/2026/poster/149202) · [来源 3](https://arxiv.org/pdf/2605.11601) · [来源 4](https://github.com/wenlai-lavine/DiffScore) · [来源 5](https://neurips.cc/Downloads/2026)

<a id="palimpsest"></a>

### Palimpsest

[Palimpsest: Bidirectional Scoring for Span-Level Hallucination Detection](https://openreview.net/forum?id=fPksGO5qgo)

- 作者：Anonymous
- 来源日期：2026-09-17；发表状态：Anonymous submission (archived abstract)
- 贡献：以双侧上下文核验候选文本片段的事实性。
- 方法：使用掩码扩散语言模型打分，考察后文能否为当前片段提供支持。
- 实验依据：The abstract reports LLaDA-8B-Base scoring on HalluEntity and span evaluation on BUMP and LLM-AggreFact.
- 阅读边界：扩散模型充当评分器，待核验文本无需由扩散模型生成。 依据归档作者摘要，未核到全文或正式录用信息。
- 核对来源：[来源 1](https://openreview.net/forum?id=fPksGO5qgo) · [来源 2](https://datasets-server.huggingface.co/rows?dataset=nielsr%2Ficlr-2027-reviews&config=submissions&split=train&offset=19751&length=1)

## Text-only hallucination mitigation

<a id="oscar"></a>

### OSCAR

[OSCAR: Orchestrated Self-verification and Cross-path Refinement](https://arxiv.org/abs/2604.01624)

- 作者：Shah, Yash; Chakraborty, Abhijit; Devulapally, Naresh Kumar; Lokhande, Vishnu; Gupta, Vivek
- 来源日期：2026-04-02；发表状态：Preprint
- 贡献：利用不同揭示顺序的多条去噪链定位不可靠位置，再结合检索证据进行定向重掩码。
- 方法：跨链 Shannon 熵与 commitment uncertainty localization；推理时自验证和跨路径修正。
- 实验依据：Section 5.1 and Table 1 evaluate detection AUROC on LLaDA and Dream before correction.
- 阅读边界：免训练不代表单次生成或无需外部知识；成本包含多链采样与检索。
- 核对来源：[来源 1](https://arxiv.org/abs/2604.01624) · [来源 2](https://github.com/coral-lab-asu/Oscar-DLLM-Hallucination-Reduction) · [来源 3](https://arxiv.org/pdf/2604.01624)

<a id="wiener-filtering"></a>

### Wiener Representation Filtering

[Wiener Representation Filtering for VLM Hallucination Suppression](https://arxiv.org/abs/2608.08167)

- 作者：Ali, Ameen; Zoabi, Tamim; Brami, Lidor; Wolf, Lior
- 来源日期：2026-08-08；发表状态：[COLM 2026](https://arxiv.org/pdf/2608.08167) (published)
- 贡献：利用正确与幻觉表征的协方差构造 Wiener 滤波，在 Dream 的知识支撑对话中评估幻觉抑制。
- 方法：通过离线校准把修正吸收进选定层的权重，在 FaithDial 上用 FaithCritic 等指标检验效果。
- 实验依据：Table 3 tests Dream-v0-Instruct-7B on FaithDial with FaithCritic and Q². The diffusion experiment is text-only.
- 阅读边界：主标题讨论 VLM，但表 3 的扩散实验是纯文本 Dream。视觉实验不能直接当成扩散视觉模型证据。方法需要配对校准数据。
- 核对来源：[来源 1](https://arxiv.org/abs/2608.08167) · [来源 2](https://arxiv.org/pdf/2608.08167)

<a id="ticd"></a>

### TICD

[TICD: Time-Aware Internal Contrastive Decoding for Enhancing Factuality in Diffusion Language Models](https://aclanthology.org/2026.findings-emnlp.1303/)

- 作者：Chen, Zike; Dou, Hongkun; You, Mukang; Deng, Yue; Li, Jiajun
- 来源日期：2026-10；发表状态：[Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1303/) (published)
- 贡献：通过探测不同时间和层的事实 token 预测，选择适合进行层间对比的去噪阶段。
- 方法：用熵门控选择中间层参照分布，校正最终层的预测。
- 实验依据：LLaDA-8B and Dream-7B on TruthfulQA, with token-level analysis across layers and timesteps.
- 阅读边界：收录依据是 TruthfulQA 的事实性实验，其他数学推理结果不作为幻觉证据。
- 核对来源：[来源 1](https://aclanthology.org/2026.findings-emnlp.1303/) · [来源 2](https://aclanthology.org/2026.findings-emnlp.1303.pdf)

<a id="tracesteer"></a>

### TRACESTEER

[TRACESTEER: Trace Driven Activation Steering for Hallucination Mitigation in Diffusion Language Models](https://arxiv.org/abs/2610.18173)

- 作者：Zhang, Xin; Wang, Yili; Tan, Yue; He, Xin; Miao, Rui; Liu, Yixin; Chang, Yi; Wang, Xin
- 来源日期：2026-10-13；发表状态：Preprint
- 贡献：把此前去噪预测作为反馈，同时调整激活引导方向与强度，以改善事实可靠性。
- 方法：DF-Steering 构造随步骤变化的向量，TS-Gate 用不确定性和时间控制干预幅度。
- 实验依据：Table 1 measures truthfulness on TruthfulQA with LLaDA and Dream.
- 阅读边界：冻结主干但需要事实监督学习引导模块，不能标为完全免训练。
- 核对来源：[来源 1](https://arxiv.org/abs/2610.18173) · [来源 2](https://arxiv.org/pdf/2610.18173) · [来源 3](https://github.com/zhangxincode/TRACESTEER)

<a id="retrace"></a>

### ReTrace

[Not All Errors Are Final: Hallucination Mitigation as Trajectory Search in Diffusion Language Models](https://arxiv.org/abs/2612.13589)

- 作者：Xiang, Sike; Zhu, Yuqicheng; Sun, Bohang; Atapour-Abarghouei, Amir; Yu, Jialin
- 来源日期：2026-12-08；发表状态：[AAAI 2027 (author-reported)](https://arxiv.org/pdf/2612.13589) (accepted)
- 贡献：使用上一条轨迹的后期风险证据，在后续生成的早期进行选择性轨迹搜索与修复。
- 方法：不更新主干、不在推理时使用金答案或外部知识；使用 Learn Then Test 校准搜索策略。
- 实验依据：Table 1 evaluates error detection on Dream and SimpleQA. The repair experiments track both corrections and damage to correct answers.
- 阅读边界：不访问外部知识不等于不需要校准数据；还需报告错误修复、正确答案损伤与额外采样成本。 作者在 PDF 首页注明 AAAI 2027 录用，尚未以正式会议录核对。
- 核对来源：[来源 1](https://arxiv.org/abs/2612.13589) · [来源 2](https://arxiv.org/html/2612.13589v1) · [来源 3](https://arxiv.org/pdf/2612.13589)

## Text hallucination mechanisms and evaluation

<a id="reasoning-rationalization"></a>

### Reasoning or Rationalization?

[Reasoning or Rationalization? The Role of Justifications in Masked Diffusion Models for Fact Verification](https://arxiv.org/abs/2603.01190)

- 作者：Devasier, Jacob
- 来源日期：2026-03-01；发表状态：Preprint
- 贡献：研究扩散事实核验中的提前判定、细化漂移，以及为错误结论编造理由的现象。
- 方法：在 LLaDA 和 AVeriTeC 上改变判定揭示时机，并用干预检查解释与事实的一致性。
- 实验依据：The LLaDA-8B intervention on AVeriTeC distinguishes fabricated evidence from logical mistakes when a wrong verdict is imposed.
- 阅读边界：强制错误判定实验区分事实幻觉和逻辑错误。不能把所有事后合理化都当成事实幻觉。
- 核对来源：[来源 1](https://arxiv.org/abs/2603.01190) · [来源 2](https://arxiv.org/pdf/2603.01190)

<a id="lost-in-diffusion"></a>

### Lost in Diffusion

[Lost in Diffusion: Uncovering Hallucination Patterns and Failure Modes in Diffusion Large Language Models](https://arxiv.org/abs/2604.10556)

- 作者：Guo, Zhengnan; Tan, Fei
- 来源日期：2026-04-12；发表状态：[Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.882/) (published)
- 贡献：受控比较扩散与自回归模型的幻觉，分析推理计算量及扩散特有失效模式。
- 方法：关注提前终止、去噪不完整与上下文侵入，并比较不同解码顺序的计算扩展行为。
- 实验依据：Section 3 pairs LLaDA and Dream with autoregressive controls on HalluLens, including responses to nonexistent references.
- 阅读边界：结论对应论文中的模型、匹配方式与任务，不能外推为所有扩散模型都更易幻觉。
- 核对来源：[来源 1](https://arxiv.org/abs/2604.10556) · [来源 2](https://aclanthology.org/2026.findings-acl.882/) · [来源 3](https://arxiv.org/pdf/2604.10556) · [来源 4](https://aclanthology.org/2026.findings-acl.882.pdf) · [来源 5](https://github.com/ZeroLoss-Lab/Lost-in-Diffusion)

<a id="detectability-gap"></a>

### The Detectability Gap

[The Detectability Gap: Hidden Heterogeneity in Hallucination Detection Across Language Models](https://arxiv.org/abs/2609.35860)

- 作者：Darshan, Pranav; A, Pranav; T, Sravan Karthick; Moharir, Minal; Yamshchikov, Ivan P.
- 来源日期：2026-09-25；发表状态：[GlobalSouthAI @ NeurIPS 2026 (workshop)](https://arxiv.org/abs/2609.35860) (accepted)
- 贡献：区分高一致但错误与低一致错误，揭示总体检测指标掩盖的可检测性差异。
- 方法：同时研究 AR 与扩散模型，使用冻结分组和单轨迹检验分析一致性信号的边界。
- 实验依据：LLaDA and Dream on TriviaQA, HotpotQA and PopQA, including a single-trajectory test.
- 阅读边界：分组与检测统计量可能耦合；摘要明确区分原始观察与更严格检验。Workshop 接收不等于主会接收。
- 核对来源：[来源 1](https://arxiv.org/abs/2609.35860) · [来源 2](https://arxiv.org/pdf/2609.35860)

## Source-grounded text generation and repair

<a id="arg-llada"></a>

### Arg-LLaDA

[Arg-LLaDA: Argument Summarization via Large Language Diffusion Models and Sufficiency-Aware Refinement](https://arxiv.org/abs/2507.19081)

- 作者：Li, Hao; Sun, Yizheng; Schlegel, Viktor; Yang, Kailai; Batista-Navarro, Riza; Nenadic, Goran
- 来源日期：2025-07-25；发表状态：[ACL 2026](https://aclanthology.org/2026.acl-long.336/) (published)
- 贡献：定位论证摘要中的无依据内容并选择性重写。
- 方法：以充分性检查器识别需要修改的片段，通过 LLaDA 重掩码和生成进行修订。
- 实验依据：Human evaluation checks summaries against claims and evidence for hallucinations and contradictions on argument summarization tasks.
- 阅读边界：人工评价同时涵盖忠实性、覆盖度与简洁性，三者应分开看。
- 核对来源：[来源 1](https://arxiv.org/abs/2507.19081) · [来源 2](https://aclanthology.org/2026.acl-long.336/) · [来源 3](https://aclanthology.org/2026.acl-long.336.pdf) · [来源 4](https://arxiv.org/pdf/2507.19081)

<a id="dsp-ucb"></a>

### DSP / UCB

[Principled Self-Correction in Discrete Diffusion: A UCB-Guided Framework for Text Generation](https://aclanthology.org/2026.eacl-long.314/)

- 作者：Asada, Masaki; Miwa, Makoto
- 来源日期：2026-03；发表状态：[EACL 2026](https://aclanthology.org/2026.eacl-long.314/) (published)
- 贡献：研究扩散文本模型如何修正先前预测中不受原文支持的内容。
- 方法：以多步自预测训练模型，再通过置信上界决定重新掩码的位置。
- 实验依据：Section 4 and the evaluation rubrics score XSum summaries for fabricated facts and generated questions for contradictions with the passage.
- 阅读边界：事实忠实性由评审模型按照量表评估，不能把所有质量提升解读成幻觉减少。
- 核对来源：[来源 1](https://aclanthology.org/2026.eacl-long.314/) · [来源 2](https://aclanthology.org/2026.eacl-long.314.pdf)

<a id="graph-llada"></a>

### Graph-LLaDA

[What Gets Unmasked First? Trajectory Analysis of Diffusion Models for Graph-to-Text Generation](https://arxiv.org/abs/2605.31564)

- 作者：Wang, Qing; Devasier, Jacob; Li, Chengkai
- 来源日期：2026-05-29；发表状态：[Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1456/) (published)
- 贡献：分析图到文本生成中，句尾结构过早确定导致的遗漏与虚构。
- 方法：在 LLaDA 和 Dream 上分析解掩码顺序，调整结构 token 的选择，并将图编码器接入 LLaDA。
- 实验依据：The Findings paper reports human ratings of hallucinations and omissions for 50 WebNLG outputs and compares LLaDA and Dream trajectories.
- 阅读边界：只看 BLEU 难以发现虚构实体，需要结合人工与偏好评测。
- 核对来源：[来源 1](https://arxiv.org/abs/2605.31564) · [来源 2](https://aclanthology.org/2026.findings-emnlp.1456/) · [来源 3](https://aclanthology.org/2026.findings-emnlp.1456.pdf) · [来源 4](https://arxiv.org/pdf/2605.31564) · [来源 5](https://github.com/idirlab/Graph_LLaDA)

<a id="detect-remask-repair"></a>

### DRR

[Detect, Remask, Repair: Diffusion Editing for Faithful Summarization of Evolving Contexts](https://arxiv.org/abs/2606.12807)

- 作者：Zou, Hao; Horvitz, Zachary; Karthick, Chandhru; Yu, Zhou; McKeown, Kathleen
- 来源日期：2026-06-11；发表状态：[EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1876/) (published)
- 贡献：当上下文变化时，定位摘要中失去依据的片段并用扩散模型修复。
- 方法：用合成错误训练修订优先级预测器，选择需要重新掩码的位置，再使用 LLaDA 填补。
- 实验依据：DialogSum and StreamSum experiments measure factual support and preservation of unchanged claims after repair.
- 阅读边界：初稿可能来自自回归模型。扩散模型参与修复，错误既包括过时信息，也包括原本就缺乏依据的内容。
- 核对来源：[来源 1](https://arxiv.org/abs/2606.12807) · [来源 2](https://aclanthology.org/2026.emnlp-main.1876/) · [来源 3](https://aclanthology.org/2026.emnlp-main.1876.pdf) · [来源 4](https://arxiv.org/pdf/2606.12807)

<a id="table-faithfulness"></a>

### Table-to-Text Faithfulness

[A Diagnostic Study of Faithfulness in Diffusion Language Models for Table-to-Text Generation](https://arxiv.org/abs/2610.29602)

- 作者：Merimi, Zaynab; El Marrakchi, Noussayba; Satouf, Arthur
- 来源日期：2026-10-21；发表状态：Preprint
- 贡献：在 ToTTo 表格到文本任务中区分参考答案相似度与对输入表格的事实忠实性。
- 方法：比较 MDLM、LLaDA、AR 基线及适配模型，分析局部实体替换等错误。
- 实验依据：ToTTo outputs from MDLM and LLaDA are checked for entities unsupported by source tables.
- 阅读边界：BLEU 或语义相似度提高不保证源表格忠实性提高；属于特定任务的诊断研究。
- 核对来源：[来源 1](https://arxiv.org/abs/2610.29602) · [来源 2](https://arxiv.org/pdf/2610.29602)

## Visual hallucination detection and evaluation

<a id="vgr"></a>

### VGR

[When Diffusion Language Models Hesitate: Detecting and Correcting Visual Hallucinations via Confidence Fluctuation](https://proceedings.mlr.press/v306/song26d.html)

- 作者：Song, Wenzheng; Chen, Pei; Tan, Yichen; Li, Zejian; Sun, Lingyun
- 来源日期：2026-07；发表状态：[ICML 2026](https://proceedings.mlr.press/v306/song26d.html) (published)
- 贡献：从去噪时置信度波动定位不确定文本跨度，再重新提取视觉证据并原位重掩码。
- 方法：Visual-Guided Refinement 将轨迹检测与视觉细节重访相结合，面向图像描述和视觉幻觉。
- 实验依据：The ICML study tests LLaDA-V-based caption refinement, including object hallucination and coverage on AMBER.
- 阅读边界：置信度波动是相关信号；修复还依赖视觉证据提取，需计入完整推理成本。
- 核对来源：[来源 1](https://proceedings.mlr.press/v306/song26d.html) · [来源 2](https://raw.githubusercontent.com/mlresearch/v306/main/assets/song26d/song26d.pdf) · [来源 3](https://github.com/SongWZ3214/VGR)

<a id="reliability-dvlm"></a>

### Reliability Challenges

[Reliability Challenges in Diffusion Vision-Language Models](https://arxiv.org/abs/2609.01318)

- 作者：Atabuzzaman, Md.; Thomas, Chris
- 来源日期：2026-09-01；发表状态：[EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2561/) (published)
- 贡献：系统比较扩散 VLM 的视觉幻觉、语言质量与偏差，分析解码步骤相关的可靠性信号。
- 方法：覆盖六个扩散模型与 AR 基线；讨论二元回答倾向、选择题长度偏好及晚提交低置信 token。
- 实验依据：Six diffusion VLMs on POPE and CHAIR, with commit-step and confidence signals tested on hallucinated object tokens.
- 阅读边界：偏差、流畅性与幻觉应分别报告；不同模型家族不应被合并成单一因果结论。
- 核对来源：[来源 1](https://arxiv.org/abs/2609.01318) · [来源 2](https://aclanthology.org/2026.emnlp-main.2561/) · [来源 3](https://arxiv.org/pdf/2609.01318) · [来源 4](https://aclanthology.org/2026.emnlp-main.2561.pdf) · [来源 5](https://github.com/Atabuzzaman/Reliability_dLVLM)

<a id="seismo"></a>

### SEISMO

[The Doubt Is Not Gone, Only Moved: Anti-Calibrated Confidence and a Free Denoising-Trajectory Hallucination Detector for Diffusion VLMs (SEISMO)](https://openreview.net/forum?id=vu0ApHXTM6)

- 作者：Anonymous
- 来源日期：2026-09-17；发表状态：Anonymous submission (archived abstract)
- 贡献：从生成过程中汇总置信度信号，识别错误但最终高置信的视觉回答。
- 方法：比较提交时、提交后与去噪全程的答案不确定性，并用于选择性回答。
- 实验依据：The abstract reports LLaDA-V detection on POPE and GQA, comparing trajectory scores with confidence at and after token commitment.
- 阅读边界：需要区分检测排序、概率校准和拒答覆盖率。 依据归档作者摘要，未核到全文或正式录用信息。
- 核对来源：[来源 1](https://openreview.net/forum?id=vu0ApHXTM6) · [来源 2](https://datasets-server.huggingface.co/rows?dataset=nielsr%2Ficlr-2027-reviews&config=submissions&split=train&offset=19535&length=1)

<a id="dynahall"></a>

### DynaHall / PGS

[Before the Token Commits: Trajectory-Level Benchmarking of Visual Hallucinations in Diffusion VLMs](https://arxiv.org/abs/2609.34772)

- 作者：Wang, Yadong; Yue, Siping; Tian, Yu; Geng, Chuanxing; Chen, Xiang
- 来源日期：2026-09-28；发表状态：Preprint
- 贡献：以轨迹级协议评估对象、数量、属性和关系幻觉，区分尚未提交的答案倾向与最终输出。
- 方法：提出 DynaHall 及 Pre-commitment Gradient Steering，在答案仍被 mask 的阶段干预。
- 实验依据：Tests object, count, attribute and relation errors across diffusion VLMs including LLaDA-V and MMaDA.
- 阅读边界：中间状态测量需要白盒 logits；二元命题结果不能直接替代开放式描述评测。
- 核对来源：[来源 1](https://arxiv.org/abs/2609.34772) · [来源 2](https://arxiv.org/html/2609.34772v1) · [来源 3](https://arxiv.org/pdf/2609.34772)

## Visual mitigation through token selection and ordering

<a id="visage"></a>

### VISAGE

[Seeing to Ground: Visual Attention for Hallucination-Resilient MDLLMs](https://arxiv.org/abs/2603.25711)

- 作者：Narnaware, Vishal; Gupta, Animesh; Zhai, Kevin; Wang, Zhenyi; Shah, Mubarak
- 来源日期：2026-03-26；发表状态：[ECCV 2026](https://animesh-007.github.io/VISAGE-ECCV26/) (published)
- 贡献：以视觉注意力的空间集中程度校准 token 排序，使提交决策更依赖局部图像证据。
- 方法：使用跨注意力空间熵与注意力头定位共识进行免训练重排序。
- 实验依据：The experiments use POPE for object existence and HallusionBench for image-conditioned errors.
- 阅读边界：需要读取注意力；注意力集中仅为 grounding 代理，不能视为事实真值。
- 核对来源：[来源 1](https://arxiv.org/abs/2603.25711) · [来源 2](https://animesh-007.github.io/VISAGE-ECCV26/) · [来源 3](https://arxiv.org/pdf/2603.25711)

<a id="cacd"></a>

### CACD

[Context-Aware Cluster Decoding: Semantic Anchor-Driven Coherence in dMLLMs](https://arxiv.org/abs/2608.22367)

- 作者：Zhao, Yikai; Zhao, Qiyan; Zhang, Jiaquan; Zhang, Xiaofeng; Yuan, Xiaosong; Cheng, Pengzhou
- 来源日期：2026-08-23；发表状态：[EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2072/) (published)
- 贡献：研究长描述中局部语境不足的 token 过早确定引发的幻觉。
- 方法：结合置信度、邻域支持和架构校准，按语义锚点附近的可用信息安排提交。
- 实验依据：The EMNLP comparison reports CHAIR sentence and instance errors and object recall across three diffusion VLMs.
- 阅读边界：论文还研究重复和长文本质量，相关性依据是单列的 CHAIR 对照与召回率。
- 核对来源：[来源 1](https://arxiv.org/abs/2608.22367) · [来源 2](https://aclanthology.org/2026.emnlp-main.2072/) · [来源 3](https://aclanthology.org/2026.emnlp-main.2072.pdf) · [来源 4](https://arxiv.org/pdf/2608.22367) · [来源 5](https://github.com/zhaoyk-sysu/CACD-dMLLM)

<a id="igfd"></a>

### IGFD

[Information-Guided Frontier Decoding: Contextual Utility-Driven Commitment in dMLLMs](https://arxiv.org/abs/2608.26641)

- 作者：Fang, Xingyou; Zhong, Jingxing; Yuan, Xiaosong; Zhang, Xiaofeng
- 来源日期：2026-08-27；发表状态：[Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.589/) (published)
- 贡献：利用语义锚点控制多模态去噪顺序，减少无依据对象。
- 方法：用局部不确定性、置信度和结构风险共同选择当前可确定的位置。
- 实验依据：Table 1 evaluates CHAIR and recall on LLaDA-V, MMaDA and LaViDa. Ablations test the effect of neighborhood uncertainty.
- 阅读边界：应同时读对象召回率和 CHAIR，避免将内容变少解读为事实性变强。
- 核对来源：[来源 1](https://arxiv.org/abs/2608.26641) · [来源 2](https://aclanthology.org/2026.findings-emnlp.589/) · [来源 3](https://aclanthology.org/2026.findings-emnlp.589.pdf) · [来源 4](https://arxiv.org/pdf/2608.26641)

<a id="attention-aware-remasking"></a>

### Attention-Aware Remasking

[Attention-Aware Remasking: A Training-Free Approach for Enhancing Visual Fidelity in Multimodal Diffusion Language Models](https://aclanthology.org/2026.findings-emnlp.765/)

- 作者：Cha, Yechan; Chae, Dong-Kyu
- 来源日期：2026-10；发表状态：[Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.765/) (published)
- 贡献：通过视觉注意力修正只依赖词概率的重掩码策略，避免忽略图像中的证据。
- 方法：在 LLaDA-V 的选择步骤加入视觉置信度，并研究线索引导的解释生成。
- 实验依据：Table 3 reports CHAIR and object recall for captions generated without fine-tuning.
- 阅读边界：主任务中有监督微调，表 3 另行报告无需微调的图像描述幻觉实验。
- 核对来源：[来源 1](https://aclanthology.org/2026.findings-emnlp.765/) · [来源 2](https://aclanthology.org/2026.findings-emnlp.765.pdf) · [来源 3](https://github.com/yechancha/Attention-aware-Remasking)

<a id="vigor"></a>

### VIGOR

[VIGOR: Visual Gain Ordering for Hallucination Mitigation in Multimodal Discrete Diffusion Language Models](https://arxiv.org/abs/2611.05066)

- 作者：Chen, Junzhe; Qin, Tian; Shi, Eugenie; Zhang, Tianshu; Ju, Qiang; Wen, Lijie
- 来源日期：2026-11-03；发表状态：[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155830) (accepted)
- 贡献：以真实图像与视觉消融条件下的置信度差异调整解掩码顺序，延缓缺少视觉支持的提交。
- 方法：免训练、即插即用的 Visual Gain Ordering，在 LLaDA-V 与 Lumina-DiMOO 上评测。
- 实验依据：Table 1 compares POPE on LLaDA-V and Lumina-DiMOO. The paper also evaluates CHAIR and AMBER.
- 阅读边界：每步引入视觉消融前向；与仅重排或离线校准方法比较时应控制计算预算。
- 核对来源：[来源 1](https://arxiv.org/abs/2611.05066) · [来源 2](https://arxiv.org/pdf/2611.05066) · [来源 3](https://neurips.cc/virtual/2026/poster/155830) · [来源 4](https://github.com/THU-BPM/Vigor)

<a id="cd-apc"></a>

### CD-APC

[Look Before You Commit: Visual-Evidence-Guided Decoding for Multimodal Diffusion Language Models](https://arxiv.org/abs/2611.31677)

- 作者：Hu, Tongxiao; Zhao, Yikai; Zhao, Qiyan; Yuan, Xiaosong; Chen, Xuhang; Cheng, Pengzhou; Zhang, Xiaofeng
- 来源日期：2026-11-23；发表状态：Preprint
- 贡献：在基础模型支持的候选池中加入视觉证据评分，并通过双重门控决定是否提交 token。
- 方法：结合模型可接受性、对比分布集中度与跨步难度窗口，研究高置信但缺乏图像依赖的提交。
- 实验依据：A 60-example LLaVABench-in-the-Wild audit separates wrong visual entities from repetition and short outputs.
- 阅读边界：置信度不能直接代表视觉证据；方法收益需连同额外消融前向与门控开销报告。
- 核对来源：[来源 1](https://arxiv.org/abs/2611.31677) · [来源 2](https://arxiv.org/pdf/2611.31677)

## Visual mitigation through attention and hidden states

<a id="mpd-pac"></a>

### MPD-PAC

[Mitigating Mask Prior Drift and Positional Attention Collapse in Large Diffusion Vision-Language Models](https://arxiv.org/abs/2605.14530)

- 作者：Hong, Sujung; Yoon, Chanyong; Hwang, Seong Jae
- 来源日期：2026-05-14；发表状态：[ICML 2026](https://proceedings.mlr.press/v306/hong26k.html) (published)
- 贡献：分析掩码先验漂移和位置注意力坍缩对视觉依赖的影响。
- 方法：在解码阶段抑制掩码先验，并对旋转位置编码作单调缩放。
- 实验依据：Table 5 evaluates LLaDA-V on COCO CHAIR and AMBER-G, including coverage.
- 阅读边界：表 5 的幻觉对照基于 LLaDA-V，需要同时检查对象覆盖率。
- 核对来源：[来源 1](https://arxiv.org/abs/2605.14530) · [来源 2](https://proceedings.mlr.press/v306/hong26k.html) · [来源 3](https://arxiv.org/pdf/2605.14530) · [来源 4](https://github.com/hong-sujung/MPD-PAC)

<a id="edar"></a>

### EDAR

[Fixing Semantic Blind Spots in Anchor Tokens of dMLLMs](https://aclanthology.org/2026.findings-acl.966/)

- 作者：Xu, Ruixuan; Xu, Jiexi; Zhao, Qiyan; Zhang, Xiaofeng
- 来源日期：2026-07；发表状态：[Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.966/) (published)
- 贡献：分析语义锚点的注意力汇聚与 RoPE 距离衰减，缓解对部分视觉区域的忽视。
- 方法：Extrinsic Distance-Aware Regularization 在注意力 key 空间施加距离感知的推理时修正。
- 实验依据：Table 2 reports CHAIR on LLaDA-V. Table 3 extends the comparison to LaViDa-L.
- 阅读边界：网页摘要与会议 PDF 的模型范围表述不同；具体实验以正式 PDF 为准。
- 核对来源：[来源 1](https://aclanthology.org/2026.findings-acl.966/) · [来源 2](https://aclanthology.org/2026.findings-acl.966.pdf)

<a id="gads"></a>

### GADS

[When Anchors Commit, Coherence Breaks](https://openreview.net/forum?id=vwvDGT3GUw)

- 作者：Anonymous
- 来源日期：2026-08-20；发表状态：Anonymous submission (archived abstract)
- 贡献：研究回复尾部先于中段确定时，长描述中的连贯性和对象幻觉如何变化。
- 方法：对局部窗口中的注意力集中位置施加约束，让待生成的中间区域更早获得上下文。
- 实验依据：The abstract reports object hallucination rates on LLaDA-V, MMaDA and LaViDa in addition to coherence results.
- 阅读边界：收录依据是单独报告的对象幻觉变化，不能由连贯性指标推断事实性。 依据归档作者摘要，未核到全文或正式录用信息。
- 核对来源：[来源 1](https://openreview.net/forum?id=vwvDGT3GUw) · [来源 2](https://datasets-server.huggingface.co/rows?dataset=nielsr%2Ficlr-2027-reviews&config=submissions&split=train&offset=637&length=1)

<a id="eps"></a>

### EPS

[Regulating Dynamic Attention Allocation in Diffusion Multimodal Large Language Models](https://openreview.net/forum?id=nm9WPo1Spl)

- 作者：Anonymous
- 来源日期：2026-09-11；发表状态：Anonymous submission (archived abstract)
- 贡献：研究输出 token 吸收过多注意力导致图像信息被忽略的问题。
- 方法：按每步每头识别注意力汇聚点，有选择地衰减低语义 token 的影响。
- 实验依据：The abstract reports sentence-level CHAIR and controlled attention interventions across three diffusion VLMs.
- 阅读边界：干预只针对筛选出的低语义位置，不能概括成抑制所有高注意力 token。 依据归档作者摘要，未核到全文或正式录用信息。
- 核对来源：[来源 1](https://openreview.net/forum?id=nm9WPo1Spl) · [来源 2](https://datasets-server.huggingface.co/rows?dataset=nielsr%2Ficlr-2027-reviews&config=submissions&split=train&offset=9193&length=1)

<a id="uvc"></a>

### UVC

[Unmasking-Time Visual Calibration for Hallucination Mitigation in Multimodal Discrete Diffusion Language Models](https://link.springer.com/chapter/10.1007/978-3-032-37422-6_19)

- 作者：Qin, Tian; Chen, Junzhe; Zhang, Tianshu; Wen, Lijie
- 来源日期：2026-09-19；发表状态：[ECCV 2026](https://link.springer.com/chapter/10.1007/978-3-032-37422-6_19) (published)
- 贡献：用原图与退化图的多粒度激活差异离线构造视觉校准信号，仅注入仍被 mask 的位置。
- 方法：按 attention-head AUC 选择视觉信息充分的头，推理不增加额外图像对照前向。
- 实验依据：POPE, MME and open-ended CHAIR evaluation. The authors provide MMaDA and Lumina-DiMOO evaluation scripts.
- 阅读边界：免训练仍需离线配对样本与头筛选；低推理开销不应忽略校准成本。
- 核对来源：[来源 1](https://link.springer.com/chapter/10.1007/978-3-032-37422-6_19) · [来源 2](https://github.com/THU-BPM/UVC)

<a id="steprefine"></a>

### StepRefine

[Rethinking in Spikes: Mitigating Hallucinations in MDLMs with Step-Aware Decoding](https://arxiv.org/abs/2611.12901)

- 作者：Xu, Zhongxing; Wang, Zhonghua; Qian, Zhe; Su, Shiyan; Hu, Ming; Zou, Xiaocheng; Feng, Wei; Lin, Mingquan; Zhou, Yuyin; Peng, Yifan; Rezatofighi, Hamid; Ge, Zongyuan
- 来源日期：2026-10-14；发表状态：[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153158) (accepted)
- 贡献：检测去噪过程局部熵尖峰，在异常步骤暂缓离散提交并进行潜在表征细化。
- 方法：以概率加权 embedding 保留候选语义，用分布稳定性控制器决定细化何时停止。
- 实验依据：Section 4 evaluates visual hallucinations on MMHalu, Bingo and POPE, including LLaDA-V.
- 阅读边界：额外细化轮次应纳入成本；来源标注提交日早于 arXiv 编号月份，保留原始日期。
- 核对来源：[来源 1](https://arxiv.org/abs/2611.12901) · [来源 2](https://neurips.cc/Downloads/2026) · [来源 3](https://arxiv.org/html/2611.12901v1) · [来源 4](https://neurips.cc/virtual/2026/poster/153158) · [来源 5](https://arxiv.org/pdf/2611.12901)

<a id="denoising-residuals"></a>

### Denoising Residuals

[Remember, but Drop the Clocks: Training-Free Denoising Residuals for Multimodal Diffusion Language Models](https://arxiv.org/abs/2612.11920)

- 作者：Melis, Federico; Bertolani, Thomas; Zini, Leonardo; Compagnoni, Alberto; Sarto, Sara; Cornia, Marcella; Baraldi, Lorenzo
- 来源日期：2026-12-07；发表状态：Preprint
- 贡献：从之前步骤复用隐藏表征，并去掉其中的时间信号。
- 方法：研究保留跨步信息对视觉实体覆盖和无依据对象的影响。
- 实验依据：Table 8 reports CHAIR and recall on 100 GranD images. Instance errors fall for LaViDa and MMaDA-MixCoT, with unchanged sentence errors on the latter.
- 阅读边界：收录依据为表 8 的独立幻觉实验。样本只有 100 张图片，MMaDA-MixCoT 的句级 CHAIR 未变。
- 核对来源：[来源 1](https://arxiv.org/abs/2612.11920) · [来源 2](https://arxiv.org/pdf/2612.11920)

## Visual verification and correction

<a id="rediff"></a>

### ReDiff

[From Denoising to Refining: A Corrective Framework for Vision-Language Diffusion Model](https://arxiv.org/abs/2510.19871)

- 作者：Ji, Yatai; Wang, Teng; Ge, Yuying; Liu, Zhiheng; Yang, Sidi; Shan, Ying; Luo, Ping
- 来源日期：2025-10-22；发表状态：[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150917) (accepted)
- 贡献：针对并行解码中早期错误引发的视觉幻觉，训练扩散模型主动修订。
- 方法：先学习修正含有虚构视觉内容的样本，再借助外部反馈学习修改自己生成的初稿。
- 实验依据：The revision ablation separates synthetic hallucinations from syntax errors and evaluates caption factuality under parallel decoding.
- 阅读边界：需额外训练。论文区分句法修正、事实性和覆盖度，不能只看语言流畅性。
- 核对来源：[来源 1](https://arxiv.org/abs/2510.19871) · [来源 2](https://neurips.cc/virtual/2026/poster/150917) · [来源 3](https://arxiv.org/pdf/2510.19871) · [来源 4](https://github.com/jiyt17/ReDiff) · [来源 5](https://rediff-hku.github.io/) · [来源 6](https://neurips.cc/Downloads/2026)

<a id="egcc"></a>

### EGCC

[Masked-State Evidence for Correcting Object Hallucinations in Diffusion Vision-Language Models](https://openreview.net/forum?id=3BJ0rWJ59T)

- 作者：Anonymous
- 来源日期：2026-09-16；发表状态：Anonymous submission (archived abstract)
- 贡献：利用未揭示的回答状态评估对象是否有视觉支持，并针对局部提及纠错。
- 方法：对比对象存在性探针的连续分数和硬回答，再以视觉证据约束替换。
- 实验依据：The abstract reports COCO CHAIR and AMBER-Generative tests on LLaDA-V, MMaDA and LaViDa.
- 阅读边界：对象提取和探针分数的可靠性影响纠错范围。 依据归档作者摘要，未核到全文或正式录用信息。
- 核对来源：[来源 1](https://openreview.net/forum?id=3BJ0rWJ59T) · [来源 2](https://datasets-server.huggingface.co/rows?dataset=nielsr%2Ficlr-2027-reviews&config=submissions&split=train&offset=18431&length=1)

<a id="cover"></a>

### COVER

[Exploring and Mitigating Object Hallucination with Non-Autoregressive Vision-Language Models](https://openreview.net/forum?id=AtSdWkDzJN)

- 作者：Anonymous
- 来源日期：2026-09-17；发表状态：Anonymous submission (archived abstract)
- 贡献：结合自回归模型的对象发现能力与扩散模型的选择性提交，降低虚构对象的比例。
- 方法：对比原图和去除视觉输入的输出，再用视觉残差引导扩散解码，并尝试恢复有证据的遗漏项。
- 实验依据：The abstract compares LLaVA-1.5 and LLaDA-V and reports MSCOCO sentence-level CHAIR and object recall.
- 阅读边界：属于混合架构方案，分开看幻觉和遗漏。 依据归档作者摘要，未核到全文或正式录用信息。
- 核对来源：[来源 1](https://openreview.net/forum?id=AtSdWkDzJN) · [来源 2](https://datasets-server.huggingface.co/rows?dataset=nielsr%2Ficlr-2027-reviews&config=submissions&split=train&offset=19778&length=1)

<a id="write-time-verification"></a>

### Write-time Verification

[Additive write-time verification corrects early-committed visual errors](https://arxiv.org/abs/2612.04227)

- 作者：He, Chenxi; Liò, Pietro
- 来源日期：2026-12-02；发表状态：Preprint
- 贡献：在可验证视觉声明刚形成时联合外部验证器与生成器分布，阻断错误向后续文本传播。
- 方法：同时研究扩散与 AR 模型，将修复写回活跃生成状态，而不只修改已完成文本。
- 实验依据：Dream-VL and LLaDA-V experiments intervene on object and count errors at the moment an answer token is fixed.
- 阅读边界：依赖外部验证器；比较时需控制工具质量、候选范围、额外计算与正确声明损伤。
- 核对来源：[来源 1](https://arxiv.org/abs/2612.04227) · [来源 2](https://arxiv.org/pdf/2612.04227)
