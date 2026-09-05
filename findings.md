# 发现与决策

## 需求

- 写一份覆盖“文献调研 → 研究收敛 → P0/P1/P2 → 完整实验 → 论文写作 → 投稿与后续”的总 Todo。
- 必须针对当前 TQPC 项目，而不是泛化科研模板。
- 先由主代理整理结构，再调用 agy 起草文本。
- 写作必须“用人话”，但保留明确的技术指标、产物和停止条件。

## 研究发现

- 文献库、`IDEA_REPORT.md` 与 `NOVELTY_DOSSIER.md` 已形成主体，但仍有标识符核验和引用归属修正工作。
- 当前最终裁决是 `CONDITIONAL GO`；只批准 P0 与 P1。
- P0 是商空间、字段语义和指标压力测试，不训练新模型。
- P1 是冻结强基线的 direct/staged 路径病理与 NFE 诊断。
- 只有高精度下仍存在超过预注册 MPID、可复现且有害的非 solver 路径差异，P2 才能开始。
- P2 首版必须限制为 ordered、one-hot、单一 canonical representation、单一路径和最小 estimator。
- 当前没有 TQPC pilot、训练代码、实验结果或可支撑论文结果段的证据。
- 顶会升级需要至少两个强 backbone、两个数据集、多路径、多 seed，以及同预算强基线和 wrong-agreement 审计。

## 权威顺序

1. `RESEARCH_REVIEW.md`：技术范围和 GO/NO-GO 闸门。
2. `TQPC_TOP_VENUE_ASSESSMENT.md`：发表潜力与顶会证据门槛。
3. `review.md`：完整技术候选方案；与前两者冲突时服从后续审稿。
4. `cdc_prompt.md` 与 idea-stage 文档：长期任务边界和历史依据，不代表首版批准范围。

## 技术决策

| 决策 | 理由 |
|---|---|
| 每项任务写清“为什么、怎么做、完成证据、失败怎么办” | 降低空泛 checklist 的执行歧义 |
| 明确标出完成、待复核、未开始、阻塞四种状态 | 项目不是从零开始，也不能把文献完成误写成实验完成 |
| 为每阶段增加本地 2 核 4G 是否可做的提示 | 便于后续算力分配，但本文件不虚构精确训练成本 |
| 保留 NO-GO 后的 benchmark/interface 降级路线 | 阴性结果也应转化为诚实、可发表的研究资产 |

## 遇到的问题

| 问题 | 解决方案 |
|---|---|
| agy 调用会把未公开 TQPC 项目内容发送给外部 Gemini；安全审查认为用户尚未针对该具体外发范围作出明确授权 | 停止调用并请用户明确确认；不得通过缩短命令、间接执行或其他方式绕过 |
| 用户已在后续消息中回复“我明确同意外发给 Gemini” | 授权现已覆盖方法设想、审稿结论、P0/P1/P2 门槛和核心文献清单，仅用于本次 Todo 起草 |

## 资源

- `review.md`
- `RESEARCH_REVIEW.md`
- `TQPC_TOP_VENUE_ASSESSMENT.md`
- `idea-stage/IDEA_REPORT.md`
- `idea-stage/NOVELTY_DOSSIER.md`
- `paper/TQPC_CORE_LITERATURE_MANIFEST.md`

## 2026-09-04：P0 探索性运行与外部审查续作

- 已实现 dependency-free P0：四状态反例、方案 A 输入校验、raw/generic radial/quotient-aware finite witness、固定和随机性质测试。
- 当前探索性结果：17 个测试通过；150 个合法等价和 150 个非退化手性镜像均为零失败；零失败的 95% 单侧上界为 1.9773%；运行约 3 秒，峰值内存约 17.5 MiB。
- 当前候选裁决为 `EXPLORATORY GO`，项目闸门仍为 `BLOCKED`。原因包括输出合同未签字、候选只是有限 pseudometric、generic baseline 太弱、尚无完整独立审查。
- 全局 `~/.codex/AGENTS.md` 已明确授权当前 TQPC 工作区的必要非敏感 payload 外发给 `gemini-3.8-flash-high` 和 `gemini-3.1-pro-high`。
- Claude 不在授权内；本轮只补做双 Gemini 审查，并如实保留三模型审查未完成状态。

