TQPC 路线与跨模型验证建议

核查日期：2026-09-05。范围：会话 01a07033-932b-72d3-986b-2204a6f40ff5 的研究进度、MCFlow 不可获取后的替代路径，以及本次获授权的外部评审。本文是路线建议；正式 P1 仍未通过。

**建议先保留研究内核，修改 P1 的检验对象，并把跨独立模型复核列为一般性主张的必要证据。** 单个模型可以承担第一轮机制探针。论文若要声称现有材料生成模型存在一类共同问题，应在不同模型家族复现；换随机种子、检查点或在同一骨干上加不同引导不等于跨家族证据。两个家族是本次可启动的设计，不是充分性定理，也不能据此推广到所有模型。

目前更准确的表述是“待验证的问题假说”。已有 P0 验证了有限表示签名在冻结合成测试中的行为；P1 CPU 包验证了独立小模型的工程流程。两者都没有证明真实生成模型存在有害的路径不相容，也没有验证 TQPC 的效果。[P0 报告](../../results/p0-20260904-confirmatory02/P0_REPRESENTATION_REPORT.md)、[工程进度](../../progress.md)。

**MCFlow 的原定验证路径目前关闭；新的候选需要明确修改字段。** 旧 P1 使用完整逐位原子类型 A，要求同一检查点原生提供联合生成及严格锁定 A 的条件生成。下面两个候选支持的共同字段是最简化学式 C，而不是 A。这保留了条件族相容性的一部分问题，但缩小了原研究范围；还不能验证完整 any-to-any 路径、任意字段顺序或原 P1。

| 候选 | 核实到的官方能力 | 尚未通过的门槛 |
|---|---|---|
| CrystalFormer 当前 multitask 检查点，自回归/Wyckoff 表示 | 模型卡明确同一权重支持空条件与化学式条件。成分提取按多重度计数后除最大公约数；官方 Hugging Face 权重端点 HEAD 返回二进制文件、200，大小 166094129 字节 | 尚未完整下载、加载权重及核对实际配置、在目标 CPU 运行；条件分支有元素掩码但不严格锁定计量比；默认空间群采样策略有干预 |
| Chemeleon composition 模型，扩散/GNN | 官方论文规定按字母序输入最简化学式；代码在同一 decoder 内计算条件与 learned-null 分支。生成器和 CLIP 的 Figshare 公共 API 均返回二进制 Range 响应 206，文件大小分别为 757699274、1479971138 字节；各仅读取 64 字节 | 尚未完整下载、加载当前发布权重并核对训练配置和所有离线依赖；原子数 N 是外部输入；计量比不是硬锁定；CPU 成本未测 |

