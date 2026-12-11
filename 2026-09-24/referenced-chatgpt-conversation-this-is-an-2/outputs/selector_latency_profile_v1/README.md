# 独立耗时剖析：冻结 selector v1.1

沿用旧 GPU 服务器上的原环境、原包和已完成的工作目录，只新增一个 profiling 结果目录。脚本不训练、不调用原 `report/replay`、不重跑 oracle、不改已有实验结果。原代码/模型/拟合结果哈希与 held-out 条件均在运行前后核验。

## 上传及运行

本地PyCharm/WSL终端上传：

```bash
scp -P 48329 /mnt/c/Users/12254/Downloads/selector_latency_profile_v1.zip \
  root@connect.bjb1.seetacloud.com:/root/autodl-tmp/
```

上传 `selector_latency_profile_v1.zip` 到旧 GPU 服务器 `/root/autodl-tmp/` 后，在服务器终端执行：

```bash
cd /root/autodl-tmp
selector_profile_python=/root/autodl-tmp/envs/confirmation/bin/python
if [ ! -x "$selector_profile_python" ]; then
  selector_profile_python=/root/autodl-tmp/envs/skillformer/bin/python
fi
"$selector_profile_python" -m zipfile -e selector_latency_profile_v1.zip .
"$selector_profile_python" -u selector_latency_profile_v1/profile.py \
  --workspace /root/autodl-tmp/skill_future_selector_workspace_v1_1 \
  --package-parent /root/autodl-tmp \
  --output /root/autodl-tmp/selector_latency_profile_workspace_v1
```

如果同名 profiling 目录已存在，脚本拒绝覆盖；用新的 `--output` 路径保留每次测量。GPU、torch、NumPy、CUDA 等须与完成 v1.1 的原环境一致，环境不匹配会停止。沿用原依赖即可。

如果希望一次完成耗时剖析和四格输入/打分器交叉检查，解压后执行下列命令即可（替代上面单独运行profile.py的命令，不要重复启动）：

```bash
bash /root/autodl-tmp/selector_latency_profile_v1/run_diagnostics.sh
```

它先运行profile.py，再运行cross_geometry.py；后者不训练新模型、不作新的oracle推理，仅将原/修正后的已保存留出特征分别输入原/修正后打分器，所有决定保存后才读取同场景真实gain。可解释输入变化与重新拟合的路径差异，不能把有缺陷的原几何重新当作可部署方法。四格结果保存在新profiling目录内的cross_geometry子目录。该脚本的服务器CUDA核验仍待实际执行。

默认取原 replay 中按候选数选出的最小/中位/最大三个场景，即 N=19/34/88，每个都加载其本身未参与训练的外折运动模型和打分器。默认每场景 5 次预热、30 次 baseline/完整流水线交替测量、20 次组件诊断，另跑 10 次 cProfile。可增加 `--samples 100 --diagnostic-samples 50`，也可用 `--scene-ids` 指定额外场景；选场景不使用 GT 或收益。

若还需区分收益变化里的“输入几何变化”和“重新拟合打分器”作用，在以上 profiling 成功后可选执行随附交叉诊断：

```bash
cd /root/autodl-tmp
"$selector_profile_python" -u -m selector_latency_profile_v1.cross_geometry \
  --output /root/autodl-tmp/selector_latency_profile_workspace_v1/cross_geometry
```

先跑 `profile.py`，再跑此交叉诊断，避免先创建 profiling 的根目录而触发拒绝覆盖。它只加载旧/新已拟合打分器与保存的特征作四格交叉，不重训；决策先落盘再用相同 held-out 收益评分。结果解释几何和重新拟合（含归一化）的交互，不是唯一因果分摊。此诊断不是耗时测量，应在 profiling 后独立运行。

## 输出与解释

最终成功文件是新目录下的 `profile_results.json`，且 `passed=true`；同时输出 `metadata.json`、三个场景 JSON 和 `.cprofile` 原始文件。请把这个新的 profiling 目录打包回传：

