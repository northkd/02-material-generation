# 当前实验进度与证据

截至 2026-09-08，本轮目录整理未新增实验，也未改写 v2 原始代码或结果。

**已有工作。** [v2 验证](../experiments/ensemble_feedback_validation_v2/README.md) 完成 6 个情景×5 种方法×20 个种子，共 600 次运行，在 128、512、2048 次构型查询处记录 1800 条结果。包括二维4×4、三维2×3×3周期体系、两种整数成分比例、不同作用和观测容差。原始池、权重、配置、完整性检查与代码均保留。

所有方法使用同一个有限池集合权重目标。传统对手也根据集合平均目标调整采样；中间、重复和拒绝提议都计入预算。完整枚举参照只交评估器，未输入的四体方环统计用于独立评价。

以下为 2048 次查询时，六个情景等权平均；误差均越低越好。

| 方法 | 输入均值误差 | 全状态 TV | 相关类别 JS | 独立四体误差 |
|---|---:|---:|---:|---:|
| 均匀候选＋重加权 | 0.00979 | 0.87697 | 0.05331 | 0.01393 |
| 自适应交换 MH＋重加权 | 0.00613 | 0.75882 | 0.00819 | 0.01451 |
| 反馈贪心交换＋重加权 | 0.00351 | 0.72615 | 0.01539 | 0.02297 |
| 自适应成组 MH＋重加权 | 0.00716 | 0.80270 | 0.00941 | 0.00999 |
| 反馈贪心成组＋重加权 | 0.00661 | 0.80833 | 0.01679 | 0.00999 |

反馈交换相对自适应交换：输入误差降低约42.7%，TV降低约4.3%，独立四体误差增加约58.3%。成组反馈没有稳定胜过对应的自适应成组方法。不同指标和情景存在取舍；不能只选择有利指标，也不能把原型的不足推广为整个研究问题无效。

**这些结果支持什么。** 简单反馈可以改善输入拟合，并改变结构池的覆盖；但目前没有证明它更可靠地恢复缺失的微观结构分布。误差变化可能涉及提议规则、有限池选择和权重处理的共同作用，尚未将全部误差唯一归因于贪心。

**仍缺什么。** 具有明确目标和概率语义的下一版提议机制；与最近传统/学习采样方法的机制区别；适应与输出权重的正确性论证；真实材料家族、实际观测与独立物理验证。当前没有神经生成器训练成果、实际电解质收益或新颖性结论。

v2 的主要参照是给定先验与带容差目标下的全空间最优分布。它与生成模拟观测的原始热力学分布有区别，两者在结果文件中分别记录。观测容差是软惩罚尺度，不是已完成全面噪声鲁棒性验证。不同组成是分开测试的，不能写成已实现连续成分区间反演。

较高的微观 TV 表明当前有限池并未恢复整个状态空间。相关类别 JS 较低也不代表找全物理相或能垒盆地。原始统计类别只是确定的相关函数分组。

证据入口：

- [完整结果解读](../experiments/ensemble_feedback_validation_v2/RESULTS.md)
- [原始 CSV](../experiments/ensemble_feedback_validation_v2/results/confirmatory/raw.csv)
- [逐情景统计](../experiments/ensemble_feedback_validation_v2/results/confirmatory/summary.csv)
- [配对差异与区间](../experiments/ensemble_feedback_validation_v2/results/confirmatory/analysis.json)
- [原始结构池与权重](../experiments/ensemble_feedback_validation_v2/results/confirmatory/pools.npz)
- [配置](../experiments/ensemble_feedback_validation_v2/results/confirmatory/config.json)与[参照定义](../experiments/ensemble_feedback_validation_v2/results/confirmatory/references.json)
- [完整性检查](../experiments/ensemble_feedback_validation_v2/results/confirmatory/verification.json)

早期 [toy_ensemble_feedback](../experiments/toy_ensemble_feedback/README.md) 仅为概念试运行，保留以便开发追溯。下一步讨论以当前科学问题与 v2 证据为基础。