来源：[CrystalFormer 模型卡](https://github.com/deepmodeling/CrystalFormer/blob/main/MODEL_CARD.md)、[成分定义](https://github.com/deepmodeling/CrystalFormer/blob/main/crystalformer/src/formula.py)、[采样代码](https://github.com/deepmodeling/CrystalFormer/blob/main/crystalformer/src/sample.py)；[Chemeleon 论文](https://www.nature.com/articles/s41467-025-59636-y)、[模型代码](https://github.com/hspark1212/chemeleon/blob/main/chemeleon/modules/chemeleon.py)、[权重入口](https://github.com/hspark1212/chemeleon/blob/main/chemeleon/constants.py)。接口依据是本次读取的官方当前代码，不能把旧论文的能力自动等同于当前发布检查点。代码快照、散列及网络探针均在审查记录包内。

修改后先问一个具体问题：同一个模型，直接生成后筛出化学式为 c 的结构，与从一开始输入 c 生成的结构，在控制条件后是否具有相同的结构分布？再问这些差异是否影响材料筛选结果。

设 Z 包含原子类型、坐标和晶格，C=g(Z) 是最简化学式；q0 是同一检查点的空条件分支，qc 是其已训练的化学式条件分支。外部固定变量省略时，先分别统计：

1. **条件命中：** qc 生成结果中 g(Z)≠c 的比例。化学式命中不完美是 Chemeleon 已知现象，不能包装成本项目的新发现。
2. **命中后的结构差异：** 比较 q0(Z｜g(Z)=c) 和 qc(Z｜g(Z)=c)。同时保留两侧全部原始样本、失效记录及筛选成本。拒绝筛选改变所比较的分布，必须明确写出；命中后有差异仍不自动等于有害异常。
3. **可选路径混合：** 如果比较 q0 与 Σc q0(C=c)qc，混合权重应来自该模型自己的实际边缘分布。不能擅自换成测试集成分先验。逐成分分析仍然必要，混合可能抵消不同方向的差异。

Chemeleon 的 q0 仍给定外部 N，不能称为对全部变量无条件。CrystalFormer 的原生生成不锁定 N。先把各自模型内部的比较做合法，再定义可对照的物理支持集。常规胞、原胞、超胞中的原子数不同，不能把两套接口里同名的 N 直接视为同一变量；需要声明晶胞标准化及筛选规则。若无法统一任务合同，就只做各自范围内的独立复核，不能汇总成同条件的跨模型效应。

**证据顺序建议如下。**

| 阶段 | 要解决的问题 | 可以支持的结论 |
|---|---|---|
| 接口与成本探针 | 官方权重能否加载；双分支是否确实训练过；依赖能否离线部署；目标 CPU 吞吐、内存及成分命中率如何 | 候选能否承担实际检验。没有接口或算力只能说明本设计不可执行，不能否定科学假说 |
| 一个模型的机制研究 | 排除表示差异、采样设置、元素掩码、N 错位、有限样本等解释后，是否存在可重复差异 | 该模型及测试范围内的现象；据此冻结确认性协议 |
| 独立家族复核 | 在另一家族及预先定义的多个成分/结构子集上，是否复现同类现象 | 限定范围的跨模型证据。记录阴性结果；不按结果筛掉模型或化学体系 |
| 材料后果及方法增益 | 差异是否改变结构覆盖、筛选质量、候选排序或单位成本收益；TQPC 能否超过强基线 | 支持或不支持继续开发 TQPC。单纯散度非零不足以支持方法必要性 |

候选和排除标准应在看到正式结果前确定。探索样本可以用于选成分及估计方差，确认性样本需要独立。样本量由最小有意义效应、误差水平、先导方差与实测成本共同决定；报告效应量、区间和多重比较规则。不能凭空规定固定样本数、两天工期或成功比例，也不能把首个探针的阴性结果当成全体模型的反证。

CrystalFormer 首先审查 K=0、top_p=1、temperature=1 的采样配置，仍须区分原生元素掩码和去掩码诊断。Chemeleon 代码的输出为 (1-scale)×null + scale×conditional，因此使用 scale=0/1 检查空条件与未额外引导的条件分支；默认 scale=2 改变采样目标。数值误差控制随架构制定，不能给自回归模型套用扩散步数检查。

无条件分支不是物理真值。应把真实保留数据与适当材料指标作为参照，检验实际使用后果，避免为了相容性把较好的分支拖向较差分支。代理势能模型给出的稳定性判断也不能自动当成 DFT 结论。TQPC 必须与晶胞标准化、常规结构匹配、常规一致性训练，以及适用时的拒绝采样/重加权等方法，在相同任务和可比成本下比较。拒绝采样若直接从同一个联合分布构造条件，相容性可能按构造成立；不能拿它冒充独立学到的条件分支。

P0 的有限签名不是完备的物理等价度量。需要单独检验尊重晶体物理等价的比较是否比强通用基线带来可重复的增益，不能把“存在不一致”直接推成“TQPC 必须有效”。

其他路线需要单独立题：SCIGEN 已支持冻结生成骨干的结构约束采样；Scout-matter/ACG 已包含化学体系与局域配位引导；LeMat-GenBench 已提供结构匹配和去重评测。因此“加一个配位约束”或“做一个去重检查表”都不能自动算新方向。这次是可行性核查，并非完整新颖性检索。[SCIGEN](https://github.com/RyotaroOKabe/SCIGEN)、[Scout-matter](https://github.com/link-lab3629/scout-matter)、[LeMat-GenBench](https://github.com/LeMaterial/lemat-genbench)。

本次直接相关文献的存在性核验全部通过；下表区分文献事实与本项目尚未获得的结果。

| 文献 | 作者与年份/来源 | 方法及与本任务的关系 | 核验 |
|---|---|---|---|
| [Space Group Informed Transformer for Crystalline Materials Generation](https://arxiv.org/abs/2403.15734) | Cao 等；预印本 2024，Science Bulletin 2025 | 晶体自回归/Wyckoff 表示；当前 multitask 接口以官方代码为准 | verified，arXiv |
| [CrystalFormer-CSP: Thinking Fast and Slow for Crystal Structure Prediction](https://arxiv.org/abs/2512.18251) | Cao、Ou、Wang，2025；arXiv 预印本 | 化学式到结构与后续优化；不能拿 CSP-only 权重充当空条件多任务权重 | verified，arXiv |
| [Exploration of crystal chemical space using text-guided generative artificial intelligence](https://www.nature.com/articles/s41467-025-59636-y) | Park、Onwuli、Walsh，2025；Nature Communications | 文本/化学式条件扩散；计量比未必命中是已知限制 | verified，Crossref |
| [Structural Constraint Integration in Generative Model for Discovery of Quantum Material Candidates](https://arxiv.org/abs/2407.04557) | Okabe 等，2024；此条指 arXiv 版本 | 冻结模型的结构约束采样；属于替代方向的现有方法 | verified，arXiv |
| [Finetuning-Free Diffusion Model with Adaptive Constraint Guidance for Inorganic Crystal Structure Generation](https://arxiv.org/abs/2604.13354) | de Lambilly 等，2026；arXiv 预印本 | 无需微调的约束引导，覆盖局域配位等条件；限制简单转题的新颖性 | verified，arXiv |
| [LeMat-GenBench: A Unified Evaluation Framework for Crystal Generative Models](https://arxiv.org/abs/2512.04562) | Betala 等，2025，2026 修订；arXiv 预印本 | 多模型统一评测；应继承其强标准化/匹配基线，不能重复造轮子 | verified，arXiv |

文献来源包含本地 paper/ 库、官方论文页面和官方代码。存在性核验结果为 PASS、无待核验项；它不证明本研究的新颖性，也不证明代码与权重能在目标 HPC 运行。

外部评审记录：沿用 Google Gemini 的项目持续授权；Claude 仅依据用户“授权本次 Claude 评审”参与本次任务。三个模型分别为 gemini-3.8-flash-high、gemini-3.1-pro-high、claude-opus-4-6-thinking。先按原候选讨论路线，再补充用户的跨模型要求及新发现的官方接口；最终轮三者均有条件支持缩小后的探针。早期“没有合适模型所以转方向”的建议缺少新候选依据，不能保留为最终事实。

Codex 对评审意见的裁决：采纳跨家族复核、数据参照、接口审计及强基线要求；不采纳“差异几乎必然”“有效样本易得就已经解决问题”“两个家族就能泛化到材料生成整体”“某个简单基线消除差异就证明所有 TQPC 研究无价值”等过强推断。SCIGEN 和 LeMat-GenBench 不是直接可互换的相容性修复算法。评审文本只提供质疑与建议，最终路线不按票数决定。

执行记录中保留了 agy 首次沙箱 socket 失败，以及 Claude CLI 的原始错误 `--effort is not supported for model "claude-opus-4-6-thinking"`。随后通过正常权限流程调用同一模型，Claude 仅移除不支持的参数，未替换模型；补充评审均成功结束。原始 agy 后端日志未直接归档，避免夹带账户噪声；请求、响应、模型及时间元数据、授权和公开源码快照见同目录 `REVIEW_TRACE.tar.gz`。