```bash
cd /root/autodl-tmp
tar -czf selector_latency_profile_results_v1.tar.gz selector_latency_profile_workspace_v1
sha256sum selector_latency_profile_results_v1.tar.gz
```

`authoritative` 是调用冻结实现的原始完整流程，没有组件计时插桩；统计 baseline 与完整流水线的 P50/P90/P95 和原始样本。随后另跑一轮选定 subset 的原生推理 `chosen_native_separate_pass`，用来检查相同 18 人预算下 subset 本身是否改变下游耗时。输入已缓存，计入 motion/shared 重建、两轮 CPU/GPU 搬运、运动与解码、未来特征、打分、决策及下游 SkillFormer，排除数据库/传感器读取、模型载入、文件读取和校验时间。

`diagnostic.synchronized_wall` 单独计时各组件：

- CPU 运动历史特征、CPU history 特征、CPU shared 当前状态配对及拼接。
- CV fallback 初始化，motion H2D（含 CPU mask）、历史 MLP 与归一化、冻结 VAE 解码与 latent 反归一化、motion D2H。
- agent local 到 scene 坐标及赋值，未来特征，所有动作配对及 184 列矩阵拼接。
- scorer H2D、scorer GPU 与归一化、scorer D2H、CPU 决策及 subset。
- 选定 subset 的原生 SkillFormer 推理（含其 mapping 构建）。

这些诊断为每个 GPU 阶段加了同步屏障，会改变调度。不能把各阶段 P95 相加来重建总 P95，也不能用插桩结果替代 `authoritative`。部分 GPU 阶段另给 CUDA event 时间，它包含流内等待/派发间隙，不是纯 kernel 时间总和。native 的基线和交换后组件时间可能不同，须直接比较对应测量。

每次组件诊断都核验 future、184 列特征、scorer 分数、动作和原生预测与冻结完整实现相符；同时和已保存的 held-out prediction/score/action 核验。计时推理路径只传 ego、pool、matrix；不传 labels/GT/gains。冻结 gates 会读取文件字节做哈希，但不把 target/gain 数值用于推理或决策。

`cprofile` 展示 Python 函数/NumPy 构造或复制调用。冻结 full path 每次会调用 4 次 `action_axes`/meshgrid，此次数也强制核验。cProfile 的 CUDA 调用耗时会混入 CPU 等待，不能视为 GPU kernel 的分项。

## 已有证据与尚需测量的部分

v1.1 已保存的三个完整流水线 P95 为 17.607/20.059/27.792 ms，baseline 为 12.842/12.911/12.957 ms，候选动作数为 18/288/1260。已有 aggregate 数据只确定总额外开销，不能确定 MLP、VAE、搬运或 CPU 各占多少。

随附 `local_cpu_analysis.py` 在本地 Windows、NumPy 2.3.5、无 PyTorch/GPU 下对实际 N=19/34/88 输入做分项测量，仅用保存的模型预测/分数代替 GPU 工作。200 次本地测量得到 CPU motion P50 0.731/1.312/3.402 ms，CPU shared（含 history）0.835/1.493/4.951 ms，agent 转换 0.080/0.162/0.197 ms，未来特征与动作矩阵 0.064/0.107/0.332 ms。完整 CPU 部分约 1.817/3.204/9.786 ms。它说明本地主要可扩张开销在逐 agent 重建 motion/history/shared，而 meshgrid 次数、动作矩阵与两轮传输也是应检查的实现细节；这些数值不能当成旧服务器的耗时或占比。

GPU 组件数值须以上述服务器脚本实际完成后的结果为准。两版原测量的 GPU/software 元数据相同，但没有配对控制重测，因此旧/新 P95 变化不证明坐标修正导致加速或硬件状态相同。

本地复现 CPU 诊断的命令（路径按本地解压位置替换）：

```text
python local_cpu_analysis.py --received <v1.1解压目录> --old-workspace <v1工作目录> --output <新的latency_analysis.json>
```

此脚本兼容 Python 3.9 语法；`VALIDATION.json` 记录实际三个场景的 15 项 NumPy 断言全部通过，组件复制实现与原始函数/保存特征逐元素相同。服务器 GPU 执行尚未发生。
