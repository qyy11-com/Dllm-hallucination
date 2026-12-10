# 扩散语言模型幻觉论文笔记

最后核对：2026-12-10。由 `data/papers.json` 生成。

以下为基于原始摘要、论文文本或正式出版页面的简短归纳，并非逐篇复现报告。方法限制包括原文范围与编者建议；不将跨设置的指标直接排名。代码链接已追溯到作者资源，未进行实验复现。

## Text-only hallucination detection

<a id="tracedet"></a>

### TraceDet

[TraceDet: Hallucination Detection from the Decoding Trace of Diffusion Large Language Models](https://arxiv.org/abs/2510.01274)

- 作者：Chang, Shenxu; Yu, Junchi; Wang, Weixing; Chen, Yongqiang; Yu, Jialin; Torr, Philip; Gu, Jindong
- 来源日期：2025-09-30；发表状态：[ICLR 2026](https://openreview.net/forum?id=4puxTouUSV) (published)
- 贡献：把去噪过程视为 action trace，学习选择最有助于识别幻觉的子轨迹。
- 方法：基于跨步骤 token 熵训练子轨迹选择器与预测器；是本仓库的阅读起点。
- 阅读边界：需要轨迹访问与检测器训练；检测分数本身不会修复答案。
- 核对来源：[来源 1](https://arxiv.org/abs/2510.01274) · [来源 2](https://github.com/chang-sx/TraceDet) · [来源 3](https://openreview.net/forum?id=4puxTouUSV)

<a id="tdgnet"></a>

### TDGNet

[TDGNet: Hallucination Detection in Diffusion Language Models via Temporal Dynamic Graphs](https://arxiv.org/abs/2602.08048)

- 作者：Hemmat, Arshia; Torr, Philip; Chen, Yongqiang; Yu, Junchi
- 来源日期：2026-02-08；发表状态：[EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2479/) (published)
- 贡献：将逐步变化的 token 注意力关系建模为时间动态图，聚合轨迹中的事实性线索。
- 方法：稀疏化注意力图、更新 token 记忆，再用时间注意力汇总；需训练图检测器。
- 阅读边界：初版 arXiv 与正式会议版的实验范围不同；比较结果时应使用同一版本。
- 核对来源：[来源 1](https://arxiv.org/abs/2602.08048) · [来源 2](https://aclanthology.org/2026.emnlp-main.2479/)

<a id="dynhd"></a>

### DynHD

[DynHD: Hallucination Detection for Diffusion Large Language Models via Denoising Dynamics Deviation Learning](https://arxiv.org/abs/2603.16459)

- 作者：Qian, Yanyu; Tan, Yue; Liu, Yixin; Yu, Wang; Pan, Shirui
- 来源日期：2026-03-17；发表状态：[Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.368/) (published)
- 贡献：过滤低信息量 token，学习参考去噪轨迹，用实际不确定性轨迹的偏离检测幻觉。
- 方法：把语义相关证据构建与去噪动态偏差学习结合，覆盖 token 与时间两个维度。
- 阅读边界：需要学习参考证据与检测器；应报告跨数据集迁移和轨迹采集成本。
- 核对来源：[来源 1](https://arxiv.org/abs/2603.16459) · [来源 2](https://aclanthology.org/2026.findings-emnlp.368/)

<a id="hive"></a>

### HIVE

[HIVE: Hidden-Evidence Verification for Hallucination Detection in Diffusion Large Language Models](https://arxiv.org/abs/2604.26139)

- 作者：Zhao, Guoshenghui; Yu, Tan; Zhao, Weijie
- 来源日期：2026-04-28；发表状态：Preprint
- 贡献：选择去噪步骤与网络层中的隐藏证据，以连续前缀向验证语言模型提供轨迹信息。
- 方法：压缩隐藏状态并学习证据选择；验证器输出幻觉分数及结构化诊断。
- 阅读边界：需额外验证器及训练；诊断文本不等于外部事实证据，版本间摘要和作者顺序有变化。
- 核对来源：[来源 1](https://arxiv.org/abs/2604.26139)

<a id="tre"></a>

### TRE

[TRE: Training-Free Hallucination Detection for Diffusion Language Models](https://arxiv.org/abs/2607.22661)

- 作者：Weng, Pengcheng; Qian, Yanyu; Tan, Yue; Liu, Yixin
- 来源日期：2026-06-29；发表状态：[EACL 2027 (author-reported)](https://yixinliu233.github.io/publications/) (accepted)
- 贡献：仅使用一次生成中正在解除 mask 的 token 熵，以后期权重汇总为幻觉风险。
- 方法：Temporal-weighted Revealing Entropy：无参数、无需检测器训练或重复采样。
- 阅读边界：免训练仍需读取逐步分布；权重与评测协议的泛化需要单独检查。日期按来源标注，不从 arXiv 编号推算。 会议归属依据作者的出版物列表，尚未以正式会议录复核；按作者报告的录用状态记录。
- 核对来源：[来源 1](https://arxiv.org/abs/2607.22661) · [来源 2](https://www.preprints.org/manuscript/202606.2166) · [来源 3](https://yixinliu233.github.io/publications/)

<a id="demts"></a>

### DeMTS

[DeMTS: Denoising Trajectories as Multivariate Time Series for Hallucination Detection in Diffusion Language Models](https://arxiv.org/abs/2608.14632)

- 作者：Zhang, Xin; Wang, Yili; Tan, Yue; He, Xin; Qian, Yanyu; Liu, Yixin; Chang, Yi; Pan, Shirui; Wang, Xin
- 来源日期：2026-07-24；发表状态：[AAAI 2027 (author-reported)](https://yixinliu233.github.io/publications/) (accepted)
- 贡献：保留 token × 去噪步骤的二维结构，将轨迹转换为潜变量上的多元时间序列。
- 方法：轨迹保持的 token-to-variable 分配配合动态变量关系与时间编码，训练幻觉预测器。
- 阅读边界：学习到的变量不是天然固定的语义实体；日期按来源标注，不从 arXiv 编号推算。 会议归属依据作者的出版物列表，尚未以正式会议录复核；按作者报告的录用状态记录。
- 核对来源：[来源 1](https://arxiv.org/abs/2608.14632) · [来源 2](https://www.preprints.org/manuscript/202608.0350) · [来源 3](https://yixinliu233.github.io/publications/)

## Text-only hallucination mitigation

<a id="oscar"></a>

### OSCAR

[OSCAR: Orchestrated Self-verification and Cross-path Refinement](https://arxiv.org/abs/2604.01624)

- 作者：Shah, Yash; Chakraborty, Abhijit; Devulapally, Naresh Kumar; Lokhande, Vishnu; Gupta, Vivek
- 来源日期：2026-04-02；发表状态：Preprint
- 贡献：利用不同揭示顺序的多条去噪链定位不可靠位置，再结合检索证据进行定向重掩码。
- 方法：跨链 Shannon 熵与 commitment uncertainty localization；推理时自验证和跨路径修正。
- 阅读边界：免训练不代表单次生成或无需外部知识；成本包含多链采样与检索。
- 核对来源：[来源 1](https://arxiv.org/abs/2604.01624) · [来源 2](https://github.com/coral-lab-asu/Oscar-DLLM-Hallucination-Reduction)

<a id="tracesteer"></a>

### TRACESTEER

[TRACESTEER: Trace Driven Activation Steering for Hallucination Mitigation in Diffusion Language Models](https://arxiv.org/abs/2610.18173)

- 作者：Zhang, Xin; Wang, Yili; Tan, Yue; He, Xin; Miao, Rui; Liu, Yixin; Chang, Yi; Wang, Xin
- 来源日期：2026-10-13；发表状态：Preprint
- 贡献：把此前去噪预测作为反馈，同时调整激活引导方向与强度，以改善事实可靠性。
- 方法：DF-Steering 构造随步骤变化的向量，TS-Gate 用不确定性和时间控制干预幅度。
- 阅读边界：冻结主干但需要事实监督学习引导模块，不能标为完全免训练。
- 核对来源：[来源 1](https://arxiv.org/abs/2610.18173)

<a id="retrace"></a>

### ReTrace

[Not All Errors Are Final: Hallucination Mitigation as Trajectory Search in Diffusion Language Models](https://arxiv.org/abs/2612.13589)

- 作者：Xiang, Sike; Zhu, Yuqicheng; Sun, Bohang; Atapour-Abarghouei, Amir; Yu, Jialin
- 来源日期：2026-12-08；发表状态：Preprint
- 贡献：使用上一条轨迹的后期风险证据，在后续生成的早期进行选择性轨迹搜索与修复。
- 方法：不更新主干、不在推理时使用金答案或外部知识；使用 Learn Then Test 校准搜索策略。
- 阅读边界：不访问外部知识不等于不需要校准数据；还需报告错误修复、正确答案损伤与额外采样成本。
- 核对来源：[来源 1](https://arxiv.org/abs/2612.13589) · [来源 2](https://arxiv.org/html/2612.13589v1)

## Hallucination analysis and faithfulness evaluation

<a id="lost-in-diffusion"></a>

### Lost in Diffusion

[Lost in Diffusion: Uncovering Hallucination Patterns and Failure Modes in Diffusion Large Language Models](https://arxiv.org/abs/2604.10556)

- 作者：Guo, Zhengnan; Tan, Fei
- 来源日期：2026-04-12；发表状态：[Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.882/) (published)
- 贡献：受控比较扩散与自回归模型的幻觉，分析推理计算量及扩散特有失效模式。
- 方法：关注提前终止、去噪不完整与上下文侵入，并比较不同解码顺序的计算扩展行为。
- 阅读边界：结论对应论文中的模型、匹配方式与任务，不能外推为所有扩散模型都更易幻觉。
- 核对来源：[来源 1](https://arxiv.org/abs/2604.10556) · [来源 2](https://aclanthology.org/2026.findings-acl.882/)

<a id="detectability-gap"></a>

### The Detectability Gap

[The Detectability Gap: Hidden Heterogeneity in Hallucination Detection Across Language Models](https://arxiv.org/abs/2609.35860)

- 作者：Darshan, Pranav; A, Pranav; T, Sravan Karthick; Moharir, Minal; Yamshchikov, Ivan P.
- 来源日期：2026-09-25；发表状态：[GlobalSouthAI @ NeurIPS 2026 (workshop)](https://arxiv.org/abs/2609.35860) (accepted)
- 贡献：区分高一致但错误与低一致错误，揭示总体检测指标掩盖的可检测性差异。
- 方法：同时研究 AR 与扩散模型，使用冻结分组和单轨迹检验分析一致性信号的边界。
- 阅读边界：分组与检测统计量可能耦合；摘要明确区分原始观察与更严格检验。Workshop 接收不等于主会接收。
- 核对来源：[来源 1](https://arxiv.org/abs/2609.35860)

<a id="table-faithfulness"></a>

### Table-to-Text Faithfulness

[A Diagnostic Study of Faithfulness in Diffusion Language Models for Table-to-Text Generation](https://arxiv.org/abs/2610.29602)

- 作者：Merimi, Zaynab; Marrakchi, Noussayba El; Satouf, Arthur
- 来源日期：2026-10-21；发表状态：Preprint
- 贡献：在 ToTTo 表格到文本任务中区分参考答案相似度与对输入表格的事实忠实性。
- 方法：比较 MDLM、LLaDA、AR 基线及适配模型，分析局部实体替换等错误。
- 阅读边界：BLEU 或语义相似度提高不保证源表格忠实性提高；属于特定任务的诊断研究。
- 核对来源：[来源 1](https://arxiv.org/abs/2610.29602)

<a id="reasoning-rationalization"></a>

### Reasoning or Rationalization?

[Reasoning or Rationalization? Probing the Logic of Diffusion Models](https://openreview.net/pdf?id=BciL4yYAQJ)

- 作者：Anonymous
- 来源日期：未核实；发表状态：Anonymous manuscript; publication status unverified
- 贡献：研究扩散事实核验中的提前判定、细化漂移，以及为错误结论编造理由的现象。
- 方法：在 LLaDA 和 AVeriTeC 上改变判定揭示时机，并用干预检查解释与事实的一致性。
- 阅读边界：已核对 OpenReview 收录的匿名稿文本；作者、准确公开日期及最终发表状态未核实，不标为 ACL 接收论文。
- 核对来源：[来源 1](https://openreview.net/pdf?id=BciL4yYAQJ) · [来源 2](https://openreview.net/pdf/f9f3ba24bbe24cad44239ecbd529b035a13b9f86.pdf)

## Multimodal diffusion hallucinations

<a id="visage"></a>

### VISAGE

[Seeing to Ground: Visual Attention for Hallucination-Resilient MDLLMs](https://arxiv.org/abs/2603.25711)

- 作者：Narnaware, Vishal; Gupta, Animesh; Zhai, Kevin; Wang, Zhenyi; Shah, Mubarak
- 来源日期：2026-03-26；发表状态：[ECCV 2026](https://animesh-007.github.io/VISAGE-ECCV26/) (published)
- 贡献：以视觉注意力的空间集中程度校准 token 排序，使提交决策更依赖局部图像证据。
- 方法：使用跨注意力空间熵与注意力头定位共识进行免训练重排序。
- 阅读边界：需要读取注意力；注意力集中仅为 grounding 代理，不能视为事实真值。
- 核对来源：[来源 1](https://arxiv.org/abs/2603.25711) · [来源 2](https://animesh-007.github.io/VISAGE-ECCV26/)

<a id="edar"></a>

### EDAR

[Fixing Semantic Blind Spots in Anchor Tokens of dMLLMs](https://aclanthology.org/2026.findings-acl.966/)

- 作者：Xu, Ruixuan; Xu, Jiexi; Zhao, Qiyan; Zhang, Xiaofeng
- 来源日期：2026-07；发表状态：[Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.966/) (published)
- 贡献：分析语义锚点的注意力汇聚与 RoPE 距离衰减，缓解对部分视觉区域的忽视。
- 方法：Extrinsic Distance-Aware Regularization 在注意力 key 空间施加距离感知的推理时修正。
- 阅读边界：网页摘要与会议 PDF 的模型范围表述不同；具体实验以正式 PDF 为准。
- 核对来源：[来源 1](https://aclanthology.org/2026.findings-acl.966/)

<a id="vgr"></a>

### VGR

[When Diffusion Language Models Hesitate: Detecting and Correcting Visual Hallucinations via Confidence Fluctuation](https://proceedings.mlr.press/v306/song26d.html)

- 作者：Song, Wenzheng; Chen, Pei; Tan, Yichen; Li, Zejian; Sun, Lingyun
- 来源日期：2026-07；发表状态：[ICML 2026](https://proceedings.mlr.press/v306/song26d.html) (published)
- 贡献：从去噪时置信度波动定位不确定文本跨度，再重新提取视觉证据并原位重掩码。
- 方法：Visual-Guided Refinement 将轨迹检测与视觉细节重访相结合，面向图像描述和视觉幻觉。
- 阅读边界：置信度波动是相关信号；修复还依赖视觉证据提取，需计入完整推理成本。
- 核对来源：[来源 1](https://proceedings.mlr.press/v306/song26d.html)

<a id="wiener-filtering"></a>

### Wiener Representation Filtering

[Wiener Representation Filtering for VLM Hallucination Suppression](https://arxiv.org/abs/2608.08167)

- 作者：Ali, Ameen; Zoabi, Tamim; Brami, Lidor; Wolf, Lior
- 来源日期：2026-08-08；发表状态：Preprint
- 贡献：利用正确与幻觉表征的协方差构造 Wiener 型滤波，抑制与幻觉相关的隐藏分量。
- 方法：离线校准后把修正吸收进选定层权重；论文也报告离散扩散模型上的迁移实验。
- 阅读边界：主要实验包含 AR VLM，属于跨范式工作；无需梯度训练但需要配对校准数据。
- 核对来源：[来源 1](https://arxiv.org/abs/2608.08167)

<a id="reliability-dvlm"></a>

### Reliability Challenges

[Reliability Challenges in Diffusion Vision-Language Models](https://arxiv.org/abs/2609.01318)

- 作者：Atabuzzaman, Md.; Thomas, Chris
- 来源日期：2026-09-01；发表状态：[EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2561/) (published)
- 贡献：系统比较扩散 VLM 的视觉幻觉、语言质量与偏差，分析解码步骤相关的可靠性信号。
- 方法：覆盖六个扩散模型与 AR 基线；讨论二元回答倾向、选择题长度偏好及晚提交低置信 token。
- 阅读边界：偏差、流畅性与幻觉应分别报告；不同模型家族不应被合并成单一因果结论。
- 核对来源：[来源 1](https://arxiv.org/abs/2609.01318) · [来源 2](https://aclanthology.org/2026.emnlp-main.2561/)

<a id="uvc"></a>

### UVC

[Unmasking-Time Visual Calibration for Hallucination Mitigation in Multimodal Discrete Diffusion Language Models](https://link.springer.com/chapter/10.1007/978-3-032-37422-6_19)

- 作者：Qin, Tian; Chen, Junzhe; Zhang, Tianshu; Wen, Lijie
- 来源日期：2026-09-19；发表状态：[ECCV 2026](https://link.springer.com/chapter/10.1007/978-3-032-37422-6_19) (published)
- 贡献：用原图与退化图的多粒度激活差异离线构造视觉校准信号，仅注入仍被 mask 的位置。
- 方法：按 attention-head AUC 选择视觉信息充分的头，推理不增加额外图像对照前向。
- 阅读边界：免训练仍需离线配对样本与头筛选；低推理开销不应忽略校准成本。
- 核对来源：[来源 1](https://link.springer.com/chapter/10.1007/978-3-032-37422-6_19)

<a id="dynahall"></a>

### DynaHall / PGS

[Before the Token Commits: Trajectory-Level Benchmarking of Visual Hallucinations in Diffusion VLMs](https://arxiv.org/abs/2609.34772)

- 作者：Wang, Yadong; Yue, Siping; Tian, Yu; Geng, Chuanxing; Chen, Xiang
- 来源日期：2026-09-28；发表状态：Preprint
- 贡献：以轨迹级协议评估对象、数量、属性和关系幻觉，区分尚未提交的答案倾向与最终输出。
- 方法：提出 DynaHall 及 Pre-commitment Gradient Steering，在答案仍被 mask 的阶段干预。
- 阅读边界：中间状态测量需要白盒 logits；二元命题结果不能直接替代开放式描述评测。
- 核对来源：[来源 1](https://arxiv.org/abs/2609.34772) · [来源 2](https://arxiv.org/html/2609.34772v1)

<a id="steprefine"></a>

### StepRefine

[Rethinking in Spikes: Mitigating Hallucinations in MDLMs with Step-Aware Decoding](https://arxiv.org/abs/2611.12901)

- 作者：Xu, Zhongxing; Wang, Zhonghua; Qian, Zhe; Su, Shiyan; Hu, Ming; Zou, Xiaocheng; Feng, Wei; Lin, Mingquan; Zhou, Yuyin; Peng, Yifan; Rezatofighi, Hamid; Ge, Zongyuan
- 来源日期：2026-10-14；发表状态：[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153158) (accepted)
- 贡献：检测去噪过程局部熵尖峰，在异常步骤暂缓离散提交并进行潜在表征细化。
- 方法：以概率加权 embedding 保留候选语义，用分布稳定性控制器决定细化何时停止。
- 阅读边界：额外细化轮次应纳入成本；来源标注提交日早于 arXiv 编号月份，保留原始日期。
- 核对来源：[来源 1](https://arxiv.org/abs/2611.12901) · [来源 2](https://neurips.cc/Downloads/2026) · [来源 3](https://arxiv.org/html/2611.12901v1) · [来源 4](https://neurips.cc/virtual/2026/poster/153158)

<a id="vigor"></a>

### VIGOR

[VIGOR: Visual Gain Ordering for Hallucination Mitigation in Multimodal Discrete Diffusion Language Models](https://arxiv.org/abs/2611.05066)

- 作者：Chen, Junzhe; Qin, Tian; Shi, Eugenie; Zhang, Tianshu; Ju, Qiang; Wen, Lijie
- 来源日期：2026-11-03；发表状态：[NeurIPS 2026](https://arxiv.org/abs/2611.05066) (accepted)
- 贡献：以真实图像与视觉消融条件下的置信度差异调整解掩码顺序，延缓缺少视觉支持的提交。
- 方法：免训练、即插即用的 Visual Gain Ordering，在 LLaDA-V 与 Lumina-DiMOO 上评测。
- 阅读边界：每步引入视觉消融前向；与仅重排或离线校准方法比较时应控制计算预算。
- 核对来源：[来源 1](https://arxiv.org/abs/2611.05066)

<a id="cd-apc"></a>

### CD-APC

[Look Before You Commit: Visual-Evidence-Guided Decoding for Multimodal Diffusion Language Models](https://arxiv.org/abs/2611.31677)

- 作者：Hu, Tongxiao; Zhao, Yikai; Zhao, Qiyan; Yuan, Xiaosong; Chen, Xuhang; Cheng, Pengzhou; Zhang, Xiaofeng
- 来源日期：2026-11-23；发表状态：Preprint
- 贡献：在基础模型支持的候选池中加入视觉证据评分，并通过双重门控决定是否提交 token。
- 方法：结合模型可接受性、对比分布集中度与跨步难度窗口，研究高置信但缺乏图像依赖的提交。
- 阅读边界：置信度不能直接代表视觉证据；方法收益需连同额外消融前向与门控开销报告。
- 核对来源：[来源 1](https://arxiv.org/abs/2611.31677)

<a id="write-time-verification"></a>

### Write-time Verification

[Additive write-time verification corrects early-committed visual errors](https://arxiv.org/abs/2612.04227)

- 作者：He, Chenxi; Liò, Pietro
- 来源日期：2026-12-02；发表状态：Preprint
- 贡献：在可验证视觉声明刚形成时联合外部验证器与生成器分布，阻断错误向后续文本传播。
- 方法：同时研究扩散与 AR 模型，将修复写回活跃生成状态，而不只修改已完成文本。
- 阅读边界：依赖外部验证器；比较时需控制工具质量、候选范围、额外计算与正确声明损伤。
- 核对来源：[来源 1](https://arxiv.org/abs/2612.04227)

## General hallucination and factuality evaluation references

<a id="chair"></a>

### CHAIR

[Object Hallucination in Image Captioning](https://arxiv.org/abs/1809.02156)

- 作者：Rohrbach, Anna; Hendricks, Lisa Anne; Burns, Kaylee; Darrell, Trevor; Saenko, Kate
- 来源日期：2018-09-06；发表状态：[EMNLP 2018](https://aclanthology.org/D18-1437/) (published)
- 贡献：评估图像描述中对象幻觉的经典工作，提供句子级与实例级衡量视角。
- 方法：常作为开放式描述幻觉指标，与 POPE 互补。
- 阅读边界：对象词表、同义词处理与标注覆盖会影响结果；不能覆盖所有属性和关系错误。
- 核对来源：[来源 1](https://arxiv.org/abs/1809.02156) · [来源 2](https://aclanthology.org/D18-1437/)

<a id="truthfulqa"></a>

### TruthfulQA

[TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://arxiv.org/abs/2109.07958)

- 作者：Lin, Stephanie; Hilton, Jacob; Evans, Owain
- 来源日期：2021-09-08；发表状态：[ACL 2022](https://aclanthology.org/2022.acl-long.229/) (published)
- 贡献：测试语言模型是否会复述常见误解与虚假信念，用于事实可靠性研究。
- 方法：TRACESTEER 等工作用于检验事实性提升。
- 阅读边界：生成式与选择式设置不可混用；并非 token 级幻觉定位基准。
- 核对来源：[来源 1](https://arxiv.org/abs/2109.07958) · [来源 2](https://aclanthology.org/2022.acl-long.229/)

<a id="pope"></a>

### POPE

[Evaluating Object Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2305.10355)

- 作者：Li, Yifan; Du, Yifan; Zhou, Kun; Wang, Jinpeng; Zhao, Wayne Xin; Wen, Ji-Rong
- 来源日期：2023-05-17；发表状态：[EMNLP 2023](https://aclanthology.org/2023.emnlp-main.20/) (published)
- 贡献：用对象存在性问题评估视觉语言模型的对象幻觉，包含不同负例采样方式。
- 方法：可用于扩散 VLM 的最终输出评测，需报告具体数据集和采样子集。
- 阅读边界：二元回答偏差可能影响分数；不是专门的轨迹级扩散基准。
- 核对来源：[来源 1](https://arxiv.org/abs/2305.10355) · [来源 2](https://aclanthology.org/2023.emnlp-main.20/)

<a id="hallusionbench"></a>

### HallusionBench

[HallusionBench: An Advanced Diagnostic Suite for Entangled Language Hallucination and Visual Illusion in Large Vision-Language Models](https://arxiv.org/abs/2310.14566)

- 作者：Guan, Tianrui; Liu, Fuxiao; Wu, Xiyang; Xian, Ruiqi; Li, Zongxia; Liu, Xiaoyu; Wang, Xijun; Chen, Lichang; Huang, Furong; Yacoob, Yaser; Manocha, Dinesh; Zhou, Tianyi
- 来源日期：2023-10-23；发表状态：[CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/papers/Guan_HallusionBench_An_Advanced_Diagnostic_Suite_for_Entangled_Language_Hallucination_and_CVPR_2024_paper.pdf) (published)
- 贡献：针对图像语境中的语言幻觉与视觉错觉构建评测，补充简单对象存在性测试。
- 方法：被多模态扩散幻觉方法用于评估视觉依赖和回答可靠性。
- 阅读边界：需要保留原始题目分组与判分协议，不能只比较一个汇总准确率。
- 核对来源：[来源 1](https://arxiv.org/abs/2310.14566) · [来源 2](https://openaccess.thecvf.com/content/CVPR2024/papers/Guan_HallusionBench_An_Advanced_Diagnostic_Suite_for_Entangled_Language_Hallucination_and_CVPR_2024_paper.pdf)

<a id="ragtruth"></a>

### RAGTruth

[RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models](https://arxiv.org/abs/2401.00396)

- 作者：Niu, Cheng; Wu, Yuanhao; Zhu, Juno; Xu, Siliang; Shum, Kashun; Zhong, Randy; Song, Juntong; Zhang, Tong
- 来源日期：2023-12-31；发表状态：[ACL 2024](https://aclanthology.org/2024.acl-long.585/) (published)
- 贡献：面向检索增强生成建立幻觉语料，支持细粒度幻觉分析。
- 方法：为检索证据条件下的回答忠实性及 span 级检测提供参考；OSCAR 使用此类场景。
- 阅读边界：主要源于常规 RAG 设定；应用到扩散输出时应重新说明生成与标注过程。
- 核对来源：[来源 1](https://arxiv.org/abs/2401.00396) · [来源 2](https://aclanthology.org/2024.acl-long.585/)
