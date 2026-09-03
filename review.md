# 核验后的总判断

这轮检索改变了 TQPC 的定位。最关键的新边界是：AISTATS 2025 已经直接研究“多个掩码条件分布是否来自同一联合分布”，提出了 **path consistency**，并进一步用 autoregressive consistency 与 swap consistency 刻画更强的联合相容性；GMM 也已提出 marginalization self-consistency。因此，**“direct/staged 一致性”作为一般概率原则已经不是新思想**。([Proceedings of Machine Learning Research][1])

TQPC 目前只能保留为一个更窄的候选：

> 在带元素标记、部分占位、周期性、晶胞/超胞等价和手性选择的晶体商空间上，定义合法的 partial observation、条件核投影关系及其可计算训练估计，并证明这种机制修复了现有晶体 arbitrary-mask 模型中实际存在且有害的路径差异。

这仍然只是**待验证命题**。Prompt 本身也要求把资料视为重要但未必完整的证据，不能把未经核验的机制或实验预期写成事实。

当前状态应调整为：

```text
generic path consistency as novelty:
    rejected

crystal-specific TQPC theory:
    blocked

TQPC-W practical estimator:
    active feasibility study

TQPC as first-paper main contribution:
    conditional GO, pending pathology pilot
```

---

# 1. TQPC 及其他保留组件的机制账本

| 组件                          | 相关先例                                                                                                                       | 先例未解决的问题，以及它为何是真问题                                                                                                                         | 我们保留的新机制                                                                                 | 决定性实验                                                                                                    | 在完整算法中的角色                                   |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| **共享 arbitrary-mask 生成主干**  | OneFlowSBI 用一个 mask-aware flow 支持任意条件查询；MCFlow 在晶体中支持原子类型—结构 any-to-any。([arXiv][2])                                       | 这些工作说明“一个模型处理多种掩码”不是新贡献。真正未确定的是：有限网络、有限 mask 覆盖和有限数值积分后，不同 mask 的终端条件核是否仍来自同一联合分布。这个问题只有在差异影响条件满足或结构质量时才有研究价值。                             | 不新增主干；从已有 joint/masked backbone 中选择一个，作为零假设模型。                                           | 在高精度求解器下比较 direct/staged；若路径差异接近统计等价，TQPC 直接 `NO-GO`。                                                    | **已有基础设施和最强基线**，不列为贡献。                      |
| **TQPC：条件核投影一致性**           | AISTATS 2025 已提出 path consistency；GMM 已提出 marginalization self-consistency。([Proceedings of Machine Learning Research][1]) | 现有一般理论没有直接解决晶胞基、超胞、置换、元素标记、部分占位和手性下的 observation/restriction 是否良定义。但“领域更复杂”本身不构成创新，必须证明普通向量级 path consistency 会把表示差异误判为分布差异，或者无法约束派生字段的逆像。 | 在晶体物理商空间上定义归一化端点条件核；只比较合法嵌套路径；用商空间不变量见证函数构造 TQPC-W。                                      | 对比：普通 mask dropout、一般 path-consistency 正则、显式 joint model、TQPC-W。只有 TQPC-W 独立改善 held-out masks，才支持晶体特定机制。 | **首篇唯一候选算法假设**；目前 `blocked/active`，不是已成立贡献。 |
| **typed semantic graph**    | OneFlowSBI、Simformer 一类方法把坐标或 token 按 mask 划分；CrystalReasoner 使用配位和键长分布作为中间物理信息，但明确指出这些信息不保证最终结构遵守。([arXiv][2])            | RDF、配位、密度等由结构确定。若把它们和坐标作为互相独立的输出 token，模型可能生成“坐标对应六配位、描述符却写四配位”的状态。该差异是真问题，因为模型可以在字段级指标上得高分，但不存在对应的物理材料。                                   | 将字段划分为 primitive、deterministic-derived、noisy-observation；派生字段作为输出时重新计算，作为条件时定义结构逆像或容差似然。 | 比较独立 descriptor token 与 typed graph；测量 descriptor—structure 自洽率、条件命中率和字段反转性能。                            | **语义正确性基础**，不是主要算法创新。                       |
| **晶体商空间 observation layer** | PDD 对周期点集的单胞/母题选择及刚体等距具有不变性，并在一般位置条件下具有 generic completeness；但其基本理论对象是周期点集。([arXiv][3])                                    | 同一晶体可由 primitive cell、conventional cell 或超胞表示。若 loss 直接比较原子数组，不同表示会被误判为不同分布；反过来，仅用距离又会把对映体视为相同。带元素、分数占位和手性的完整不变量仍未由现有 PDD 结果直接给出。          | 用带元素权重的无限周期测度定义物理状态，以 proper isometry 取商；只允许在商空间上良定义的字段进入 TQPC。                          | 对基变换、原点、置换、旋转、超胞和镜像做单独压力测试；并比较 raw-array consistency 与 quotient-aware consistency。                       | **TQPC 的数学前提和当前核心 blocker**。                |
| **有限离散约束编译器**               | DynaCrys 已在空间群、Wyckoff 行、元素和合法容量之间进行耦合，并采用 legality-constrained decoding。([arXiv][4])                                      | 请求级 required/allowed/forbidden、计数、容量和 Wyckoff 重数可能逻辑冲突。如果不预检查，就会把确定的 UNSAT 错报为模型采样失败。这个问题真实，但主要是正确性和失败归因问题。                                | 只编译可由 SAT/MILP/有限枚举证明的离散约束；连续几何条件不宣称可证明不可行。                                              | 与穷举小系统比对证书；任何错误 UNSAT 证书都构成否决。                                                                           | **硬正确性护栏**，不是首要贡献。                          |
| **一个简单局域派生条件**              | LEGO-xtal 明确面向指定局域环境生成；CrystalReasoner 使用局域配位及键长分布作为物理先验。([arXiv][5])                                                      | 完全删去局域条件会让 MVE 退化为普通 composition-to-structure；一次加入 RDF、SRO、键角和多体相关又无法归因。真实缺口不是“局域条件从未做过”，而是派生条件如何在任意字段接口中与最终结构严格自洽。                        | 仅保留“碱金属中心、物种分辨的平滑近邻距离直方图”，从输出结构确定性计算。                                                    | required elements + 直方图 → composition + structure；与无局域条件、硬配位数和生成后 rejection 比较。                          | **科学任务压力源**，不是独立新颖性。                        |
| **采样预算控制器**                 | TDS 使用 SMC 对扩散模型做条件采样，并通过粒子数体现计算—统计权衡；标准自适应 tempering 依据 ESS 选择桥接步长。([arXiv][6])                                           | 如果一种方法用了更多 NFE、粒子或外部描述符调用，成功率提升可能只是计算量提升。失败类型也可能只是数值误差或粒子退化，而非模型支持不足。                                                                      | 统一预算单位、数值误差诊断、ESS 规则、proposal 切换和停止状态。                                                   | 同 backbone、相同 wall-clock/NFE/validator 成本下比较直接采样、重启和 SMC。                                                | **公平评价与运行时协议**，不是模型贡献。                      |
| **多轴失败状态**                  | Prompt 已要求区分冲突、OOD、采样失败和物理验证，而不是静默忽略条件。                                                                                    | 逻辑不可行、模型低支持、OOD、数值失败和热力学不稳定可以同时发生；互斥三分类会产生错误解释。                                                                                            | constraint、support、sampling、physics 四个独立状态轴。                                             | 构造每种状态及其组合；测量混淆率和校准。                                                                                     | **输出协议**，不是算法创新。                            |

