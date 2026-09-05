# P0 实验完整性审计

**日期：** 2026-09-04  
**最终有效运行：** `p0-20260904-confirmatory02`  
**审查方式：** 两个 Gemini 模型用同一请求独立只读审查；第二轮沿原会话核对修复  
**总体结论：** `PASS`

## 1. 为什么最终运行编号是 02

`confirmatory01` 本身通过，但第一轮外审指出一个公平性问题：unsigned 强基线曾保留排序键重复的三元组，signed witness 会跳过，所以两者不严格是“只差体积符号”。这个问题没有被藏起来。

实现随后统一了两种模式的三元组筛选规则，并新增回归测试。代码改变后，旧 seed 已经被看过，不能继续冒充 held-out；因此冻结新 seed `49817263`，只执行一次 `confirmatory02`。旧目录保留作为审查链的一部分，但不再用于最终 P0 主张。

## 2. A–F 完整性检查

### A. 参考答案来源：PASS

- 四状态预期来自直接可算的离散分布恒等式，见 `experiments/p0_representation/p0metrics.py:47`。
- 合法等价的零距离预期来自显式构造的平移、排列、proper rotation、整数基变换和超胞，见 `experiments/p0_representation/run_p0.py:116`。
- 镜像预期来自绝对三重积与有向三重积在反射下的不同行为，见 `experiments/p0_representation/p0metrics.py:441`。
- 没有模型训练或模型输出，因此不存在用模型输出制造“真值”的循环评估。

评估类型为 `synthetic_proxy`：它是合成压力测试，不是真实材料数据库效果评估。

### B. 分数归一化：PASS

- 分布只按自身总质量变成概率分布，见 `p0metrics.py:54`；没有用被测结果的最大值、最小值或均值缩放分数。
- TV、JS、容差 `1e-12` 和镜像阈值 `0.5` 都以原始值保存。
- 大量 0 和 1 来自离散签名支持集完全相同或完全不相交，不是事后归一化。

### C. 文件、数字与来源：PASS

- 原始结果：`results/p0-20260904-confirmatory02/metrics.json`。
- 人类可读报告：`results/p0-20260904-confirmatory02/P0_REPRESENTATION_REPORT.md`。
- 报告中的 seed、150+150 样本、零失败、1.9773% 单侧上界、155.468 秒和 19.875 MiB 均与 JSON 一致。
- 重新计算的三项输入哈希与 JSON 一致：
  - config：`79aa10a2446095875c4bbb515c05f6cc9cadb585f6ce53acaa7380bb8335ef47`
  - metric：`f3c9208acfabb36d40decc7b02796b84ab5507c546a21a63d8279d13305c5f89`
  - runner：`1332ac4824a009a731fe398d4ee247c83ae616000062dd72c5daf3eb60c21549`

### D. 死代码与实际调用：PASS

- raw、generic radial、generic multibody 和 quotient-aware 都进入固定比较与 benchmark；三种不变量距离都进入 150 个合法对和 150 个镜像对。
- 自适应周期枚举是三种不变量距离的共同底层路径。
- 一般超胞进入固定、随机和单元测试。
- 资源超限路径由 `test_enumeration_budget_fails_loudly_instead_of_returning_a_distance` 主动触发。
- 非零失败时使用的 Wilson 上界没有在本次零失败主运行中触发，但有独立单元测试。

### E. 证据范围：PASS

- 26 项单元/回归测试通过。
- 固定报告含 10 个合法表示变换、6 类非法输入、手性、单元素尺度、重复元素和旧强基变换扩展。
- 随机部分只有一个正式 seed，150 个合法对和 150 个镜像对，覆盖四种元素模式及七类变换。
- 报告已明确：该范围不足以证明任意晶体上的完整性或 characteristic 性。因此有限证据与有限主张相匹配。

### F. 评估类型：synthetic_proxy

本轮没有数据集真值、人类评价或真实模型输出。它用可控的合成晶体和解析等价关系测试指标实现，所以最贴切的分类是合成代理压力测试。

## 3. 技术审计

- **周期枚举：PASS。** 在行向量约定下，`x=(d+n)L`，所以 `d+n=xL⁻¹`。逆晶格的列范数给出每个整数平移分量的完整有限界；矩阵方向正确。
- **bootstrap：PASS。** 临时盒内已找到的第 12 个候选给出真实第 12 近邻的上界，完整盒只会找到更近的点，不会漏掉半径内的点。
- **超胞：PASS。** `supercell_general` 生成 `det(H)` 个陪集偏移并用 `(f+n)H⁻¹` 转换坐标，末尾再拒绝周期重合。
- **公平基线：PASS（第二轮修复后）。** unsigned 和 signed 现在跳过同一批无法规范排序的三元组；新增测试验证把 signed 体积取绝对值后与 unsigned 签名完全一致。
- **随机变换：PASS。** `SL(3,Z)` 从单位阵做整数初等行加法并检查行列式；一般超胞是行列式 2 或 3 的整数上三角族。
- **裁决：PASS。** 硬门槛失败走 NO-GO；强基线同样稳定完成镜像目标才走 DOWNGRADE；只有基线保持反射不变且 signed witness 通过时走 GO。
- **资源：PASS。** P0 在 2 核、4 GB 机器上实测 155.468 秒、峰值 19.875 MiB、无 GPU。这个数字不外推到 P1/P2。

## 4. 结果到主张

| 主张 | 审计结论 |
|---|---|
| 四状态联合指标能检出边缘指标漏掉的构造性耦合错误 | supported |
| 三种不变量距离在冻结的合法变换 fixture/生成器上稳定 | supported within frozen scope |
| signed witness 在冻结的非退化手性样本上检出镜像，而同信息量 unsigned 基线保持失明 | supported within frozen scope |
| 方案 A 可以进入 P1 做真实模型诊断 | supported |
| 该有限签名是完整或 characteristic 的晶体商空间 metric | unsupported; prohibited |
| 对任意真实晶体的错误率低于 2% | unsupported; prohibited |

## 5. 外部审查结论

- `Gemini 3.8 Flash (High)`：Round 2 为 `Integrity PASS / ACCEPT_P0_GO / MAY_START`。
- `Gemini 3.1 Pro (High)`：Round 2 为 `Integrity PASS / ACCEPT_P0_GO / MAY_START`。
- 两者都明确写明，没有发现会阻止 P0 放行的问题。
- `claude-opus-4-6-thinking` 不在当前持续外发授权内，未调用；本报告不冒充三模型审查。

## 6. 最终裁决

**P0 GO。P1 MAY START。**

这个 GO 只放行 P1 的准备、基线复现和真实模型诊断，不是理论完备性证明。百万周期像上限、偏占位/vacancy 不支持、手性退化和长程 homometric 结构仍是必须保留的限制。
