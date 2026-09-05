# 进度日志

## 会话：2026-09-03

### 阶段 1：结构设计
- **状态：** complete
- 执行的操作：
  - 审计现有研究产物、P0/P1/P2 闸门和顶会证据要求。
  - 向用户提出三种组织形式，用户批准“双层结构”。
  - 用户补充硬性文风要求：让 agy 用人话写。
- 创建/修改的文件：
  - `task_plan.md`
  - `findings.md`
  - `progress.md`

### 阶段 2：agy 文本起草
- **状态：** complete
- 执行的操作：
  - 已确认 agy 1.1.24 的非交互调用参数及历史成功模型。
  - 已生成完整写作请求：`.aris/traces/agy-writing/2026-09-03_run01/research-to-submission-todo.request.md`。
  - 尝试调用 agy，但外部发送授权范围被安全审查判定不够明确；未向 Gemini 发送内容。
  - 用户随后明确同意将指定未公开项目内容外发给 Gemini；准备在该范围内重新调用。
  - 已调用 `gemini-3.7-flash-high`，agy 正常返回完整 Markdown 初稿，退出状态为 0。
  - 已记录外部 conversation ID 和调用元数据；原始请求保存在 `.aris/traces/agy-writing/2026-09-03_run01/`。
- 创建/修改的文件：
  - 待保存 agy 请求与回复 trace。

### 阶段 3：主代理审校与最终文档
- **状态：** complete
- 执行的操作：
  - 删除 agy 擅自给出的固定 NFE、每条件样本量、seed 数、数据集/backbone 选择和绝对检出率。
  - 按 `RESEARCH_REVIEW.md` 重写当前状态、P0/P1/P2 闸门和 wrong-agreement 判据。
  - 已生成并审校 `RESEARCH_TO_SUBMISSION_TODO.md`。

### 阶段 4：验证与交付
- **状态：** complete
- 执行的操作：
  - 已检查任务覆盖、内部一致性、占位符和本地链接。
  - 已向用户交付总 Todo；后续 P0 进展在 2026-09-04 条目继续维护。

## 测试结果

| 测试 | 输入 | 预期结果 | 实际结果 | 状态 |
|---|---|---|---|---|
| 结构覆盖检查 | 已批准设计 | 覆盖文献、实验、写作、投稿和失败分支 | 已覆盖并交付 | pass |

## 错误日志

| 时间戳 | 错误 | 尝试次数 | 解决方案 |
|---|---|---:|---|
| 2026-09-03 | 全目录读取在当前文件系统上较慢 | 1 | 改用精确路径和分段读取 |
| 2026-09-03 | agy 外部调用因未公开项目内容外发授权不够明确而被拒绝 | 1 | 停止重试，等待用户明确批准向外部 Gemini 发送指定内容 |

## 五问重启检查

| 问题 | 答案 |
|---|---|
| 我在哪里？ | P0 已完成；P1 CPU 工程流程已跑通，正式基线与 P1b 仍待验证 |
| 我要去哪里？ | 在 CPU HPC 自检并探测成本，同时落实可复现的原生双路径基础模型 |
| 目标是什么？ | 生成项目专用、证据驱动、能执行的总 Todo |
| 我学到了什么？ | 见 `findings.md` |
| 我做了什么？ | 见上方记录 |

## 会话：2026-09-04（P0 外部审查续作）

### 阶段 5：补做权限中断的 P0 审查
- **状态：** complete
- 已完成：
  - 恢复 P0 探索性规格、结果、代码和测试上下文。
  - 确认全局持续授权只覆盖两个 Gemini 模型，不覆盖 Claude。
  - 确认本轮只补做双 Gemini 同题审查，不把它冒充完整三模型审查。
- 本阶段后来已完成双 Gemini 审查、trace 保存、修订、重跑和可靠持久化；下面保留当时的过程记录。

### 外部调用状态

- `gemini-3.1-pro-high`：complete，exit 0；verdict=`DOWNGRADE_TO_INCOMPLETE`。
- `gemini-3.8-flash-high`：complete，exit 0；verdict=`DOWNGRADE_TO_INCOMPLETE`。
- 已确认 Pro 指出的两个关键代码缺口都能从本地实现直接复现；等待 Flash 后统一裁决和按 TDD 修复。

### 双审稿结果裁决