## 账本得出的结论

TQPC 只有一个可能形成新机制的部分：

$$
\boxed{
\text{晶体商空间上的 typed conditional-kernel projectivity}
}
$$

但它必须同时击败两个更简单的解释：

1. 普通 path-consistency 正则已经足够；
2. 一个真正的 joint model 或更准确的 ODE 求解器已经没有路径问题。

只要任一解释成立，TQPC 就不应作为论文主贡献。

---

# 2. 一个具体、有害但不指向特定论文模型的反例

首先需要纠正命题：

> 目前没有文献证据证明 OneFlowSBI、MCFlow 或某个已发表 arbitrary-mask 晶体模型必然产生显著路径差异。

可以证明的是：

> arbitrary-mask 参数共享和逐 mask 训练，**本身不保证**有限模型得到的条件核彼此相容。

下面给出一个晶体语义反例。

固定组成条件 \(C\)，例如某个含 Li 的组成。完整结构空间只包含四个候选：

| 状态         | 原型 \(P\) | Li 局域环境 \(D\) | 外部验证 |
| ---------- | -------- | ------------- | ---- |
| \(x_{AT}\) | 原型 A     | 四面体 T         | 有效   |
| \(x_{BO}\) | 原型 B     | 八面体 O         | 有效   |
| \(x_{AO}\) | 原型 A     | 八面体 O         | 无效   |
| \(x_{BT}\) | 原型 B     | 四面体 T         | 无效   |

这里“无效”可以被理解为：局域环境和原型的几何自由度不相容。它是一个人为构造的小型状态空间，不声称对应某个具体真实化合物。

真实数据分布及 direct 核为

$$
\mu(\cdot\mid C)
=
Q_{\theta,\{C\}}
=
\frac12\delta_{x_{AT}}
+
\frac12\delta_{x_{BO}}.
\tag{1}
$$

先生成原型的边缘分布是

$$
Q_{\theta,\{C\}}(P=A)
=
Q_{\theta,\{C\}}(P=B)
=
\frac12.
$$

但另两个 mask 条件核由于有限容量、mask 训练不平衡或近似误差，可能为

$$
Q_{\theta,\{C,P=A\}}
=
\delta_{x_{AO}},
$$

$$
Q_{\theta,\{C,P=B\}}
=
\delta_{x_{BT}}.
\tag{2}
$$

于是 staged 路径

$$
C
\rightarrow P
\rightarrow \text{完整结构}
$$

产生

$$
Q_{\theta}^{\mathrm{stage}}(\cdot\mid C)
=
\frac12\delta_{x_{AO}}
+
\frac12\delta_{x_{BT}}.
\tag{3}
$$

### 这个反例的关键性质

direct 和 staged 的所有单字段边缘都相同：

$$
P(A)=P(B)=\frac12,
$$

$$
D(T)=D(O)=\frac12,
$$

组成 \(C\) 也完全相同。

因此只测量：

* 组成；
* 原型分布；
* 配位分布；
* 各字段边缘；

会认为两个系统完全一致。

但它们在联合耦合上具有不相交的支持：

$$
\operatorname{TV}
\left(
Q^{\mathrm{direct}},
Q^{\mathrm{stage}}
\right)=1,
$$

$$
\operatorname{JS}
\left(
Q^{\mathrm{direct}},
Q^{\mathrm{stage}}
\right)=\log 2.
$$

而且：

$$
\mathrm{Validity}_{\mathrm{direct}}=100\%,
\qquad
\mathrm{Validity}_{\mathrm{stage}}=0\%.
$$

这证明了两个事实：

1. 逐字段正确不意味着联合条件正确；
2. mask 条件核可以各自归一化、锁定已知字段，却不来自同一个联合分布。

但它**没有证明** OneFlowSBI 实际出现这一问题，也没有证明标准训练在总体最优点会产生它。

## OneFlowSBI 类模型是否天然没有问题？

OneFlowSBI 把模型描述为一个联合 flow，并用 mask 固定已观测坐标、只运输未观测坐标；其附录证明的是：对一个给定 mask，所定义的条件概率流满足相应连续性方程并保持质量。([arXiv][2])

在以下理想条件下：

* 无限数据；
* 足够模型容量；
* 每种 mask 都得到正确监督；
* 每个 mask 的 flow 精确达到真实条件终点；
* ODE 精确积分；

则

$$
Q_{\theta,M}
=
\mu(\cdot\mid T_M=o_M)
$$

对所有 \(M\) 成立，projectivity 由条件期望的塔式性质自动成立。此时 TQPC 完全冗余。

OneFlowSBI 的 mask 是网络输入，因此有限模型实际上实现的是一族 mask-dependent vector fields。论文证明了固定 mask 的概率流有效性，但本次逐节核验没有找到不同 mask 之间的 direct/staged 终端分布审计。论文实验主要评价条件推断性能、噪声、缺失率以及求解配置，而不是跨 mask 的投影相容性。([arXiv][2])

因此 TQPC 的必要性必须采用如下 kill switch：

$$
\boxed{
\text{若强 joint/masked 基线在高精度求解下没有有害路径差异，则 TQPC 主张终止。}
}
$$

它不能以“理论上可能不一致”作为立项依据。

---

# 3. \(Q_{\theta,M}\) 究竟是什么？

建议固定为第一种与第二种的结合，但严格排除第三种：

> \(Q_{\theta,M}\) 是一个**归一化的模型端点条件概率核**，设计目标是近似某个共同数据联合分布的正则条件概率；它不是中间 proposal kernel。

## 3.1 模型级端点核

设 \(\mathcal X\) 是完整晶体物理状态空间，\(\mathcal O_M\) 是 mask \(M\) 对应的合法部分观测空间。定义：

$$
Q_{\theta,M}:
\mathcal O_M
\times
\mathscr B(\mathcal X)
\rightarrow [0,1].
$$

对每个观测 \(o_M\)，它满足：

$$
Q_{\theta,M}(o_M,\mathcal X)=1,
$$

以及已知字段锁定：

$$
Q_{\theta,M}
\left(
o_M,
F_M(o_M)
\right)=1,
\tag{4}
$$

其中

$$
F_M(o_M)
=
\{x\in\mathcal X:T_M(x)=o_M\}
$$

是观测纤维。

它的目标是近似

$$
\mu_M(dx\mid o_M)
=
\mu(dx\mid T_M=o_M),
\tag{5}
$$

但**不预设**所有 \(Q_{\theta,M}\) 已经是某个显式 \(p_\theta(x)\) 的精确条件分布。

这正是 TQPC 可能有意义的区域：

$$
Q_{\theta,M}
\approx \mu_M,
\qquad
\text{但不同 }M\text{ 的近似误差未必相容。}
$$

## 3.2 求解器实际产生的核

有限 ODE 步数、离散采样器或其他数值算法产生：

$$
\widehat Q_{\theta,M}^{K,\mathcal A},
$$

其中 \(K\) 是 NFE 或时间步数，\(\mathcal A\) 是求解算法。

必须分解：

$$
\underbrace{
D(Q_{\theta,M},Q_{\theta,N}^{\mathrm{stage}})
}_{\text{模型级路径差异}}
$$

和