### 主代理在外审前确认的薄弱点

- 当前随机生成器固定为四种互不相同的元素，并围绕同一组非退化 offset 抖动；150+150 的零失败不能代表真实晶体分布，且会天然避开同元素多位点与低手性信号。
- `_nearest_vectors_by_species` 排除了与中心相同的元素种类，因此同元素邻域信息被整个丢弃；现有 unique-species fixture 没有暴露这一点。
- `proper_rotation` 只检查行列式约等于 +1，没有检查 `R^T R=I`，API 会把 det=1 的 shear 误叫作旋转。
- 周期像固定 `[-1,1]^3`，只测一个 `SL(3,Z)` 基变换和对角超胞；尚未做 image-range 收敛或一般正行列式整数超胞测试。
- 原始结果中的 `config_path` 指向运行时 `/tmp`，虽然三个输入 hash 可核对，但路径本身不适合作为长期复现入口。
- 因此双 Gemini 外审应重点判断：当前 `EXPLORATORY GO` 是否仍过强、哪些测试必须在下一轮先补、现有有限 witness 是否只是在专门构造的 unique-species chiral family 上自证。

### Gemini 3.1 Pro 外审结果

- 模型身份由 agy 日志解析为 `Gemini 3.1 Pro (High)`；调用退出状态为 0，响应 SHA-256 为 `58aaab06ab062b1a39fbc817f38f2ee77a8d431dbc5137d4a2f146325afed765`。
- Verdict：`DOWNGRADE_TO_INCOMPLETE`。
- 两项 CRITICAL 与主代理自查一致：同种元素邻域被完全过滤；`proper_rotation` 未检查正交性。
- MAJOR：unique-species 随机生成器规避了同元素盲区，使 150+150 零失败接近同分布自测。
- 审稿人核对四状态 TV/JS、validator 拒绝、Clopper–Pearson 上界和原始数字匹配均正确；不存在自归一化或 phantom result。
- 审稿人建议立即修三项：保留同种元素非零邻居、验证 `R^T R=I`、让随机结构包含重复元素；正式 P0 前再加单元素晶型和非对角超胞。

### Gemini 3.8 Flash 外审结果与本地复现

- 模型身份由 agy 日志解析为 `Gemini 3.8 Flash (High)`；调用退出状态为 0，响应 SHA-256 为 `9b49bbf29a1e3b76ec26e1032caf137cee0ebabb88ddb52718f3695c4895c7ed`。
- Verdict 同样为 `DOWNGRADE_TO_INCOMPLETE`。
- Flash 进一步指出有向三重积按“不同元素种类三组合”构造，使单质、二元、三元手性结构都可能没有任何有向特征；还指出固定 `image_range=1` 在强剪切基下破坏 `SL(3,Z)` 等价。
- 主代理已用未修改代码复现：三元 `Li/Co/O/O` 手性 fixture 的 mirror quotient distance=0；两个不同晶格常数的单原子 Li 结构 generic/quotient distance 均为 0；det=1 shear 被 `proper_rotation` 接受；从项目根目录 unittest discovery 因导入路径失败。
- 对 image-range 指控先做了反例核验：`U=((1,n,0),(0,1,0),(0,0,1))` 在 `n<=5` 尚未失败，但 `n=6` 时 generic/quotient 均为 0.75，`n=8` 时均为 1.0；把 image range 提到 3 可修复 n=6/8，但更大 n 仍失败。因此问题真实存在，不能只靠固定常数 3 修补。
- 两个审稿人对已有正确部分也一致：四状态数值、validator 拒绝、1.9773% 计算、结果文件存在及数字匹配均通过；主要问题是覆盖与措辞，不是伪造结果。

### 修订、重跑与第二轮复核