- 两路 Gemini 均要求把 `EXPLORATORY GO` 降为 `INCOMPLETE`，结论一致。
- 本地最小反例已复现三元手性失明、单元素退化、非正交 det=1 矩阵误收、根目录测试导入失败和强 `SL(3,Z)` 基变换误判。
- 下一步：先写失败回归测试，再修同元素邻居/有向三重积、SO(3) 校验和根目录运行；image-range 改为显式已知 blocker，不在本轮用任意固定常数伪修复。

### 修订与测试

- 回归测试先跑红：3 failures + 1 error，与外审问题逐项对应。
- 已修复同元素邻居、有向体积的重复元素排序、SO(3) 正交性、随机元素模式、配置传递和根目录导入。
- 修订后实验目录与项目根目录 discovery 最终均为 22/22 通过，其中新增一项锁定强基变换反例必须产生 `INCOMPLETE / BLOCKED` 裁决。
- 新完整运行 `p0-20260904-reviewfix01` 成功：150+150 零失败，四类元素模式均覆盖；wall-clock 14.718 秒，peak RSS 19.50 MiB。
- 已把 `U=((1,2,0),(0,1,0),(0,0,1))` 的 generic=1、quotient-aware=1 明确写成 `UNRESOLVED`；裁决为 `EXPLORATORY INCOMPLETE / BLOCKED`。

### 第二轮外审

- `Gemini 3.1 Pro (High)`：`ACCEPT_REVISION_AS_INCOMPLETE`，exit 0。
- `Gemini 3.8 Flash (High)`：`ACCEPT_REVISION_AS_INCOMPLETE`，exit 0。
- 两者均确认直接代码缺陷已修复，同时明确 P1 继续阻塞。
- 请求、两轮响应和脱敏运行元数据已暂存在 `.aris/traces/agy-p0-review/2026-09-04_run02/`；原始 agy 日志含本机账户/后端噪声，只留在 `/tmp`，不直接归档。

### 当前待办

- 已逐个将 22 个暂存文件写入精确 Quark 后端路径；写前确认 12 个既有目标与挂载原件一致，10 个新目标不存在。
- 已从远端重新下载 22 个文件，全部与本机暂存副本 `cmp` 一致；挂载视图也全部可读且一致。
- 最终挂载路径延迟复查仍为 22/22 文件一致；直接从挂载路径运行 22 项测试全部通过。
- 又从挂载代码完成一次 150+150 全量终验；除 wall-clock、RSS、benchmark 和 run ID 这些运行时字段外，config、fixed、random、known limitations、verdict 和 provenance hash 均与保存运行一致，裁决仍为 `EXPLORATORY INCOMPLETE / BLOCKED`。

### 文件系统错误与处理

- 沙箱内首次 rclone 只读回下载因本机 WebDAV `127.0.0.1:5244` socket 权限失败。
- 随后按审批规则使用 escalated rclone 和精确目标重试成功，没有使用通配符或递归写入，也没有覆盖并发修改。

## 会话：2026-09-04（正式完成 P0）

### 阶段 6：技术闭环

- **状态：** complete
- 已恢复计划、P0 代码、测试、审查结论和 Quark 持久化状态。
- 已建立本机非 FUSE 暂存目录 `/tmp/tqpc-p0-final-hefKrz/stage/`，后续先在暂存副本测试与修改。
- 已选定自适应有限周期枚举的候选算法；下一步先补失败回归，再实现并做资源压力测试。
- 已先加入强 `SL(3,Z)`、非对角一般超胞、generic multibody 和新 verdict 回归；未修改实现时测试按预期因缺少新 API/旧 limitation key 报 2 个 error，证明回归先于实现生效。
- 已实现自适应完整周期枚举、一般超胞和 generic multibody；强剪切与非对角超胞回归通过。
- 已冻结 `docs/OUTPUT_CONTRACT.md` 与正式 `docs/P0_TEST_SPEC.md`；文档初稿按要求分别调用两个 Gemini，并在本地去除过度主张后定稿。
- 第一次确认运行 `p0-20260904-confirmatory01` 为 150+150 零失败、`P0 GO`。第一轮外审总体接受，但 Pro 指出 unsigned/signed 三元组筛选不完全一致。
- 已接受该意见，统一三元组筛选并增加公平基线全等测试。因为代码改变，第一轮确认结果保留但不再作为最终证据。
- 修改后冻结新 seed `49817263`；26 项测试全通过；唯一一次新确认运行 `p0-20260904-confirmatory02` 为 150+150 零失败，wall-clock 155.468 秒，peak RSS 19.875 MiB，自动裁决 `P0 GO / P1 MAY START`。
- 本地完整性断言通过；两个 Gemini 沿原会话第二轮核对新代码、测试、seed、结果和 hash，均给出 `Integrity PASS / ACCEPT_P0_GO / MAY_START`，并明确没有 P0 blocker。
- 已生成 `audits/p0-20260904-confirmatory02/EXPERIMENT_AUDIT.{md,json}` 与 `P0_EXTERNAL_REVIEW.md`。Claude 不在授权范围内，未调用。
- Quark 终验完成：29 个首轮交付文件已精确写入后端；28 个受清单约束的文件从远端重新下载后全部通过 SHA-256 与 `cmp`；清单文件本身也一致。
- 延迟后挂载路径再次通过全清单核对；直接从 `/home/ubuntu/quark/work/phd/self-study/2-材料生成` 运行 26 项测试，26/26 通过。
- **当前状态：** 正式 P0 全部完成，裁决 `P0 GO / P1 MAY START`。