$$
\underbrace{
D(\widehat Q_{\theta,M}^{K},Q_{\theta,M})
}_{\text{数值求解误差}}.
$$

若提高 NFE 后 direct/staged 差异消失，问题属于求解器，不属于 TQPC 模型机制。

## 3.3 proposal kernel

SMC、MCMC 或 bridge 内部使用的 proposal 写成：

$$
R_{\phi,t}(x,dx').
$$

它只需要：

* 支持目标分布的重要区域；
* 权重或接受率可正确修正；
* 满足相应绝对连续条件。

proposal 没有理由满足 TQPC。将式（1）施加于 proposal 会错误限制合法的有偏提议。

所以必须明确：

$$
\boxed{
\text{TQPC 只约束归一化端点目标核，不约束 transient proposal。}
}
$$

## 3.4 精确投影关系

对 \(M\subset N\)，先从 \(Q_{\theta,M}\) 中抽取将新增观测字段 \(N\setminus M\) 的分布：

$$
\Gamma_{\theta,M\rightarrow N}
(o_M,do_N)
=
(T_N)_\#
Q_{\theta,M}(o_M,dx).
\tag{6}
$$

它只能落在

$$
\rho_{N\rightarrow M}(o_N)=o_M
$$

的观测上。

staged 端点核为

$$
Q_{\theta,M\rightarrow N}^{\mathrm{stage}}
(o_M,A)
=
\int_{\mathcal O_N}
Q_{\theta,N}(o_N,A)\,
\Gamma_{\theta,M\rightarrow N}
(o_M,do_N).
\tag{7}
$$

理想的 TQPC 条件是：

$$
Q_{\theta,M}(o_M,A)
=
Q_{\theta,M\rightarrow N}^{\mathrm{stage}}
(o_M,A)
\tag{8}
$$

对所有合法 \(M\subset N\)、可测集合 \(A\) 和模型支持内的 \(o_M\) 成立。

若存在显式规范化联合分布 \(p_\theta(x)\)，并且 \(Q_{\theta,M}\) 都是它的精确正则条件分布，则式（8）自动成立。因此：

> TQPC 只适用于“共享参数但未由单一联合密度结构性保证相容”的条件核族。

---

# 4. 晶体 partial-observation space、restriction map 与等价关系

以下是首版 MVE 可以采用的正式定义。它只覆盖有序晶体和静态平均占位无序。

## 4.1 原始表示空间

设有限元素词表为 \(\mathcal E\)。一个晶格基为

$$
L\in GL^+(3,\mathbb R).
$$

分数坐标位于三维环面：

$$
f_i\in\mathbb T^3
=
\mathbb R^3/\mathbb Z^3.
$$

每个位点的平均占位标记为

$$
\omega_i
=
(\omega_{i,e})_{e\in\mathcal E}
\in
\Delta_{\le 1}^{|\mathcal E|},
$$

其中

$$
\omega_{i,e}\ge 0,
\qquad
\sum_e\omega_{i,e}\le1,
$$

剩余质量表示空位：

$$
\omega_{i,\square}
=
1-\sum_e\omega_{i,e}.
$$

用无序有限测度而非原子列表表示一个 cell motif：

$$
\eta
=
\sum_{i=1}^{n}
\delta_{f_i}\otimes\omega_i.
$$

因此原始空间为

$$
\widetilde{\mathcal X}
=
\bigsqcup_{n\ge1}
\left\{
(L,\eta)
\right\}.
\tag{9}
$$

使用测度而不是有序数组，已经消除了原子列表排列顺序。

## 4.2 无限周期带标记测度

对每种元素 \(e\)，定义无限周期测度：

$$
\Xi_{\tilde x}^{e}
=
\sum_{z\in\mathbb Z^3}
\sum_{i=1}^{n}
\omega_{i,e}\,
\delta_{L(f_i+z)}.
\tag{10}
$$

完整状态为向量值周期测度：

$$
\Xi_{\tilde x}
=
\left(
\Xi_{\tilde x}^{e}
\right)_{e\in\mathcal E\cup\{\square\}}.
$$

有序晶体是 \(\omega_i\) 为 one-hot 的特例；静态平均占位无序允许非 one-hot 标记。

## 4.3 等价关系

为保留手性，使用 proper Euclidean group：

$$
SE(3)
=
SO(3)\ltimes\mathbb R^3.
$$

定义

$$
\tilde x\sim_{+}\tilde x'
$$

当且仅当存在 \(R\in SO(3)\)、\(t\in\mathbb R^3\)，使得对所有元素 \(e\)：

$$
\Xi_{\tilde x'}^{e}
=
(R,t)_\#
\Xi_{\tilde x}^{e}.
\tag{11}
$$

物理晶体空间为

$$
\mathcal X
=
\widetilde{\mathcal X}/\sim_+.
\tag{12}
$$

这个定义分别处理了：

### 晶胞基变换

对

$$
U\in GL(3,\mathbb Z),
$$

变换

$$
L'=LU,
\qquad
f_i'=U^{-1}f_i\pmod 1
$$

不改变无限周期测度，因此属于同一等价类。

### 原点和平移

对物理平移 \(t\)，令

$$
f_i'=f_i+L^{-1}t\pmod1.
$$

它只改变原点，不改变商空间状态。

### 原子置换

\(\eta\) 是无序测度，重排索引 \(i\) 不改变它。

### 元素标记

元素标记必须逐元素保留：

$$
\Xi^e\not\leftrightarrow\Xi^{e'}
\quad (e\ne e').
$$

不允许通过交换 Li 和 Na 等元素使结构等价。

### 分数占位

分数占位是标记权重，不被展开为某个唯一微观构型。两个结构只有在全部元素权重测度一致时才等价。

### 可变原子数

原始位点数 \(n\) 位于不交并空间中。不同 \(n\) 可以表示：

* 真正不同结构；
* 同一结构的不同超胞；
* 同位置的重复/拆分记录。

是否等价由式（11）的无限测度决定，而不是由 \(n\) 决定。

### 超胞展开

设整数矩阵 \(H\) 满足

$$
\det H\ne0.
$$

新晶胞为

$$
L'=LH.
$$

展开后的分数坐标可写为

$$
f_{i,r}'
=
H^{-1}(f_i+r)\pmod1,
\qquad
r\in\mathbb Z^3/H\mathbb Z^3.
\tag{13}
$$

尽管 motif 位点数扩大了 \(|\det H|\) 倍，无限周期测度不变，因此 primitive cell 和合法超胞属于同一物理状态。

### 手性

因为式（11）只允许

$$
R\in SO(3),
$$

镜像反射不被视为等价，对映晶体可以区分。

如果某个任务不关心手性，必须显式改为

$$
R\in O(3).
$$

仅使用成对距离的 PDD 对完整等距群不变，因此单独使用 PDD 会把镜像结构合并；若保留手性，还需要有向三体积、手性标签或其他 pseudoscalar witness。PDD 现有结果支持单胞/母题不变性，但不直接证明带元素、占位权重和手性扩展的完全性。([arXiv][3])

## 4.4 合法字段映射

每个字段 \(j\) 必须是商空间上的可测映射：

$$
T_j:
\mathcal X\rightarrow\mathcal O_j.
\tag{14}
$$

例如：

* 元素支持集合；
* 约化组成或每 primitive translation cell 的占位质量；
* 晶格等价类；
* 空间群共轭类；
* 平均占位测度；
* 平滑局域距离直方图。

以下对象**不是直接合法的商空间字段**：

* 原始 \(3\times3\) 晶胞矩阵；
* 原始分数坐标数组；
* 原始原子数 \(n\)；
* 未注明 setting 的 Wyckoff 字母；
* 某个任意 conventional cell 中的整数计数。

它们必须先被规范化，或与 cell gauge/setting 元数据一起处理。

特别是整数计数 \(k\)：

* 对有序 primitive cell，可以定义整数计数；
* 对平均部分占位结构，primitive cell 中的占位质量可能为分数；
* 超胞展开会改变 raw cell count。

因此首版应把物理组成字段定义为

$$
c_e(x)
=
\text{每 primitive translation cell 的平均元素质量}
$$

或约化组成比；整数 \(k\) 只在用户指定 reporting cell 或显式有序实现时使用。否则 \(k\) 与超胞商空间不相容。

## 4.5 部分观测空间和 restriction map

对字段集合 \(M\)，定义

$$
T_M(x)
=
(T_j(x))_{j\in M}.
$$

合法部分观测空间不是任意笛卡尔积，而是可实现像：

$$
\mathcal O_M
=
T_M(\mathcal X)
\subseteq
\prod_{j\in M}\mathcal O_j.
\tag{15}
$$

这样，逻辑或物理上不可能的字段组合不会被当作普通观测点。

若 \(M\subset N\)，restriction map 是坐标投影在可实现像上的限制：

$$
\rho_{N\rightarrow M}:
\mathcal O_N\rightarrow\mathcal O_M,
$$

$$
\rho_{N\rightarrow M}
\left(
(T_j(x))_{j\in N}
\right)
=
(T_j(x))_{j\in M}.
\tag{16}
$$

自然有

$$
\rho_{N\rightarrow M}\circ T_N
=
T_M.
\tag{17}
$$

## 4.6 “先取商再限制”和“先限制再取商”

设

$$
\pi:
\widetilde{\mathcal X}\rightarrow\mathcal X
$$

是商映射。原始字段 \(\widetilde T_j\) 若满足不变性

$$
\tilde x\sim_+\tilde x'
\Longrightarrow
\widetilde T_j(\tilde x)
=
\widetilde T_j(\tilde x'),
\tag{18}
$$

则存在唯一的 \(T_j\)，使得

$$
\widetilde T_j
=
T_j\circ\pi.
\tag{19}
$$

对 \(M\subset N\)：

$$
\rho_{N\rightarrow M}
\circ T_N\circ\pi
=
\rho_{N\rightarrow M}
\circ\widetilde T_N
=
\widetilde T_M
=
T_M\circ\pi.
\tag{20}
$$

因为 \(\pi\) 满射，可以得到式（17）。这证明：**对所有等价类不变的合法字段，先商后限制与先计算不变量再限制相容。**

若一定要把“先限制再取商”写成一个商空间，定义原始部分观测上的等价关系：

$$
y\approx_M y'
$$

当且仅当存在 \(\tilde x,\tilde x'\)，满足

$$
y=\widetilde T_M(\tilde x),
\qquad
y'=\widetilde T_M(\tilde x'),
\qquad
\tilde x\sim_+\tilde x'.
\tag{21}
$$

于是

$$
\operatorname{im}\widetilde T_M/\approx_M
\cong
\mathcal O_M.
\tag{22}
$$

### 重要限制

式（22）对原始 atom count、raw cell matrix 等表示字段不成立。例如同一晶体的 primitive cell 和 \(2\times2\times2\) 超胞分别有 \(n\) 和 \(8n\) 个位点：

* 先限制到 raw \(n\)，得到不同值；
* 先取完整晶体商空间，它们是同一状态。

因此 raw \(n\) 不能进入合法 TQPC mask。

此外，为了让真实数据的正则条件分布严格存在，需要 \(\mathcal X\) 或选定的规范代表空间是 standard Borel。对完整的带权周期测度商空间，这一点尚未在当前方案中证明。首版必须采用有界元素词表、位点数和晶胞范围，以及可测的规范化代表；否则 TQPC 的概率论仍未闭合。

---

# 5. 如何避免“两个错误分布彼此一致”

## 5.1 三种目标必须分开

建议目标写成：

$$
\mathcal L
=
\mathcal L_{\mathrm{gen}}
+
\lambda_{\mathrm{sem}}\mathcal L_{\mathrm{sem}}
+
\lambda_{\mathrm{pc}}\mathcal L_{\mathrm{TQPC}},
\tag{23}
$$

同时使用独立的 data-anchor risk 做约束或模型选择。

### 基础生成损失

$$
\mathcal L_{\mathrm{gen}}
=
\mathbb E_{x\sim\mu,\,
M\sim\pi_M,\,
t,\epsilon}
\left[
\ell_{\mathrm{flow/score/discrete}}
(\theta;x,M,t,\epsilon)
\right].
\tag{24}
$$

作用：

* 把每个 mask 条件器锚定到真实联合样本；
* 学习组成、晶格、占位和结构的条件分布；
* 防止仅为路径一致而脱离数据。

在总体、无限容量和精确优化下，它本应恢复真实条件分布；TQPC 针对的是有限近似误差的结构。

### 语义自洽损失

$$
\mathcal L_{\mathrm{sem}}
=
d_{\mathrm{lock}}
\left(
T_M(\hat x),o_M
\right)
+
d_{\mathrm{derived}}
\left(
\hat d,T_D(\hat x)
\right).
\tag{25}
$$

若派生字段不单独生成，第二项可以通过结构条件残差实现。

作用：

* 防止已知字段漂移；
* 防止派生 descriptor 与结构冲突；
* 不负责跨 mask 分布相容性。

### direct/staged 一致性项

定义一组商空间不变量见证函数：

$$
\Phi
=
\{\phi_1,\ldots,\phi_J\}.
$$

实践版 TQPC-W 可以写成：

$$
\mathcal L_{\mathrm{TQPC-W}}
=
\mathbb E_{M\subset N,o_M}
\sum_{j=1}^{J}
w_j
\left[
\mathbb E_{Q_{\theta,M}}
\phi_j(X)
-
\mathbb E_{Q_{\theta,M\rightarrow N}^{\mathrm{stage}}}
\phi_j(X)
\right]^2.
\tag{26}
$$

作用：

* 约束 direct/staged 对所选晶体统计量的分布差异；
* 不能自动确保任一分布正确；
* 若 \(\Phi\) 不是 characteristic witness class，只能说明有限统计一致。

## 5.2 数据锚定不应只体现在总损失权重里

更稳妥的是受约束优化或 Pareto 选择：

$$
\min_\theta
\mathcal L_{\mathrm{TQPC-W}}
$$

subject to

$$
R_{\mathrm{data}}(\theta)
\le
R_{\mathrm{data}}(\theta_{\mathrm{base}})
+
\varepsilon_{\mathrm{data}},
\tag{27}
$$

$$
R_{\mathrm{valid}}(\theta)
\le
R_{\mathrm{valid}}(\theta_{\mathrm{base}})
+
\varepsilon_{\mathrm{valid}}.
$$

其中 \(R_{\mathrm{data}}\) 必须分别评价 direct 和 staged，而不是只评价它们之间的距离。

需要加入一个明确的负对照：

$$
Q_{\theta,M}
=
Q_{\theta,M\rightarrow N}^{\mathrm{stage}}
=
\frac12\delta_{x_{AO}}
+
\frac12\delta_{x_{BT}}.
$$

此时 TQPC 为零，但两个分布都完全错误。这一负对照应当能被 data risk 和外部结构验证明确淘汰。

## 5.3 零一致性损失能推出什么？

### 理想强版本

若满足：

* 所有嵌套 mask；
* 所有模型支持内观测；
* 所有有界可测见证函数；
* 精确纤维支持；
* 包括空 mask \(M=\varnothing\)；
* 等式几乎处处成立；

则可以说明各条件核在模型联合分布

$$
Q_{\theta,\varnothing}
$$

的支持上构成一致的 disintegration。

### 实践版本

若只使用有限个 \(\phi_j\)，零损失只能推出：

$$
\mathbb E_{\mathrm{direct}}\phi_j
=
\mathbb E_{\mathrm{staged}}\phi_j
\quad
\forall j.
$$

不能推出：

* 两个完整分布相同；
* 模型分布等于数据分布；
* 物理有效；
* 条件校准；
* OOD 正确；
* 所有未测试路径一致；
* 存在唯一共同联合分布；
* 零概率或训练支持外条件正确。

AISTATS 2025 的结果也说明，一般 path consistency 只是某些条件设置中的必要条件；在更完整的条件族中，需要更强的 autoregressive 和 swap consistency 才能得到必要且充分的联合相容性刻画。([proceedings.mlr.press][1])

因此论文不能宣称：

> TQPC 保证模型学习正确联合分布。

最多可以宣称：

> TQPC 减少了指定合法路径和指定晶体见证统计上的近似条件核不一致，同时保持或改善了各路径对数据的拟合。

---

# 6. 正式的 admissible-path 定义

令

$$
\gamma
=
(M_0,M_1,\ldots,M_L)
$$

是一条 mask 路径。

它是合法路径，当且仅当满足以下条件。

## 6.1 嵌套性

$$
M_0\subset M_1\subset\cdots\subset M_L.
\tag{28}
$$

每一步只把模型自己生成的字段变为下一步的已知字段。

## 6.2 相同初始信息

所有路径必须从完全相同的：

* 用户观测 \(o_{M_0}\)；
* required/allowed/forbidden 集合；
* 容差；
* 温度或采样温度；
* 输出语义；

开始。

## 6.3 中间字段必须按模型边缘抽样

$$
o_{M_{\ell+1}}
\sim
\Gamma_{\theta,M_\ell\rightarrow M_{\ell+1}}
(o_{M_\ell},\cdot).
\tag{29}
$$

不允许使用：

* MAP；
* top-k；
* beam selection；
* 人工挑选；
* 最低能量选择；
* 数据库筛选；
* rejection；
* 根据最终结构质量选择中间字段。

否则 staged 路径已获得新的选择信息。

## 6.4 不允许新增约束

例如 direct 请求只给组成，而 staged 在生成空间群后又加上：

> 只保留空间群 225。

这不是同一条件查询。

若选择函数为 \(s(o_N)\)，它产生倾斜分布：

$$
d\Gamma^s(o_N\mid o_M)
=
\frac{
s(o_N)d\Gamma(o_N\mid o_M)
}{
\int s(u)d\Gamma(u\mid o_M)
}.
\tag{30}
$$

此时 direct 比较对象也必须加入相同倾斜或条件，不能与原始 direct 核比较。

## 6.5 确定性派生闭包

若字段 \(D\) 满足

$$
D=h(Y_S)
$$

且父字段 \(Y_S\) 已知，则 \(D\) 已经在语义闭包中：

$$
\operatorname{cl}(M)
=
M\cup
\{D:\operatorname{pa}(D)\subseteq M\}.
\tag{31}
$$

把 \(D\) 从“未知”变为“已知”不应被算作新的随机 stage。

反之，如果先生成结构，再计算其配位直方图并把它作为下一阶段条件，这是合法路径，因为该值来自模型样本，而不是用户选择。

## 6.6 采样器配置相同

比较模型级 TQPC 时，应使用：

* 同一参数；
* 同一数值误差目标；
* 同一温度；
* 同一约束集；
* 同一字段提取器和容差定义。

可以使用 common random numbers 降低方差，但不能改变各路径的边缘分布。

## 6.7 多阶段端点核

合法路径的最终核为

$$
Q_\theta^\gamma
(o_{M_0},A)
=
\int
Q_{\theta,M_L}(o_{M_L},A)
\prod_{\ell=0}^{L-1}
\Gamma_{\theta,M_\ell\rightarrow M_{\ell+1}}
(o_{M_\ell},do_{M_{\ell+1}}).
\tag{32}
$$

TQPC 比较

$$
Q_{\theta,M_0}
\quad\text{与}\quad
Q_\theta^\gamma.
$$

只要发生 MAP、筛选、新增约束或 proposal 目标改变，就必须退出这一定义。

---

# 7. 重新设计后的实验体系

实验必须依次回答五个不同问题，不能把“路径更相似”直接解释为模型更好。

| 实验                | 回答的问题                           | 具体设置                                                                               | 主要判据                                                    |
| ----------------- | ------------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------- |
| **E0：有限状态反例**     | 指标是否能发现耦合错误？                    | 使用第 2 节四状态分布；已知精确 direct、staged 和数据分布。                                             | TV/JS 应发现最大差异；单字段边缘指标应故意失败。                             |
| **E1：基线病理诊断**     | 强 arbitrary-mask 基线是否真的有有害路径差异？ | 普通 mask-dropout、OneFlow-style joint mask、MCFlow 类晶体主干；相同数据和 mask。                  | direct/staged 显著不同，并且至少一条路径的数据风险、条件命中或结构有效性更差。          |
| **E2：误差来源分解**     | 差异来自模型还是有限 NFE？                 | 对同一参数逐级增加 NFE，使用高精度自适应求解作为参考。                                                      | 若差异随 NFE 收敛到零，则归为 solver error，TQPC `NO-GO`。            |
| **E3：机制干预**       | TQPC 是否真正减少病理？                  | 同一 backbone、参数量、训练数据和计算预算，唯一差异为 TQPC-W。                                            | direct/staged 距离下降，同时两条路径各自对数据不变差；否则属于 wrong agreement。 |
| **E4：未见 mask 泛化** | 一致性是否改善原始任务？                    | 训练排除特定 mask 组合；测试组成→结构，以及 required elements + 单一局域直方图→组成+结构。                       | 条件满足、校准、有效样本吞吐、模式覆盖均独立报告。                               |
| **E5：强基线比较**      | 收益是否超过更简单方案？                    | 显式 joint model、普通 mask dropout、一般 path-consistency、TQPC-W、base+rejection、base+SMC。 | 相同 wall-clock、NFE 和外部提取器调用下比较。                          |
| **E6：两个错误分布审计**   | 是否只是错误分布变得相似？                   | direct、staged 分别与已知真分布或 held-out 数据比较；加入恒定输出/模式塌缩负对照。                              | TQPC 只有在路径间距离和两条路径的数据风险同时改善时通过。                         |

## 7.1 E1：首先证明问题存在

在真实晶体数据上，为每个测试条件 \(o_M\) 构造若干 admissible paths，例如：

$$
\text{composition}
\rightarrow
\text{space group}
\rightarrow
\text{structure},
$$

$$
\text{required elements}
\rightarrow
\text{composition}
\rightarrow
\text{structure},
$$

$$
\text{composition}
\rightarrow
\text{local histogram}
\rightarrow
\text{structure}.
$$

对 direct 和 staged 使用：

1. **C2ST**：训练一个独立分类器区分两组样本。若两组同分布，其 held-out 分类性能应接近随机水平；但结果必须通过置换检验和置信区间解释，不能使用固定 AUC 阈值。([arXiv][7])
2. **商空间见证误差**：组成、晶格不变量、marked-PDD、局域距离直方图、占位分布等。
3. **有害性指标**：外部结构有效性、条件违例、数据条件风险、模式覆盖。

只有

$$
D(\mathrm{direct},\mathrm{staged})>0
$$

且

$$
R_{\mathrm{data/physics}}(\mathrm{staged})
>
R_{\mathrm{data/physics}}(\mathrm{direct})
$$

或反过来，才叫“有害路径差异”。

仅仅两个采样过程有细微分布差异，不足以立项。

## 7.2 E2：区分模型级差异与求解器差异

设 NFE 为 \(K\)。测量：

$$
\Delta_{\mathrm{path}}(K)
=
D\left(
\widehat Q_M^K,
\widehat Q_{M\rightarrow N}^{K,\mathrm{stage}}
\right).
$$

再估计数值误差：

$$
e_{\mathrm{num}}(K)
=
D\left(
\widehat Q_M^K,
\widehat Q_M^{2K}
\right).
$$

判断：

* 若 \(\Delta_{\mathrm{path}}(K)\) 与 \(e_{\mathrm{num}}(K)\) 同步下降并趋近零，增加 NFE 即可；
* 若 \(e_{\mathrm{num}}\) 已小而 \(\Delta_{\mathrm{path}}\) 保持，才可能是条件核族的不相容；
* 若只在极端低 NFE 下出现，TQPC 不应作为模型贡献。

## 7.3 E3：必须加入一般 path-consistency 基线

最关键的消融不是：

$$
\text{无正则}
\quad\text{vs}\quad
\text{TQPC}.
$$

而应是：

$$
\text{无正则},
$$

$$
\text{普通向量级 path consistency},
$$

$$
\text{typed graph + 普通 consistency},
$$

$$
\text{quotient-aware TQPC-W}.
$$

只有最后一个显著优于前三者，才能说明晶体商空间机制不是简单领域改名。

## 7.4 E4：未见 mask、条件满足和校准

建议留出：

* 完整 mask 组合；
* 元素体系；
* 原型；
* Li/Na/K 迁移；
* 局域直方图区间。

在可枚举或半合成任务中，可以使用 simulation-based calibration 检查条件采样器是否恢复已知分布；SBC 的用途正是通过模拟真值与后验样本秩统计发现推断偏差。([arXiv][8])

真实晶体数据没有可知的完整条件真分布，因此采用 hide-and-recover：

1. 从测试晶体隐藏某字段；
2. 生成条件样本；
3. 计算真实隐藏值在预测样本中的 rank、coverage 或离散 log/Brier score；
4. 在大量测试晶体上聚合。

这不是实验合成概率校准，只是数据库条件分布下的预测校准。

## 7.5 E5：公平比较

所有系统匹配：

$$
B
=
c_{\mathrm{NFE}}N_{\mathrm{NFE}}
+
c_{\mathrm{val}}N_{\mathrm{validator}}
+
c_{\mathrm{SMC}}N_{\mathrm{particles}}
+
c_{\mathrm{restart}}N_{\mathrm{restart}}.
$$

至少报告：

* wall-clock；
* GPU 时间；
* NFE；
* 外部局域描述符调用数；
* 生成总样本数；
* 有效且满足条件的独立样本数；
* 每个有效样本成本。

显式 joint model 是最重要的否决基线：

> 若一个真正的 joint 模型已经通过结构性条件化获得同等或更好的路径相容性，TQPC 没有不可替代作用。

SMC 是推断时基线。TDS 已表明粒子数可以换取更准确的条件采样，因此不能让 TQPC 与粒子数或计算量不匹配的 SMC 比较。([arXiv][6])

## 7.6 E6：判定是否是 wrong agreement

对每种方法必须报告三条距离：

$$
D_{\mathrm{DS}}
=
D(Q_{\mathrm{direct}},Q_{\mathrm{stage}}),
$$

$$
D_{\mathrm{D}\mu}
=
D(Q_{\mathrm{direct}},\mu),
$$

$$
D_{\mathrm{S}\mu}
=
D(Q_{\mathrm{stage}},\mu).
$$

理想结果是：

$$
D_{\mathrm{DS}}\downarrow,
\qquad
D_{\mathrm{D}\mu}\downarrow\text{ 或不变},
\qquad
D_{\mathrm{S}\mu}\downarrow.
$$

以下结果必须判失败：

$$
D_{\mathrm{DS}}\downarrow,
\qquad
D_{\mathrm{D}\mu}\uparrow,
\qquad
D_{\mathrm{S}\mu}\uparrow.
$$

在真实数据上无法直接计算对 \(\mu\) 的完整距离，因此必须同时使用：

* held-out conditional score；
* 外部有效性；
* 条件满足；
* 新颖性和模式覆盖；
* 训练集近重复检查。

---

# 8. GO/NO-GO 数字应如何确定

上一版的 AUC 0.55、30%、5 个种子和 \(10^5\) 等价样本不应直接作为普适门槛。

## 8.1 先定义 estimand 和最小实际重要差异

正式 pilot 前定义：

$$
\Delta_{\mathrm{path}}
=
D_{\mathrm{direct,stage}},
$$

$$
\Delta_{\mathrm{harm}}
=
R_{\mathrm{worse\ path}}
-
R_{\mathrm{better\ path}},
$$

$$
\Delta_{\mathrm{repair}}
=
\Delta_{\mathrm{path}}^{\mathrm{base}}
-
\Delta_{\mathrm{path}}^{\mathrm{TQPC}},
$$

$$
\Delta_{\mathrm{utility}}
=
U^{\mathrm{TQPC}}
-
U^{\mathrm{base}}.
$$

然后由候选筛选成本确定最小实际重要差异 MPID，例如：

* 条件违例率下降多少才减少实质筛选开销；
* 每个有效候选成本下降多少才值得增加训练复杂度；
* 路径差异下降多少才影响最终材料模式分布。

MPID 不是根据实验结果事后选择。

## 8.2 pilot 数据与正式测试分离

pilot 只用于估计：

* 不同训练 seed 方差；
* 不同条件请求之间的方差；
* 同一请求内 Monte Carlo 方差；
* 指标相关性；
* C2ST 的实际检验功效。

之后冻结：

* 样本量；
* seed 数；
* 路径集合；
* 主指标；
* 多重检验校正；
* GO/NO-GO 规则。

pilot 样本不能再次进入正式确认性检验。

## 8.3 采用层次功效分析

晶体样本不是简单独立同分布：

* 同一 seed 下相关；
* 同一条件的多个样本相关；
* 同一原型或化学体系相关。

应以

$$
\text{seed}
\rightarrow
\text{condition}
\rightarrow
\text{sample}
$$

作为层次结构，通过 pilot 的方差分量模拟检验功效。所需 seed 可能是 3、5、8 或更多，不能预先固定为 5。

## 8.4 C2ST 不设通用 AUC 0.55

零假设是 direct 与 staged 同分布。使用：

* 条件级置换检验；
* seed/条件分层 bootstrap；
* AUC 或 accuracy 的置信区间；
* 预注册等价区间

$$
[0.5-\delta_{\mathrm{eq}},
0.5+\delta_{\mathrm{eq}}].
$$

\(\delta_{\mathrm{eq}}\) 由 pilot 的检验分辨率和实际影响确定，不是统一的 0.05。C2ST 本身只判断分类器是否能区分两组样本，不保证不能区分就等于分布严格相同。([arXiv][7])

## 8.5 “30% 改善”改为置信区间门槛

GO 条件应写成：

$$
\mathrm{LCB}_{1-\alpha}
(\Delta_{\mathrm{repair}})
>
\Delta_{\mathrm{MPID}},
\tag{33}
$$

而不是固定相对提高 30%。

同时要求数据风险非劣：

$$
\mathrm{UCB}_{1-\alpha}
\left(
R_{\mathrm{data}}^{\mathrm{TQPC}}
-
R_{\mathrm{data}}^{\mathrm{base}}
\right)
<
\varepsilon_{\mathrm{NI}}.
\tag{34}
$$

## 8.6 等价变换测试数量

若测试 \(n\) 个等价变换样本且零失败，一侧置信度 \(1-\alpha\) 下，失败概率的上界为

$$
p_{\mathrm{upper}}
=
1-\alpha^{1/n}
\approx
-\frac{\log\alpha}{n}.
\tag{35}
$$

在 95% 置信度下近似为

$$
p_{\mathrm{upper}}\approx\frac{3}{n}.
$$

因此：

* \(n=10^5\) 大致对应希望把失败率上界压到 \(3\times10^{-5}\)；
* 如果工程上只要求 \(10^{-3}\)，约数千个零失败样本可能已足够；
* 如果变换类型很多，需分层计算，而不是把所有变换混为一个总体。

样本量应由目标失败率决定，而不是反过来。

## 8.7 最终 GO 条件应是联合条件

TQPC 升级为论文主机制，需要同时满足：

1. 强基线存在可复现且有害的模型级路径差异；
2. 差异不是有限 NFE 的结果；
3. TQPC 比普通 path consistency 更有效；
4. direct 和 staged 至少一方更接近数据，另一方不劣；
5. held-out mask 条件满足、校准或有效样本效率超过 MPID；
6. 相同预算下不劣于显式 joint model 和 base+SMC；
7. 商空间等价与手性压力测试通过。

任何一项失败，都不能靠其他指标补偿。

---

# 9. 采样预算控制器

预算控制器不是 TQPC 的一部分，但它决定实验是否公平。

## 9.1 预算状态

对每个请求记录：

$$
B_{\mathrm{used}},
\quad
K=\mathrm{NFE},
\quad
N=\text{粒子数},
\quad
R=\text{独立重启数},
\quad
J=\text{bridge 阶段数},
$$

以及：

* 外部描述符调用数；
* 有效样本数；
* ESS；
* 粒子祖先多样性；
* 数值误差；
* 条件命中率区间。

所有最大值在 pilot 后预注册：

$$
B_{\max},K_{\max},N_{\max},R_{\max},J_{\max}.
$$

## 9.2 具体决策规则

### 阶段 0：约束证书

先运行离散求解器。

若得到 UNSAT 证书：

```text
constraint_status = certified-infeasible
sampling_status = not-started
```

没有证书则继续；不能因为求解器未知而宣称可行。

### 阶段 1：基础直接采样

使用初始 \(K_0\)、\(R_0\)：

* 生成一批候选；
* 用冻结外部提取器验证；
* 对其中一部分相同随机种子使用 \(2K_0\) 重算。

计算数值差异：

$$
e_{\mathrm{num}}(K_0)
=
D(
\widehat Q^{K_0},
\widehat Q^{2K_0}
).
$$

### 阶段 2：增加 NFE

若：

* \(e_{\mathrm{num}}>\tau_{\mathrm{num}}\)；
* 且随 \(K\) 增长明显下降；

则

$$
K\leftarrow 2K.
$$

在数值误差尚未收敛时，不增加独立重启或粒子数，因为那只会更精确地估计一个离散化偏差分布。

### 阶段 3：增加独立重启

若：

* 数值误差已低于阈值；
* 有非零成功样本；
* 主要问题是样本数量或 Monte Carlo 区间过宽；
* 模式覆盖仍随重启增加；

则增加

$$
R\leftarrow 2R.
$$

独立重启用于：

* 降低 Monte Carlo 不确定性；
* 覆盖多个模式；
* 估计低但非极低的命中率。

### 阶段 4：切换到 bridge/SMC

若：

* 数值已收敛；
* 直接命中率很低；
* 条件有可计算的连续残差或似然；
* 尚未达到预算上限；

则启用预注册的 SMC bridge：

$$
\pi_\beta(x)
\propto
Q_{\theta,M}(x\mid o_M)
\exp[-\beta\,d(T_D(x),d^\star)],
\quad
\beta:0\rightarrow\beta_{\max}.
\tag{36}
$$

每一步选择最大的 \(\Delta\beta\)，使预测 ESS 满足：

$$
\operatorname{ESS}(\beta+\Delta\beta)
\ge
\rho_{\mathrm{target}}N.
\tag{37}
$$

自适应 tempering 和 ESS 驱动的重采样属于标准 SMC 思路，而不是 TQPC 贡献。

### 阶段 5：粒子退化

若实际 ESS 低于重采样阈值：

1. 重采样；
2. 执行保持当前桥分布不变的 rejuvenation；
3. 记录祖先多样性。

若即使最小允许 \(\Delta\beta\) 也导致严重退化：

1. 在预算允许时将 \(N\) 加倍；
2. 达到 \(N_{\max}\) 后只允许切换一次预注册 proposal；
3. 仍失败则返回：

```text
sampling_status = particle-degenerate
constraint_status = undecided
```

不能回到任意历史粒子并丢弃权重。

### 阶段 6：成功停止

当同时满足：

* 获得目标数量的有效、满足条件且去重后的样本；
* 关键命中率或均值的 Monte Carlo 区间足够窄；
* 至少达到预定义的模式覆盖诊断；

返回：

```text
sampling_status = success
constraint_status = witness-found
```

### 阶段 7：预算耗尽

若

$$
B_{\mathrm{used}}\ge B_{\max},
$$

返回：

```text
sampling_status = budget-exhausted
constraint_status = undecided
```

### 阶段 8：low-support

只有同时满足：

* 数值误差已收敛；
* 使用了至少两个预注册 proposal 或足够独立重启；
* 成功概率的一侧上置信界低于预注册 \(p_{\min}\)；
* 没有逻辑不可行证书；

才可以报告：

```text
support_status = low-model-support
constraint_status = undecided
```

这只是模型低支持，不是材料物理上不存在。

## 9.3 TQPC 预计减少什么失败？

TQPC 理论上只能减少：

* 同一初始条件因补全顺序不同而产生的模式漂移；
* staged 流程中已生成中间字段与后续结构重新耦合不当；
* 字段角色反转时的条件分布不一致；
* 因路径不稳定导致的额外重启。

它不应被预期减少：

* 逻辑不可行；
* 真正低概率的稀有事件；
* OOD；
* ODE 数值误差；
* SMC 粒子退化；
* 外部势函数错误；
* 热力学不稳定。

若主要失败来自这些来源，TQPC 不解决核心问题。

---

# 10. 首版保留一个简单派生局域条件

可以，而且建议保留。比硬配位数更适合首版的是：

> **以 Li/Na/K 为中心、物种分辨的平滑近邻距离直方图。**

暂称 AK-LDH：Alkali-centered Local Distance Histogram。

## 10.1 定义

对中心元素

$$
a\in\{\mathrm{Li},\mathrm{Na},\mathrm{K}\},
$$

邻居元素或元素组 \(b\)，定义周期距离：

$$
d_{ijz}
=
\left\|
L(f_j-f_i+z)
\right\|,
\qquad
z\in\mathbb Z^3.
$$

令直方图中心为 \(r_\ell\)，核宽为 \(\sigma\)，截断为 \(r_c\)。定义：

$$
h_\ell^{a\rightarrow b}(x)
=
\frac{1}{Z_a}
\sum_{i,j,z}^{'}
\omega_{i,a}\omega_{j,b}
K_\sigma(d_{ijz}-r_\ell)
\mathbf 1[d_{ijz}\le r_c],
\tag{38}
$$

其中

$$
K_\sigma(u)
=
\exp\left(-\frac{u^2}{2\sigma^2}\right),
$$

$$
Z_a
=
\sum_i\omega_{i,a},
$$

撇号排除同一原子自相互作用。

它具有：

* 平移不变；
* proper rotation 不变；
* 原子置换不变；
* 周期边界一致；
* 可对平均部分占位使用；
* 比硬 cutoff 配位数平滑。

## 10.2 分数占位语义

乘积

$$
\omega_{i,a}\omega_{j,b}
$$

相当于平均占位独立假设下的期望 pair weight。

因此 AK-LDH 只能称为：

> 平均结构下的 mean-field 局域距离统计。

它不能被解释为真实 SRO，也不能从平均 CIF 唯一恢复显式微观 pair correlation。

## 10.3 作为条件

用户给出目标直方图 \(h^\star\) 和容差 \(\varepsilon\)，定义条件纤维：

$$
F_h(h^\star,\varepsilon)
=
\left\{
x:
d_h(h(x),h^\star)\le\varepsilon
\right\}.
\tag{39}
$$

可以使用：

* 加权 \(L_1\)；
* 一维 Wasserstein；
* 预定义 bin-wise 区间；

但首版只选一种，并冻结：

* \(r_c\)；
* bin 宽；
* \(\sigma\)；
* 元素分组；
* 归一化；
* extractor 版本。

Prompt 本身要求邻居、键长、配位条件有可复现定义，并用冻结外部计算器重新验证。

## 10.4 为什么不用硬配位数作为主条件？

硬配位数

$$
\mathrm{CN}_i
=
\sum_j\mathbf1[d_{ij}<r_c]
$$

在邻居刚好跨越 \(r_c\) 时不连续：

* 小热扰动可能使 CN 跳变；
* 不同元素需要不同 cutoff；
* 对梯度或 bridge 条件不友好；
* 容易把邻居定义误差当成生成误差。

可以从 AK-LDH 积分得到 soft-CN 或辅助硬 CN：

$$
\mathrm{softCN}^{a\rightarrow b}
=
\sum_\ell h_\ell^{a\rightarrow b},
$$

但不把它作为第二个独立条件通道。

## 10.5 首版任务 B

因此首版受限任务 B 可以写成：

$$
\{
\text{required/allowed/forbidden elements},
h^{a\rightarrow b,\star}
\}
$$

$$
\longrightarrow
\{
\text{composition},
\text{average occupancy},
\text{lattice},
\text{coordinates}
\}.
$$

这保留了最初“局域结构反向约束材料生成”的核心问题，同时避免同时引入 RDF、SRO、键角和多体相关。

现有工作已使用局域环境及键长分布辅助晶体生成，所以 AK-LDH 本身不是新颖点；它的作用是检验 typed derived condition 和 TQPC 是否在真实材料语义上有效。([arXiv][5])

---

# 最终结论

经过这轮查新和形式化，TQPC 的状态比上一版更保守：

| 判断项                             | 结论                                                            |
| ------------------------------- | ------------------------------------------------------------- |
| direct/staged consistency 的一般思想 | **已有直接先例，不具新颖性**                                              |
| arbitrary-mask 模型可能不相容          | **理论上可能，且有简单反例；尚未证明强晶体基线实际严重出现**                              |
| OneFlowSBI 的理想总体模型              | **若所有 mask 都恢复同一数据联合的真实条件，TQPC 自动成立**                         |
| OneFlowSBI 的有限实现                | **论文未提供跨 mask projectivity 保证或 direct/staged 审计；是否有害需 pilot** |
| \(Q_{\theta,M}\) 的正确语义          | **归一化端点条件核，不是 proposal**                                      |
| 晶体商空间定义                         | **可用带标记无限周期测度定义；可计算、standard-Borel 和完整不变量仍是 blocker**         |
| TQPC loss                       | **必须与数据风险和物理风险共同约束；零 practical loss 不代表正确联合分布**               |
| 首版局域条件                          | **保留一个平滑、碱金属中心的物种分辨距离直方图**                                    |
| 当前方法状态                          | **active feasibility study，而非论文主算法**                          |

决定 TQPC 生死的不是再补一个公式，而是以下实验链：

$$
\boxed{
\begin{aligned}
&\text{强 arbitrary-mask 晶体基线确实存在有害路径差异}\\
&\land\ \text{差异不是有限 NFE 导致}\\
&\land\ \text{普通 path consistency 或 joint model 不能同样解决}\\
&\land\ \text{quotient-aware TQPC 让每条路径更接近数据}\\
&\land\ \text{held-out mask 的条件满足、校准或效率得到实际改善}.
\end{aligned}
}
$$

如果第一项不成立，TQPC 没有必要性；如果第三项不成立，它只是已有一致性正则的晶体改名；如果第四项不成立，它只是让两个错误分布彼此靠近。

因此当前最准确的登记是：

```text
TQPC generic novelty:
    rejected

crystal quotient formulation:
    blocked pending measurable/canonical observation construction

TQPC-W experiment:
    active

first-paper candidacy:
    pilot-gated

promotion criterion:
    harmful baseline pathology
    + quotient-specific advantage
    + separate improvement toward data
    + matched-budget utility
```

[1]: https://proceedings.mlr.press/v258/majid25a.html "On the Consistent Recovery of Joint Distributions from Conditionals"
[2]: https://arxiv.org/html/2601.22951v1 "OneFlowSBI: One Model, Many Queries for Simulation-Based Inference"
[3]: https://arxiv.org/html/2108.04798 "Pointwise Distance Distributions for detecting near-duplicates in large materials databases"
[4]: https://arxiv.org/html/2608.07401 "DynaCrys: Crystal Generation with Dynamic Space-Group Diffusion"
[5]: https://arxiv.org/html/2506.08224v2 "AI-Assisted Rapid Crystal Structure Generation Towards a Target Local Environment"
[6]: https://arxiv.org/abs/2306.17775 "[2306.17775] Practical and Asymptotically Exact Conditional Sampling in Diffusion Models"
[7]: https://arxiv.org/abs/1610.06545 "[1610.06545] Revisiting Classifier Two-Sample Tests"
[8]: https://arxiv.org/abs/1804.06788 "[1804.06788] Validating Bayesian Inference Algorithms with Simulation-Based Calibration"
