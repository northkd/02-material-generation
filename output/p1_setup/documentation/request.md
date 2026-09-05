请用人话写。请为中文材料科研用户起草一份简短的 CPU HPC 运行说明（约 1000 中文字）。面向会在 HPC 提交作业、但不想研究 Python 工程细节的读者，句子直接，少用黑话和空话，术语首次出现要解释，先给具体结论和可执行命令。只做说明书写作，不做科研评审，不扩展文献，不杜撰测试数字、模型能力或路径。

已核验事实：
- TQPC 项目 P0 已完成，只允许进入 P1。此次用户仅要求准备代码、模型和环境，本机做小测试，正式计算由用户上传至 CPU HPC 后执行。
- HPC：RHEL 8.6 x86_64，192 物理核，6 NUMA 节点，每节点32核；PBS 23.06.06，qsub 在 /opt/pbs/bin/qsub。计算节点无外网。队列需要按用户实际使用权限选择，可用名字含 compute、htc-21c。没有目标 HPC 上的实测。
- 代码独立目录 p1_cpu/，同级 output/ 存放所有下载数据、软件安装包、运行模型权重、结果、日志。不要把既有 venv 搬走；到最终 HPC 路径重新安装。
- 已有离线安装文件：可迁移 Python 3.10.21、torch 2.5.1+cpu、numpy1.26.4、scipy1.14.1、scikit-learn1.5.2、pymatgen2024.11.13 及完整依赖。下载按 RHEL8 的 glibc<=2.28 wheel 解析。已在当前 Ubuntu/glibc2.39 的隔离环境用 --no-index 安装并成功导入；这不等于已经在 RHEL 上验证。
- 官方 MP-20 原始数据三份 CSV 从 DiffCSP commit 7121d159826efa2ba9500bf299250d96da37f146 下载，保留 train/val/test，不混合。预处理只保留有序、原胞<=20位点、含 Li/Na/K 的结构，Niggli约化和正定晶胞定向，禁止偏占位。已验证每份32个接受样本的子集。物理结构跨split近重复审核仍留到正式研究前。
- MCFlow论文 https://arxiv.org/abs/2602.20210 ，已查论文和作者页面，但未找到可用的官方源码/权重入口。现成 MatterGen 的主生成权重不能原生用其成分条件接口；Zatom原生单时间联合路径也没有直接落实所需条件边。不能称为已复现。
- 当前写的是独立的、可训练的共享小模型。A为原子类型，X为分数坐标和晶胞。训练用独立的A/X时间并包含精确给定A的条件分支；同一份权重支持直接联合生成，以及先从独立联合样本取A并丢弃X，再使用全新的结构噪声生成X。精确保留A，无top-k、无拒绝筛选，分步成本计两个阶段。不是官方 MCFlow，不是TQPC新算法；没有正式预训练模型权重。交付的测试权重来自12步的小测试，不能用于论文结论。
- 当前13项关键测试通过：条件逐步精确保持、seed重现、断点续训一致、变换等价特征、MMD公式与不丢弃负的无偏估计等；合成流程小测试使用12步训练、每路径12样本、NFE4/8/16。此时约5.3秒、362MiB。数字只是本机这次开发测试，最终报告以最终运行记录为准，可在文档省略性能数字。
- 指标含直接/分步/真实数据三对比较的 MMD、C2ST、几何检查、Li/Na/K命中、特征覆盖、NFE和时间。MMD衡量有限特征中的分布差异，C2ST是通过交叉验证分类区分样本来源；这些不是完整物理判定，几何通过不代表能量稳定，较多采样步数也不代表已经收敛。状态只能SMOKE_ONLY或PILOT_ONLY，P1b未完成，P2未开放。

真实命令接口（从 p1_cpu/ 执行）：
1. bash scripts/bootstrap_offline.sh ../output
2. .venv/bin/python run.py doctor --threads 2
3. bash scripts/submit_pbs.sh --mode smoke --queue htc-21c --threads 32 --cores 192 --walltime 00:20:00
4. bash scripts/submit_pbs.sh --mode prepare --queue htc-21c --walltime 02:00:00 （实际数据目录会是 output/data/pbs-<jobid>-prepare；目录名保存在作业日志中。可以也直接在已申请的计算节点 .venv/bin/python run.py prepare --name mp20-alkali-v1）
5. bash scripts/submit_pbs.sh --mode train --data ../output/data/mp20-alkali-v1 --config configs/cpu_probe.json --queue htc-21c --threads 32 --walltime 01:00:00
6. 训练后：bash scripts/submit_pbs.sh --mode sample --data ../output/data/mp20-alkali-v1 --checkpoint ../output/runs/实际训练run目录/checkpoint-step-00000100.pt --config configs/cpu_probe.json --queue htc-21c --threads 32 --walltime 01:00:00
7. 确认资源后多seed pilot：bash scripts/submit_pbs.sh --mode seeds --workers 6 --threads 32 --cores 192 --data ../output/data/mp20-alkali-v1 --config configs/cpu_pilot.json --queue htc-21c --walltime 24:00:00 。这是待实测的pilot预算，不承诺24小时一定足够，不是大模型正式实验。
- cpu_probe.json=100步训练；cpu_pilot.json=10000步配置，只是候选预算，需根据probe成本再确定。PBS脚本不擅自指定内存配额，若队列要求用 --mem 设定。所有PBS日志在output/pbs。--dry-run仅打印命令不提交。
- 不假定已有 GPU/CUDA/MPI/GPU模型下载，也不要叫用户在无网计算节点 pip联网安装。
- 运行结果看 output/runs/<run_id>/manifest.json、run.log、model.json、checkpoint-step-*.pt、nfe-*/metrics.json、summary.json；失败记录保留，run_id不能覆盖。科研 task_plan 只写研究问题，安装和调用问题在运行日志。

输出仅为说明书草稿，不执行命令。
