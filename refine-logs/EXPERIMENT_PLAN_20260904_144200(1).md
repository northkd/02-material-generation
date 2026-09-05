# P0 Experiment Plan

**Problem**：晶体的不同数组写法会不会让 direct/staged 一致性指标误报，简单不变量又会不会漏掉镜像或联合耦合错误。  
**Method Thesis**：先用四状态联合反例和有限 proper-isometry-aware 周期签名，验证“尺子”能否同时满足合法等价稳定、方向敏感和非法表示拒绝。  
**Date**：2026-09-04  
**Status**：Exploratory；不是正式预注册。

## Claim Map

| Claim | Why It Matters | Minimum Convincing Evidence | Linked Blocks |
|---|---|---|---|
| C1：单字段边缘不能替代联合分布审计 | TQPC 的最小逻辑前提 | 四状态中边缘 TV=0，但 joint TV=1、JS=`log(2)`，且 validity 反转 | B1 |
| C2：候选有限 witness 能处理首批晶体表示等价，同时保留非退化手性 | 否则 quotient 路线没有可执行尺子 | 6 个固定合法等价逐例为零；镜像被检出；非法方案 A 输入被拒绝；随机压力测试达到工程门槛 | B2–B4 |
| Anti-claim：raw 或简单 generic radial 已足够 | 若成立就不该继续 quotient-specific 叙事 | 同一 fixture、同一容差与成本比较；raw 误判合法写法，generic radial 对镜像失明 | B3 |

## Paper Storyline

- 主文若未来成立，必须证明：真实强 generic invariant 不能在同预算下完成相同任务；本轮远未覆盖。
- 附录可保留：固定表示 adversary、数值容差、失败 fixture 和资源曲线。
- 本轮主动删掉：模型训练、真实数据集、characteristic kernel 证明、standard-Borel/RCD 和 P2 算法收益。

## Experiment Blocks

### B1：四状态精确反例

- Claim tested：C1。
- Dataset / task：四个离散状态的精确概率分布。
- Compared systems：单字段边缘 TV、joint TV、JS、validity。
- Success criterion：边缘 TV=0，joint TV=1，JS=`log(2)`，validity 为 1 vs 0。
- Failure interpretation：基础分布指标实现错误，停止 P0。
- Priority：MUST-RUN。

### B2：合法等价和非法输入

- Claim tested：C2 的基本正确性。
- Dataset / task：手工 chiral cell、最近邻并列 cell；origin、permutation、proper rotation、`SL(3,Z)` basis、conventional、supercell；occupancy/vacancy/duplicate/singular adversary。
- Metrics：generic 与 quotient 距离；validator verdict。
- Success criterion：固定合法变换逐个不超过 `1e-12`；非法输入逐个拒绝。
- Failure interpretation：candidate NO-GO；不能用随机总体通过率抵消。
- Priority：MUST-RUN。

### B3：必要性与成本否决基线

- Claim tested：Anti-claim。
- Compared systems：raw、generic radial、quotient-aware finite witness。
- Success criterion：raw 至少在 origin/permutation 上暴露误判；generic 保持合法等价但对非退化手性镜像失明；quotient 检出镜像；同时报告 wall-clock。
- Failure interpretation：generic 同样有效则 DOWNGRADE；quotient 也失明则 NO-GO。
- Priority：MUST-RUN。

### B4：随机性质测试

- Claim tested：固定 fixture 之外的初步稳定性。
- Setup：seed=`20260904`；合法等价 150，非退化镜像 150；目标失败率 2%，95% 单侧上界。
- Success criterion：两组均零失败时上界 1.9773%。
- Failure interpretation：保存最小失败样本；不能删失败后重算。
- Priority：MUST-RUN，但仅属探索性证据。

### B5：下一轮反例扩展

- Claim tested：局部 witness 是否被 homometric、同元素多位点、一般超胞或低手性信号击穿。
- Success criterion：尚未定义；必须在正式 P0 前由独立复核冻结。
- Priority：NICE-TO-HAVE for this run，MUST-RUN for formal P0。

## Run Order and Milestones

| Milestone | Goal | Runs | Decision Gate | Cost | Risk |
|---|---|---|---|---|---|
| M0 | TDD 验证基本公式与输入合同 | unit tests | 任何固定测试失败即停 | 秒级 CPU | 测试和实现同源 |
| M1 | 固定 fixture | B1–B3 | 全部逐例通过 | 秒级 CPU、<100 MiB 预期 | finite witness 过拟合 fixture |
| M2 | 随机性质 | B4 | 150+150；报告置信上界 | 预计数秒 CPU | 生成器覆盖窄 |
| M3 | 资源与报告 | benchmark + report | 保存配置、hash、RSS、wall-clock | 秒级 CPU | FUSE 写入丢失 |
| M4 | 正式 P0 准备 | B5 + independent review | 新 seed/held-out generator 冻结 | 待评估 | 当前不能解锁 P1 |

## Compute and Data Budget

- GPU-hours：0。
- CPU：单进程；2 核机器上不做并行穷举。
- 内存：局部 fixture 流式处理，不缓存大距离矩阵；预期峰值远低于 4 GB，以实测为准。
- 数据：全部合成小样本，无真实材料数据和人工标注。
- Biggest bottleneck：数学覆盖，而不是算力。

## Risks and Mitigations

- 局部签名不完备：正式 P0 加入 homometric 和同元素多位点杀伤例。
- 最近邻并列：保留全部并列向量，并测高对称 fixture；监控组合爆炸。
- FUSE 持久化：暂存到本地，精确 `rclone copyto`，远端回读 `cmp`/SHA，再延迟复查挂载。
- 探索数据污染预注册：正式运行换未见 seed/生成器并重新做 timestamped review。

## Final Checklist

- [x] 主导 claim 和 anti-claim 已写清。
- [x] fixed fixture 不允许用平均通过率替代。
- [x] generic baseline 和资源成本已纳入。
- [x] nice-to-have 与正式 P0 必跑项已分开。
- [ ] 输出合同和独立审查尚未通过。
- [ ] 强 generic invariant 与更广商空间反例尚未加入。