- 先写回归测试并观察到 3 个失败、1 个错误：单元素尺度距离为零、Li/Co/O/O 镜像距离为零、det=1 剪切未被拒绝、随机生成器不接受重复元素模式。
- 修订后先有 21/21 通过；第二轮外审结束后又增加一项裁决回归锁，最终从实验目录和项目根目录运行均为 22/22 通过。有限邻居记录现在保留同元素非零邻居；有向体积允许重复元素但只用可由 `(species, distance)` 唯一排序的三元组；`proper_rotation` 增加 `R^T R=I`；随机生成器轮换四类元素模式。
- 新运行 `p0-20260904-reviewfix01`：150 个合法等价零失败、150 个合成镜像零失败；每个元素模式 37 或 38 例；wall-clock 14.718 秒，peak RSS 19.50 MiB，无 GPU。
- 强剪切 `U=((1,2,0),(0,1,0),(0,0,1))` 在新实现下 generic/quotient-aware 仍均为 1，主动写入结果为 `UNRESOLVED`。这不是需要隐藏的测试失败，而是把最终裁决保持在 `EXPLORATORY INCOMPLETE` 的直接证据。
- 第二轮沿原 conversation 复核，两位审稿人均给出 `ACCEPT_REVISION_AS_INCOMPLETE`，CRITICAL/MAJOR/MINOR 均为无，并要求 P1 继续阻塞。
- 仍不能称为完整独立科研审查：两路都属于 Gemini 家族，Claude 未获持续外发授权，未调用。

## 2026-09-04：正式完成 P0 的续作

- 用户确认应继续完成 P0，而不是把 P0 已发现的问题当作停工理由。
- 当前唯一已复现的核心代码 blocker 是固定周期像范围。拟采用严格有限的枚举：先从任意有限候选集取得第 k 近邻距离上界 `R`；若 `x=(d+n)L` 且 `||x||<=R`，则 `d+n=xL^{-1}`，所以每个整数分量都满足由 `L^{-1}` 列范数给出的有限区间。枚举该区间即可找全半径 `R` 内的周期像。
- 该思路仍需用强剪切、随机 unimodular 矩阵、原点平移、重复元素与一般超胞先写失败测试，再判断数值稳定性和 2 核 4 GB 成本。
- P0 的正式闭环还包括方案 A 输出合同、比 radial 更强的多体 generic baseline、held-out 生成器、实验完整性审计和外部复核；这些都属于 P0，不是额外挡在 P0 前的工作。

### 周期邻居算法的一手资料核对

- pymatgen 官方 `Lattice.get_points_in_sphere` 文档明确采用“用倒易晶格方向确定能包住半径球的最小超胞，再筛出球内点”的路线，而不是固定 `[-1,1]^3`：https://pymatgen.org/pymatgen.core.html#get-points-in-sphere 。这与当前拟采用的逆晶格有限边界在几何上等价。
- ASE 官方 neighbor-list 文档把周期位移写成 `positions[j]-positions[i]+S.dot(cell)`，并公开 `max_nbins` 作为内存上限；其实现还会先做 Minkowski reduction。来源：https://docs.ase-lib.org/ase/neighborlist.html 。
- Fincke–Pohst 1985 的经典短格向量工作说明标准路线是约化后在合适有限盒中枚举满足长度约束的整数向量，DOI `10.1090/S0025-5718-1985-0777278-8`。本 P0 不实现通用格枚举器，但应把“有限盒为什么完整”的数学边界写清并测试。

### 正式 P0 最终发现

- 固定 `image range` 已被“候选第 12 距离上界 + 逆晶格列范数完整有限盒”替换。旧的 `U=((1,2,0),(0,1,0),(0,0,1))` 反例，以及系数 20 和多轴 `SL(3,Z)` 变换现在三种不变量距离均为 0。
- 一般整数超胞已经进入实现、固定回归和随机测试；固定 det=2/3 非对角超胞均保持零距离。
- 新增 generic multibody 强基线。第一轮最终外审发现 unsigned/signed 曾对排序键重复三元组使用不同筛选，虽不推翻数值结果，但不满足公平对照。修复后两者使用同一批三元组，新增测试证明取绝对值后签名完全一致。
- 代码变化使 `confirmatory01` 的 held-out 地位失效，因此没有覆盖它；改用修改后冻结的新 seed `49817263` 完成 `confirmatory02`。
- 最终运行结果：26 项测试通过；150 个合法等价对零失败，三种不变量距离最大值均为 0；150 个镜像对中 generic multibody 最大距离 0、quotient-aware 最小距离 1；单侧 95% 上界 1.9773%。
- 最终资源：2 核、无 GPU，wall-clock 155.468 秒，peak RSS 19.875 MiB。这证明 2 核 4 GB 足够完成 P0，但不提供 P1/P2 的 GPU 预算。
- 双 Gemini 两轮最终复核均为 `Integrity PASS / ACCEPT_P0_GO / P1 MAY_START`。Claude 未授权，明确记为未执行。
- P0 的 strongest allowed claim 是“冻结合成范围内可进入 P1 实证诊断”；有限局部 pseudometric 的完备性、真实晶体总体失败率和 distribution-level 理论结论都仍不受支持。

