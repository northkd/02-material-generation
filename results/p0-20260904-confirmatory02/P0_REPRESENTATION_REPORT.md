# P0 Representation Report — Confirmatory Run

- Run ID: `p0-20260904-confirmatory02`
- Status: **P0 GO**
- Project gate: **P1 MAY START**
- Wall-clock: 155.468 s
- Peak RSS: 19.88 MiB
- Config SHA-256: `79aa10a2446095875c4bbb515c05f6cc9cadb585f6ce53acaa7380bb8335ef47`
- Metric code SHA-256: `f3c9208acfabb36d40decc7b02796b84ab5507c546a21a63d8279d13305c5f89`
- Runner SHA-256: `1332ac4824a009a731fe398d4ee247c83ae616000062dd72c5daf3eb60c21549`

> 结论只覆盖冻结的方案 A、固定反例和合成生成器。P0 放行表示可以开始 P1，不等于已经证明局部签名完备。

## 四状态精确反例

| 指标 | 结果 | 预期 |
|---|---:|---:|
| prototype marginal TV | 0 | 0 |
| environment marginal TV | 0 | 0 |
| joint TV | 1 | 1 |
| joint JS | 0.69314718056 | log(2) |

## 固定合法等价 fixture

| Fixture | Raw | Generic radial | Generic multibody | Quotient-aware | Pass |
|---|---:|---:|---:|---:|---|
| origin_shift | 1.31134 | 0 | 0 | 0 | PASS |
| atom_permutation | 2.1296 | 0 | 0 | 0 | PASS |
| proper_rotation | 3.373 | 0 | 0 | 0 | PASS |
| primitive_basis_SL3Z | 9.22525 | 0 | 0 | 0 | PASS |
| strong_shear_SL3Z | 100.773 | 0 | 0 | 0 | PASS |
| multi_axis_SL3Z | 21.7707 | 0 | 0 | 0 | PASS |
| conventional_2x1x1 | 6.01489 | 0 | 0 | 0 | PASS |
| supercell_2x2x1 | 9.68625 | 0 | 0 | 0 | PASS |
| general_supercell_det2 | 10.841 | 0 | 0 | 0 | PASS |
| general_supercell_det3 | 14.7325 | 0 | 0 | 0 | PASS |

## 镜像、非法表示与回归

固定手性镜像：generic radial=0，generic multibody=0，quotient-aware=1。

| 非法输入 | 处理 | 原因 |
|---|---|---|
| split_occupancy | REJECT | scheme A requires one-hot occupancy exactly equal to one |
| empty_site | REJECT | scheme A requires one-hot occupancy exactly equal to one |
| vacancy_label | REJECT | vacancy/empty labels are not physical species in scheme A |
| duplicate_records | REJECT | duplicate/coincident site records are forbidden |
| singular_lattice | REJECT | lattice must lie in GL+(3,R) above the determinant floor |
| left_handed_lattice | REJECT | lattice must lie in GL+(3,R) above the determinant floor |

- det=1 非正交剪切：已拒绝。
- 单元素尺度反例：generic multibody=1，quotient-aware=1。
- Li/Co/O/O 镜像：generic multibody=0，quotient-aware=1。

## Held-out 随机性质测试

- Seed：`49817263`；本次配置标记为 `confirmatory`。
- 合法等价：150 例，失败 0 例；95% 单侧失败率上界 1.9773%。
- 手性镜像：150 例，quotient 失败 0 例，generic multibody 误报 0 例；失败率上界 1.9773%。
- 旧强基变换反例及扩展组：**RESOLVED**（4 个固定变换）。
- 这个统计只适用于冻结的合成生成器和变换混合，不代表任意晶体的普适错误率。

## 同一工作负载的运行成本

| Metric | 固定比较组中位耗时 | 对数 |
|---|---:|---:|
| raw | 0.411 ms | 11 |
| generic_radial | 1479.762 ms | 11 |
| generic_multibody | 1978.454 ms | 11 |
| quotient_aware | 1721.310 ms | 11 |

## 裁决和边界

P0 裁决：**P0 GO**；下一步：**P1 MAY START**。

只放行 P1 的实证研究；不把有限局部 pseudometric 宣称为完整或 characteristic 的商空间 metric。

仍未主张：签名完备或 characteristic；任意晶体上的普适保证；standard-Borel、RCD 或 distribution-level projectivity。枚举超过资源上限时必须返回 `UNSUPPORTED`/异常，不能伪造一个距离。
