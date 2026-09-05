# P0 表示与评估尺子确认性测试规格

**状态：** `FROZEN FOR CONFIRMATORY RUN`  
**冻结日期：** 2026-09-04  
**合同版本：** `P0-scheme-A-v1`  
**目标机器：** 2 核 CPU、4 GB 内存、无 GPU

## 1. P0 到底要回答什么

P0 不训练生成模型，只检查后面要用的“表示”和“尺子”会不会先把我们骗了。它回答两个问题：

1. 两组数据的单字段边缘分布相同，但字段之间配错时，联合指标能不能报警；
2. 晶体换一种合法写法后，距离能不能保持为 0；面对非退化手性镜像时，有向局部见证能不能保留差异。

通过 P0 只表示可以开始 P1 的实证研究。它不是有限局部签名的数学完备性证明。

## 2. 本轮先冻结什么

正式运行前冻结以下配置，运行后不得为了结果好看而修改：

| 项目 | 冻结值 |
|---|---|
| 随机种子 | `49817263`；镜像流用 `seed+1` |
| 合法等价样本 | 150 |
| 手性镜像样本 | 150 |
| 距离容差 | `1e-12` |
| 镜像检出阈值 | quotient-aware TV `> 0.5` |
| 最近邻数 | 12，加上第 12 名的全部并列项 |
| 坐标/距离键精度 | 小数点后 8 位 |
| 每中心最大枚举像数 | 1,000,000；超过就报 `UNSUPPORTED`/异常 |
| 单侧置信度 | 95% |
| 工程失败率目标 | 2% |
| 元素模式 | `Li/Na/O/F`、`Li/Co/O/O`、`Li/Li/O/O`、`Li/Li/Li/Li` |
| 随机基变换 | 两次有界整数初等行变换，条目绝对值不超过 8 |
| 合同状态 | `docs/OUTPUT_CONTRACT.md` 已冻结为 `P0-scheme-A-v1` |

150 例零失败时，精确 Clopper–Pearson 单侧 95% 失败率上界为：

`1 - 0.05^(1/150) = 1.9773438%`。

这只描述本规格里的生成器和变换混合，不能写成“任意晶体的失败率低于 2%”。

## 3. 固定测试：一项也不能漏

固定测试逐项判定，不能用平均数掩盖失败。

| ID | 测试 | 必须看到的结果 |
|---|---|---|
| F00 | `AT/BO` 对 `AO/BT` 四状态反例 | 两个 marginal TV=0，joint TV=1，joint JS=`log(2)`，validity=100% 对 0% |
| F01 | 全局原点平移 | 三种不变量距离都 `≤1e-12`；raw 通常非零 |
| F02 | 位点重排 | 三种不变量距离都 `≤1e-12` |
| F03 | 30° proper rotation | 三种不变量距离都 `≤1e-12` |
| F04 | 普通 `SL(3,Z)` 原胞基变换 | 三种不变量距离都 `≤1e-12` |
| F05 | 强剪切和多轴 `SL(3,Z)`，含旧失败例与系数 20 的变换 | 三种不变量距离都 `≤1e-12` |
| F06 | `2×1×1`、`2×2×1` 对角超胞 | 三种不变量距离都 `≤1e-12` |
| F07 | 非对角、行列式为 2 或 3 的一般整数超胞 | 三种不变量距离都 `≤1e-12` |
| F08 | 非退化手性 fixture 与镜像 | generic radial 和 generic multibody `≤1e-12`；quotient-aware `>0.5` |
| F09 | 第 12 邻居有并列项，再交换位点顺序 | 不变量距离 `≤1e-12` |
| F10 | occupancy=0.5 | 抛 `RepresentationError` |
| F11 | occupancy=0 | 抛 `RepresentationError` |
| F12 | vacancy/empty 标签 | 抛 `RepresentationError` |
| F13 | 周期重合记录 | 抛 `RepresentationError` |
| F14 | 奇异或左手晶胞 | 抛 `RepresentationError` |
| F15 | 行列式为 1 的非正交剪切冒充旋转 | 拒绝，原因包含 `orthogonal` |
| F16 | 单原子 Li 立方晶格常数 3 对 4 | generic multibody 和 quotient-aware 都 `>0.5` |
| F17 | Li/Co/O/O 手性结构与镜像 | generic multibody `≤1e-12`；quotient-aware `>0.5` |
| F18 | 将周期像预算故意压到不足 | 明确抛出包含 `image budget` 的异常，不返回截断距离 |

这里的“三种不变量距离”指 generic radial、generic multibody 和 quotient-aware。raw 只是负面对照，不纳入等价通过条件。

## 4. 随机合法等价测试

用冻结 seed 生成 150 个四位点晶体。每四例至少一例把坐标放在周期边界附近，四种元素模式轮换。合法变换按七类循环：

1. 原点平移；
2. 位点重排；
3. proper rotation；
4. 随机有界 `SL(3,Z)` 基变换；
5. 固定强剪切 `SL(3,Z)`；
6. 非对角的一般超胞；
7. 对角超胞。

