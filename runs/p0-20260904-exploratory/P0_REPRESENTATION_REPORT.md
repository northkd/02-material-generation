# P0 Representation Report — Exploratory Run

- Run ID: `p0-20260904-exploratory`
- Status: **EXPLORATORY GO**
- Project gate: **BLOCKED**
- Wall-clock: 3.074 s
- Peak RSS: 17.50 MiB
- Config SHA-256: `b639795fedf3aa6ab99c0a21e1bb178d03cd1e9bbdf6096b2d3b1199ff63bcc1`
- Metric code SHA-256: `595b2972ffe57bc921461592decabe47ca8403c154791929e3d450a4ea336358`
- Runner SHA-256: `6738e58a25de3f4f0d588a1c7dc436ec8bd92e17fcb41aa59770cdeb951f401e`

> 这不是正式 P0 放行。它只说明首个有限 witness 在已冻结的小型反例上存活。输出合同、完整商空间定义、强 generic invariant 基线和独立复核仍未完成。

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

## 随机性质测试

- Seed：`20260904`。
- 合法等价：150 例，失败 0 例；95% 单侧失败率上界为 1.9773%。
- 非退化手性镜像：150 例，quotient witness 失败 0 例；95% 单侧失败率上界为 1.9773%。
- 上界只针对这里写死的生成器与变换分布，不代表任意晶体的普适错误率。

## 同一工作负载的运行成本

| Metric | 7 对 fixture 的中位耗时 |
|---|---:|
| raw | 0.365 ms |
| generic | 46.194 ms |
| quotient_aware | 47.580 ms |

## 裁决与剩余 blocker

候选尺子裁决：**EXPLORATORY GO**。项目门槛仍为 **BLOCKED**，因此本结果不能解锁 P1。

- OUTPUT_CONTRACT.md 尚未签字
- 当前只是有限局部 pseudometric，不是 characteristic quotient metric
- 目前只比较了一个简单的 generic radial baseline
- P0 预注册尚未完成独立复核

## 反主张

本轮没有证明该局部签名完备、characteristic、对任意超胞/基变换稳定，也没有证明 standard-Borel、RCD 或 distribution-level projectivity。nearest-neighbour 并列、有限 image range、低手性信号和同元素重复环境仍可能构成反例。
