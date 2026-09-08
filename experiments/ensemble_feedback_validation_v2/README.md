# 集合反馈构型生成：可复现机制验证 v2

这里检验一个具体问题：在相同构型查询次数下，用整组结构的观测偏差来指导新构型提议，能否比传统采样与重加权更有效。它是重新实现的小体系实验，与旧试运行并列保留。

算法取得整数原子计数、一个集合平均观测、观测容差和构型的物理先验分数。算法提议结构时不能读取完整枚举表或评价真值。所有方法都给整组结构拟合权重，不要求单个构型等于实验平均值。观测容差用于缩放软误差项，不是硬性保证。

比较五种方法：均匀候选后重加权；用集合目标自适应调节的交换 MH；相同目标的成组交换 MH；反馈引导的贪心交换；反馈引导的贪心成组交换。MH 是 Metropolis–Hastings 接受规则。所有方法最终使用同一个集合权重优化器。最后两种是本次待测原型，不被宣称为神经生成器或新颖性已经成立的算法。

每次提议都扣除一次预算，即使重复或被拒绝也计费。访问相同结构多次只在池中保留一份。另记录权重反复拟合等实际耗时，因此等查询次数不被当成等运行时间。

正式实验包含六个情景：二维 4×4、三维 2×3×3 周期体系，不同整数成分、相互作用与观测容差。每种方法使用 20 个随机种子，在 128、512、2048 次查询处记录结果。预设情景、种子和方法没有按结果筛选。

主要看三件事：完整状态分布与参照相差多少、相关统计类别分布相差多少、没有提供给算法的四体方环统计预测得怎样。后两者可检查是否只把一个平均值凑对。类别分组不是物理相或能垒盆地，结构条目数量不叫模式数量。参照是给定先验和带容差观测下的精确最优分布；原始热力学真值另行记录。

运行（推荐使用独立 Python 环境）：

```bash
python -m pip install -r requirements.txt
python -m unittest -v test_benchmark.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python benchmark.py --output results/my_run --seeds 20 --seed-start 82000 --budgets 128 512 2048
python analyze.py results/my_run
python verify_results.py results/my_run
```

输出目录必须不存在，以免覆盖已有运行。测试环境为 Python 3.11.15、NumPy 2.4.6、SciPy 1.17.1，CPU 单线程计算。

- [实验规格](PROTOCOL.md)：目标、方法、预算和预定分析。
- [结果解读](RESULTS.md)：本次正式实验的实际结论。
- `results/confirmatory/raw.csv`：每情景、方法、种子、预算的原始结果。
- `results/confirmatory/pools.npz`：结构的整数位编码与权重，足以还原每个输出池。
- `results/confirmatory/references.json`：体系、生成观测的物理参数与精确参照。
- `results/confirmatory/summary.csv`、`analysis.json`：汇总与配对差异。
- `results/confirmatory/config.json`：冻结配置和代码散列。

结构编码的第 i 位为 1 表示 A，为 0 表示 B；位点顺序是 `numpy.ravel_multi_index` 对应的周期格点顺序。各组成分别评价，不能把不同组成混合后声称满足同一组成条件。

该实验用于判断下一步是否值得打磨提议机制，不证明实际电解质收益、完整连续成分范围建模、超过 JANUS 或算法的新颖性。说明文档由两个获授权 Gemini 模型协助起草，再按代码校正；科研结论来自本地运行。脱敏文档调用记录见 `documentation_trace.tar.gz`。
