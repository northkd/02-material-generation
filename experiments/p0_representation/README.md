# TQPC P0 representation audit

这是一个只依赖 Python 标准库的 P0。它不训练模型，只验证方案 A 的输入边界、四状态联合分布反例，以及晶体局部诊断对合法表示变换和手性镜像的反应。

当前冻结合同为 `P0-scheme-A-v1`。最终确认性运行 `p0-20260904-confirmatory02` 的裁决是 **`P0 GO / P1 MAY START`**：26 项单元与回归测试通过；150 个 held-out 合法等价对和 150 个手性镜像对均为零失败；旧的强 `SL(3,Z)` 反例已由自适应完备半径盒枚举解决。双 Gemini 两轮独立复核也接受该裁决。

运行测试：

```bash
python3 -m unittest discover -s experiments/p0_representation/tests -v
```

运行冻结配置：

```bash
python3 experiments/p0_representation/run_p0.py \
  --config experiments/p0_representation/config.json \
  --output-dir results/<run-id> \
  --run-id <run-id>
```

主要文件：

- `docs/OUTPUT_CONTRACT.md`：合法输入、等价关系和错误处理；
- `docs/P0_TEST_SPEC.md`：确认性测试、阈值和裁决规则；
- `p0metrics.py`：raw、generic radial、generic multibody 和 quotient-aware finite witness；
- `run_p0.py`：固定测试、随机性质测试、统计上界、成本和自动裁决；
- `results/p0-20260904-confirmatory02/`：最终冻结运行的原始 JSON 与报告；`confirmatory01` 因首轮审查后收紧公平基线而被替代，保留但不作最终证据。

这里的三个不变量距离都是有限局部 pseudometric，不是完整或 characteristic 的晶体商空间 metric。结果只覆盖冻结 fixture、合成生成器和百万周期像资源上限；出现 `UNSUPPORTED` 不能当作通过。
