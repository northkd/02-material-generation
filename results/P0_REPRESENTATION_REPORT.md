# P0 Representation Report — Exploratory Run

- Run ID: `p0-20260904-reviewfix01`
- Status: **EXPLORATORY INCOMPLETE**
- Project gate: **BLOCKED**
- Wall-clock: 14.718 s
- Peak RSS: 19.50 MiB
- Config SHA-256: `f3bb02bb494d1cf7d92317df7d0c3636d8c6830d28cd076e2600291dc55b49a4`
- Metric code SHA-256: `9b4fb35604ac46b8950b489d49cef04b2930584d343556ff41f71d75ba785555`
- Runner SHA-256: `1fe5070ab3668e0234de06f9bd025ba8cca9e8ad287334184b602a3bbb7db590`

> 这不是正式 P0 放行。外审发现的同元素邻域、手性三重积和 SO(3) 校验问题已修复，但固定周期像枚举仍有已复现反例，所以当前状态明确降为 INCOMPLETE。

## 四状态精确反例

| 指标 | 结果 | 预期 |
|---|---:|---:|
| prototype marginal TV | 0 | 0 |
| environment marginal TV | 0 | 0 |
| joint TV | 1 | 1 |
| joint JS | 0.69314718056 | log(2) |
| direct validity | 100.0% | 100% |
| staged validity | 0.0% | 0% |

## 固定合法等价 fixture

| Fixture | Raw | Generic radial | Quotient-aware finite witness | Quotient pass |
|---|---:|---:|---:|---|
| origin_shift | 1.31134 | 0 | 0 | PASS |
| atom_permutation | 2.1296 | 0 | 0 | PASS |
| proper_rotation | 3.373 | 0 | 0 | PASS |
| primitive_basis_SL3Z | 9.22525 | 0 | 0 | PASS |
| conventional_2x1x1 | 6.01489 | 0 | 0 | PASS |
| supercell_2x2x1 | 9.68625 | 0 | 0 | PASS |

## 镜像与非法表示

非退化手性 fixture 的镜像距离：raw=1.57645，generic=0，quotient-aware=1。普通径向 witness 对镜像失明；有向三重积 witness 检出镜像。

| 非法输入 | 处理 | 原因 |
|---|---|---|
| split_occupancy | REJECT | scheme A requires one-hot occupancy exactly equal to one |
| empty_site | REJECT | scheme A requires one-hot occupancy exactly equal to one |
| vacancy_label | REJECT | vacancy/empty labels are not physical species in scheme A |
| duplicate_records | REJECT | duplicate/coincident site records are forbidden |
| singular_lattice | REJECT | lattice must lie in GL+(3,R) above the determinant floor |
| left_handed_lattice | REJECT | lattice must lie in GL+(3,R) above the determinant floor |

## 外审回归反例

- det=1 非正交剪切：已拒绝；原因：`rotation must be orthogonal (R^T R = I)`。
- 单元素 Li 晶格常数 3 vs 4：generic=1，quotient-aware=1。
- 重复元素 Li/Co/O/O 的手性镜像：generic=0，quotient-aware=1。

## 随机性质测试

- Seed：`20260904`。
- 合法等价：150 例，失败 0 例；95% 单侧失败率上界为 1.9773%。
- 非退化手性镜像：150 例，quotient witness 失败 0 例；95% 单侧失败率上界为 1.9773%。
- 元素模式覆盖 Li/Na/O/F、Li/Co/O/O、Li/Li/O/O 和 Li/Li/Li/Li；统计仍只适用于这一个合成生成器。
- 上界只针对这里写死的生成器与变换分布，不代表任意晶体的普适错误率。

## 同一工作负载的运行成本

| Metric | 7 对 fixture 的中位耗时 |
|---|---:|
| raw | 0.308 ms |
| generic | 164.873 ms |
| quotient_aware | 254.301 ms |

## 已复现但未解决的反例

对 `U=((1, 2, 0), (0, 1, 0), (0, 0, 1))` 的强剪切 `SL(3,Z)` 基变换，generic=1，quotient-aware=1，当前为 **UNRESOLVED**。这说明固定 image range 不是一般的周期邻居算法。

## 裁决与剩余 blocker

候选尺子裁决：**EXPLORATORY INCOMPLETE**。项目门槛仍为 **BLOCKED**，因此本结果不能解锁 P1。

- OUTPUT_CONTRACT.md 尚未签字
- 当前只是有限局部 pseudometric，不是 characteristic quotient metric
- 固定周期像枚举在强 SL(3,Z) 基变换反例上仍失败
- 目前只比较了一个较弱的 generic radial baseline
- 本轮只有同一 Gemini 模型家族的双审查，未完成完整跨模型独立复核

## 反主张

本轮没有证明该局部签名完备、characteristic、对任意超胞/基变换稳定，也没有证明 standard-Borel、RCD 或 distribution-level projectivity。同元素信息和重复元素手性覆盖已有回归测试，但有限 image range、长程同构、homometric 结构和低手性信号仍可能构成反例。