## 会话：2026-09-05（P1 CPU 工程交付）

- 用户要求当前服务器仅跑通流程，后续上传至 RHEL 8.6、192 物理核、6 个 NUMA 节点的离线 PBS HPC；代码与结果分别放在 `p1_cpu/`、`output/`。
- MCFlow 论文与作者入口已核验，本次未找到可用官方源码/权重。MatterGen 和 Zatom 也没有通过本任务所需的同权重原生双路径能力核验；不把独立实现写成官方复现。
- 已实现 `independent_shared_flow_engineering_v1`：独立原子/结构时间、精确原子条件训练、同权重直接与分步采样。分步路径丢弃第一阶段结构，重新抽取结构噪声；成本计入两个阶段，所有生成样本保留。
- MP-20 原始数据固定到 DiffCSP commit `7121d159826efa2ba9500bf299250d96da37f146`，保留官方拆分。每个拆分只处理 32 个合格样本；完整 CSV 已随包准备，跨 ID 物理近重复审查尚未完成。
- 最终回归 14/14 通过。合成测试训练 12 步、三档 NFE、每路径 12 个样本，共 72 个 CIF，精确条件保持率全部为 100%；墙钟 5.150 秒，峰值内存 371.117 MiB。
- 真实子集训练 12 步，耗时 1.677 秒、269.387 MiB；重新加载权重后，用 N=4、每路径 3 个样本跑三档 NFE，共 18 个 CIF，条件保持率均为 100%，耗时 2.501 秒、317.352 MiB。它们只验证流程，不支持研究结论。
- 两进程各一线程的独立训练/采样完成。PBS 脚本语法、提交预演与本地作业入口模拟通过；未连接或提交用户的 HPC。6×32 配置和 100/10000 步配置均为待实测预算。
- 可迁移 Python 3.10.21、torch 2.5.1+cpu 与完整离线依赖安装通过；ELF 扫描最高 glibc 要求为 2.27。候选包已在全新目录重新离线安装，并从无关工作目录成功加载权重、采样和正确定位 `output/`。
- 两个获授权的 Gemini 模型分别参与检索与中文说明起草；文档请求明确写有“请用人话写”。源码、能力与数字经本地复核，调用记录位于 `output/p1_setup/discovery/` 和 `documentation/`，没有被称为正式科研审计。
- 最终离线包为 359,472,568 字节，SHA-256 为 `35fbbded363b0af5f9e516b7b6f864a5c03338a3042be551b746774ed2347af4`，含 627 个清单内文件及清单本身。新会话中已从 Quark 回下载，包 SHA-256 和全部 627 个内容校验一致。
- 交付完整性记录另见 `output/p1_setup/DELIVERY_VERIFICATION.json`；工程验证入口为同目录 `VALIDATION_REPORT.md`。正式 P1b 未完成，P2 未开放。

### 本轮文件交付的运行记录

- 先前 Quark 回读返回 `ExceedMaxConcurrency: 429 Too Many Requests`，暂停密集请求后，续作中的单连接回下载成功。它属于文件服务问题，未写进研究 task_plan 的错误表。
- 续作时先前 `/tmp` 暂存目录已不可见；没有推断原因，也没有重造实验结果。使用已记录的压缩包 SHA-256 恢复原交付物，完整性核验通过后继续补齐精确文件路径。