每一对的 generic radial、generic multibody 和 quotient-aware 距离都必须 `≤1e-12`。程序要报告每类变换的数量、最大距离、失败数和至多 10 个失败样例。

## 5. 随机手性镜像测试

用 `seed+1` 独立生成 150 个非退化手性 fixture，继续轮换四种元素模式。每一对原结构和镜像必须同时满足：

- generic multibody 距离 `≤1e-12`，证明这个强基线确实对反射不敏感；
- quotient-aware 距离 `>0.5`，证明有向体积符号在同一局部信息上带来方向信号。

程序要报告 quotient 失败数、generic multibody 非零数、最小 quotient 距离、最大 generic multibody 距离和失败率上界。

如果三重积接近零或无法规范排序，结果可能是不确定，而不是镜像等价。本轮生成器应避免这种退化；未来真实数据遇到时必须单列，不能偷偷计为成功。

## 6. 周期枚举为什么算完整

固定 `image range` 曾在合法的强基变换下漏邻居，因此本轮禁用它。现在的规则是：

1. 扩大一个临时整数盒，直到获得第 12 个候选距离上界 `R`；
2. 用逆晶格推导一个必定包住半径 `R` 球的有限整数盒；
3. 完整枚举该盒，再按真实欧氏距离过滤。

对行向量约定 `x=(d+n)L`，有 `d+n=xL⁻¹`，所以当 `||x||₂≤R` 时：

`|d_i+n_i| ≤ R ||col_i(L⁻¹)||₂`。

这给出了每个整数平移分量的完备有限界。实现仍受百万像资源上限约束；超过上限时，正确结果是拒绝计算，而不是假装枚举完整。

## 7. 成本怎么公平比较

四种对照在同一个 Python 进程、同一批固定 pair、同一线程上运行：

- raw array；
- generic radial；
- generic multibody；
- quotient-aware。

每种方法先预热一次，再把整组 pair 连跑 7 次，报告中位 wall-clock。还必须记录：

- 整轮 P0 wall-clock；
- peak RSS；
- CPU 数与 GPU 是否使用；
- Python 版本；
- 配置、metric 代码和 runner 的 SHA-256；
- 精确运行命令、run ID 和退出状态。

raw 很快并不表示它正确；quotient-aware 能检出镜像时，也必须同时报告与 generic multibody 的成本差。

## 8. 自动裁决

### P0 GO

满足以下全部条件：

- F00–F18 全部通过；
- 150 个随机合法等价对零失败；
- 150 个随机镜像对中，generic multibody 全部保持反射不变，quotient-aware 全部越过 0.5；
- 旧的固定周期像强基变换反例和扩展组全部解决；
- 输出合同和确认性配置确实在运行前冻结；
- 资源超限路径明确失败，没有静默截断。

结论只能写成“P0 GO，P1 MAY START”。

### P0 DOWNGRADE

候选的等价性和镜像测试都通过，但同信息量的 generic multibody 也稳定越过镜像阈值。这意味着不能把效果归因于有向商空间见证，只能把它当普通几何诊断。P1 可以研究降级后的问题，但论文主张必须同步收缩。

### P0 NO-GO

除上述明确的 DOWNGRADE 情况外，任何硬门槛失败都判 NO-GO，P1 保持阻塞。尤其不能把异常、资源超限、非法输入拒绝或随机失败从分母中删掉。

## 9. 运行顺序

```bash
python3 -m unittest discover -s experiments/p0_representation/tests -v

python3 experiments/p0_representation/run_p0.py \
  --config experiments/p0_representation/config.json \
  --output-dir results/<run-id> \
  --run-id <run-id>
```

顺序固定为：先跑单元与回归测试，再运行一次冻结的确认性配置，再做完整性审计和外部复核。若确认性运行出现科学失败，该 seed 已经被看过；修复后必须冻结新的确认性配置，不能把同一轮改名重跑。

## 10. 审查和最终放行

运行器给出的 verdict 是自动技术裁决。正式归档前还要核对原始 `metrics.json`、报告、代码 hash、测试日志和命令是否一致，并检查是否存在假分组、结果泄漏、失败样本被过滤或报告数字抄错。

按当前授权，科研复核分别交给 `gemini-3.8-flash-high` 和 `gemini-3.1-pro-high`，请求与必要上下文保持一致。`claude-opus-4-6-thinking` 不在持续外发授权内，本轮必须明确记为未执行，不能换模型冒充。

## 11. 仍然存在的研究边界

- 12 邻居局部签名可能遇到长程同构或 homometric 反例；
- 高对称结构的并列邻居和三元组合可能显著增加成本；
- 极端病态晶胞可能触发资源上限；
- 同元素、等距离且无法规范排序的三元组可能丢失手性信号；
- 方案 A 主动拒绝偏占位和显式 vacancy，不能把这写成已支持。
