针对 TQPC 项目 P1a CPU 运行包的公开资源与实施方案，梳理结论如下：

---

### 一、 优先候选 MCFlow 的真实状态与澄清

1. **同名项目严格区分（注意避坑）**：
   * **请勿使用** `trevor-richardson/MCFlow`（CVPR 2020）：该项目全称为 *Monte Carlo Flow*，针对表格/图像缺失数据插补（Imputation），与晶体生成无任何关系。
2. **目标论文现状**：
   * **题名与依据**：*Multimodal Crystal Flow: Any-to-Any Modality Generation for Unified Crystal Modeling*（arXiv:2602.20210，Seong 等，收录于 ICML 2026）。
   * **代码与权重公开状态**：**暂未完全公开**。论文虽被材料生成领域列表（如 `WanyuGroup/AI-for-Crystal-Materials`）收录，但作者（Kiyoung Seong 等）官方 GitHub 尚未开放独立源码仓库与 MP-20 预训练 checkpoint。
   * **结论**：**当前无法直接复现，绝不能编造下载路径。**

---

### 二、 真正公开且单模型支持双路径的首选替代：MatterGen

微软开源的 **MatterGen** 是目前唯一代码、权重完整公开，且**同一个模型原生支持两种生成模式**的主流扩散模型。

* **官方仓库**：[microsoft/mattergen](https://github.com/microsoft/mattergen)（开源协议：MIT）
* **预训练权重入口**：官方支持在运行命令时自动拉取 Hugging Face 权重 `mattergen_base` 或 `mp_20_base`（基于 MP-20 数据集）。
* **同一个模型支持的双路径机制**：
  * **路径一：联合生成（从头生成 De Novo）**：固定原子数，同时从噪声中扩散生成元素种类、晶胞参数（Lattice）与原子坐标。
    ```bash
    mattergen-generate output/path1 --pretrained-name=mattergen_base --batch_size=1
    ```
  * **路径二：条件生成（晶体结构预测 CSP，即已知元素预测结构）**：使用**完全相同**的 checkpoint，通过配置锁定元素类别，仅对坐标和晶胞做去噪，已知元素被严格保持。
    ```bash
    mattergen-generate output/path2 --pretrained-name=mattergen_base --sampling-config-name=csp --target_compositions='[{"Na": 1, "Cl": 1}]' --batch_size=1
    ```
* **待核验处**：
  1. 官方提供的 `mattergen_base` 在不经二次微调直接切换 `--sampling-config-name=csp` 时的生成质量；
  2. 2 核 4 GB 机器内存极其紧凑，PyTorch 加载完整权重时是否会触发 OOM（内存溢出），需实测常驻内存占用。

---

### 三、 其他候选模型为何不匹配

* **CDVAE**（[txie-93/cdvae](https://github.com/txie-93/cdvae)）：原生模型通过隐变量 $z$ 联合采样元素与结构，无法在不改动网络或额外优化隐空间的前提下直接严格固定指定元素（后续支持条件的 Cond-CDVAE 属于不同衍生变体，不满足“单一模型一致性”）。
* **DiffCSP / DiffCSP++**（[jiaor17/DiffCSP-PP](https://github.com/jiaor17/DiffCSP-PP)）：仅支持条件生成（CSP），原生不包含元素联合生成分支，无法独立完成路径一。

---

### 四、 仅供流程验证的可控小模型（与真实复现严格区分）

在真实模型因内存受限无法在 2 核 4G 机器调试时，建议在 `p1_cpu/` 编写一个轻量合成脚本 `mock_generator.py`，**仅用于打通 CPU HPC 调度流程**：

* **逻辑**：
  * **路径 A**：随机抽取固定数量的原子符号（如从预设列表中选 2 个），随机生成合理晶格盒与分数坐标，写入 `output/path_a.cif`；
  * **路径 B**：接收路径 A 的元素字典作为输入条件，锁定元素不变，仅重新随机化坐标与晶格，写入 `output/path_b.cif`。
* **价值**：不依赖 GPU 与大权重，0 依赖验证 HPC 的 SLURM/PBS 脚本、目录创建、CPU 多线程绑定及后续 CIF 文件解析链路。

---

### 五、 实施建议总结

1. **真实模型复现**：以 `microsoft/mattergen` 的 `mattergen_base` 配合 MP-20 为唯一候选线索，重点核验其纯 CPU 推理命令；
2. **本地环境（2核4G）**：先跑第 IV 节的可控小模型打通 `p1_cpu/` 到 `output/` 的数据流；
3. **搬迁至 CPU HPC**：在具有足够内存（建议 $\ge 16$ GB）的 CPU 节点上运行 MatterGen，推理时将去噪步数设小（如 `--diffusion_steps 10`）进行极速打通测试。