## 2026-09-05：P1a CPU 交付准备

- 用户只要求当前机器做流程跑通；后续计算由纯 CPU HPC 承担，不能把 GPU 当成必需设备。
- 独立代码目录拟定为 `p1_cpu/`，运行结果统一到同级 `output/`；安装、调用日志不进入研究 task_plan 的错误表。
- 当前 Python 3.10.19 / Linux x86_64，2 CPU；未安装 torch、numpy、scipy、pymatgen。
- MCFlow 论文 arXiv:2602.20210 已读取。尚未核实官方代码和 checkpoint 入口；同名 CVPR 2020 数据插补仓库不相关。正式模型复现必须先解决这一来源问题。
- 官方论文：https://arxiv.org/html/2602.20210v3 。作者论文页：https://sungsoo-ahn.github.io/publications/ 。后续补充来源核验结果。

### 2026-09-05：CPU HPC 条件与模型来源裁决

- 用户提供目标为 RHEL 8.6 / x86_64 / Xeon 6966P-C，192 物理核、6 NUMA 节点、PBS 23.06.06；计算节点无外网。当前任务因此采用可迁移 Python + 离线 wheelhouse，初始 FP32；没有要求 GPU、Slurm 或计算节点在线下载。
- 官方 MCFlow 论文与作者公开入口未找到可用源码/权重。结论是“本次未找到可用入口”，不扩大成“全网没有开源”。用户再次提出该障碍，已解释这阻塞正式基线，不阻塞工程准备；不把独立小模型叫作 MCFlow 复现。
- MatterGen 官方 `generator.py` 的 `target_compositions` 分支要求 CSP 专用训练模型。Flash 提出的“同一常规生成权重直接走 CSP”未通过源码核验，未采用。
- Zatom 官方 commit `0d4676571d9958e1bc072fe57144451474d2e3ac` 的 `tft.py` 训练共享同一模态时间，原生采样同时推进各模态；本次没有落实独立的精确 A 条件边。未下载权重，也未人为冻结后冒称原生能力。
- 独立工程模型使用同一权重、独立 A/X 时间和显式精确 A 条件训练；分步先从独立联合样本取 A、丢弃 X，再用独立结构噪声采样。两个阶段成本均记入，不筛选生成结果，不训练 TQPC。
- MP-20 原始文件固定为 DiffCSP commit `7121d159826efa2ba9500bf299250d96da37f146`。本机每份仅处理 32 个通过条件的样本，分别扫描 train/val/test 的 152/212/194 行，未发生解析或原胞约化错误；完整 CSV 随离线包保留供 HPC 处理。
- 初始共同条件为 N；A 是完整原子类型序列，X 是分数坐标和晶胞。元素词表固定 Z=1..118，不按测试集选词表；模型实际训练元素和归一化来源另行记录。
- 连续分布指标采用平滑有限特征，复用 P0 完整周期邻居枚举；不把离散签名的样本 TV 当作连续分布距离。MMD 允许负的无偏估计，C2ST 用交叉验证；有限特征、弱分类器与极小样本不支持病理或等价结论。
- 离线环境锁定 Python 3.10.21 / torch 2.5.1+cpu / numpy 1.26.4 / scipy 1.14.1 / scikit-learn 1.5.2 / pymatgen 2024.11.13。全依赖已用无网络索引方式安装；ELF 扫描最高要求 glibc 2.27，低于 RHEL8 的 2.28。目标 HPC 仍需现场运行自检。
- 两路 Gemini 用同一请求起草运行说明。已纠正草稿中的“官方一定未开源”“C2ST 50% 等于样本逼真”和“六个独立 PBS 作业”等夸大或不准确表述；请求和结果在 `output/p1_setup/`，没有记成正式科研评审。
- 正式待办：基础模型来源与复现、全量数据跨 ID 近重复审查、HPC 成本实测、独立 pilot 与正式预注册、P1b。工程测试不完成这些研究门槛，也不开放 P2。
