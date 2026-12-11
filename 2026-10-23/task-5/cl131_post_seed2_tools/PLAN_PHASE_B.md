# CL131 阶段 B 计划（待用户逐项批准；本文件不授权任何操作）

- 范围：用种子 2 已存的中间 checkpoint，在少量 dev 窗口上跑**账本步**（label-free）、第 5 项不变量测试，以及一次短测速。**不跑任何 dev 打分**（`scoring.py` / `predictor_quality.py` 不在阶段 B 出现）。
- 中间 checkpoint 上的数字都**不是结果**，只用来看工具能否跑通、输出是否合理。
- 每次 SSH：第一条命令是 `nvidia-smi`；使用密钥并加 `-o BatchMode=yes`；不用 sudo；不 kill 或修改任何进程；不碰种子 1/2/3 的进程和写域（只读复制一个 checkpoint 文件）；不往已有终端发送输入；只删除本任务自己创建的文件。
- 记号：`WD2 = /home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007`（种子 2 写域，**只读**），`PY = /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，`UR = /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`，`C = /home/thsxw/cl131`（本任务在 241 上的新目录）。243 上 `P = /mnt/disk1/thsxw/unitraj_av2_v1`。

## 0. 先要用户定的事（影响命令本身）

| # | 事项 | 选项 | 我的建议 |
|---|---|---|---|
| D1 | **数据不在 241**。dev H5（22,508,087,979 B，单文件 `0.h5`）和 dev 场景（2,915 个，约 11.13 GB）只在 243 `P/data/...`。241 `/mnt/evo` 在 11-10 15:17 只剩约 90 GB 且在下降，派发文本又禁止往 `/home` 复制大型数据集。 | (a) 缓存构建（只用 CPU，读 H5 + 场景）在 243 上跑，输出几 MB 的小缓存，再传到 241；(b) 把 dev H5 + 场景全部传到 241 `/mnt/evo`（约 34 GB，空间紧）；(c) 账本也在 243 上跑（会和种子 1 抢 GPU，不建议） | (a)。阶段 B 只需要 18 个窗口的缓存；种子 2 结束后正式构建全部 2,915 窗口的缓存也用 (a)，缓存约 1.5–2.5 GB【估计】再传 241（这个体积是否算"大型数据集"请一并定） |
| D2 | **eval 前向的 matmul 精度**。训练配置是 `precision 32-true`、`float32_matmul_precision medium`（GPU 上允许 TF32）。账本工具要求显式给出，没有默认值。 | `highest`（关 TF32，最接近确定性）/ `medium`（与训练一致） | 阶段 B 两种都跑一次不变量测试（T5、置换、批次翻转），用结果帮助裁定；正式运行前由用户定 |
| D3 | 账本跑在哪张卡 | 种子 2 在 GPU1（训练约 10 GB），种子 3 在 GPU0 | B0 时看 `nvidia-smi`，选空闲显存 ≥ 8 GiB 的卡；两张都不够就不跑并报告。共卡会让种子 2/3 稍慢，请确认可以接受 |

## 1. 步骤与命令

### B0（241，只读）：环境、空间、checkpoint 清单

```
ssh -i ~/.ssh/id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes thsxw@10.4.42.241 'nvidia-smi; df -B1 /home /mnt/evo; ls -la WD2/formal-s20261007-v1/checkpoints/ < /dev/null; tail -n 5 WD2/formal-s20261007-v1/RUN_LINEAGE.jsonl < /dev/null; PY -c "import torch,h5py,omegaconf,numpy;print(torch.__version__,torch.version.cuda,h5py.__version__,numpy.__version__)" < /dev/null'
```
- checkpoint 的确切子目录 `WD2/<run>/checkpoints/` 是按 rev11 `train_entry.py:679`（`checkpoint_dir = os.path.join(output, 'checkpoints')`）推的；`output` 在写域下的实际名字以 B0 的 `ls` 为准。若与推测不同，先报告再继续。
- 只取 lineage 里已有 `checkpoint_complete` 行的 checkpoint（有 SHA、没有 `.part`）。
- 预计 < 1 分钟；没有写入。

### B1（243，只读数据 + 写一个新目录，CPU）：18 个探针窗口的缓存（对应 D1 选 a）

- 窗口：`phase_b/probe_windows.txt`。按 `SHA256("cl131-probe-v1|"+window_id)` 升序取 16 个有 H5 ego 记录的窗口，再取 2 个属于 783 缺口的窗口（用来验证 `no_h5_record` 分支）。只用了 CL82 的 `H_in` 标记（label-free 元数据）。
- 部署：`scp` 本地 `tools/cl131/` 包到 243 `P/runtime/task_CL131_probe/cl131/`，`phase_b/*` 到 `P/runtime/task_CL131_probe/`（新目录，约 200 KB）。
- 命令（`nice -n 19 ionice -c3`，单进程）：
```
cd P/runtime/task_CL131_probe && nice -n 19 ionice -c3 P/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl131.cache_build --out cache --split dev \
  --window-list P/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz \
  --scene-manifest P/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json \
  --provenance P/data/h5/dev-v1-autobot-full/provenance.jsonl --h5 P/data/h5/dev-v1-autobot-full/0.h5 \
  --read-config P/code/task_D_batch6_recovery_v0_5/inputs/by_sha/c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103/autobot_read_config.json \
  --unitraj-root P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch \
  --provenance-base-dataset P/code/task_CL75_h5_serial_v4/base_dataset_provenance.py --windows probe_windows.txt < /dev/null
```
- 读：H5 只读白名单字段（`H5_INPUT_WHITELIST`，不打开 `center_gt_*`、`obj_trajs_future_*`、`kalman_difficulty`、`trajectory_type`）；场景文件读入后立刻把锚点之后的帧清零。工具结束时打印实际打开过的 H5 字段名，作为证据。
- 不加 `--h5-sha256`（不重算 22.5 GB 的 SHA）；改为先 `stat` 记录大小与 mtime，与 CL82 记录（22,508,087,979 B，mtime_ns 1793212812823241359）对照，不符就停。
- 写：只写 `P/runtime/task_CL131_probe/`，约 18 × 0.7 MB ≈ 15 MB【估计】。预计 1–3 分钟【估计】。
- 停止条件：任一窗口 `t1_fail` → 不进入 B3，先报告。

### B2：把探针缓存传到 241

```
ssh … thsxw@10.4.42.241 'nvidia-smi; mkdir -p C && rsync -a -e "ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes" thsxw@10.4.42.243:P/runtime/task_CL131_probe/cache/ C/cache_probe/ < /dev/null && sha256sum C/cache_probe/w/* < /dev/null'
```
- 约 15 MB；对照 `WINDOWS.jsonl` 里的 SHA。工具代码同时 `scp` 到 `C/code/`。

### B3（241）：只读复制一个种子 2 中间 checkpoint

```
cp WD2/formal-s20261007-v1/checkpoints/epoch=NNN-<branch>.ckpt C/ckpt/ && sha256sum C/ckpt/*.ckpt
```
- 取 B0 看到的最新一个已完成 epoch；对照 lineage 行里的 `checkpoint_sha256`，不符就删掉自己的副本并报告。
- 体积约几十 MB（模型 + 优化器状态）【估计，以 `ls -la` 为准】。

### B4（241 GPU，选 D3 的卡）：不变量测试（两种 matmul 精度各一次）

```
cd C/code && CUDA_VISIBLE_DEVICES=<卡> CUBLAS_WORKSPACE_CONFIG=:4096:8 PY -B -m cl131.invariants --cache C/cache_probe --out C/out/inv_highest.json \
  --unitraj-root UR --bound-json bound_seed2.json --checkpoint C/ckpt/<f> --checkpoint-sha256 <sha> --device cuda:0 \
  --matmul-precision highest --windows probe_windows_h5.txt < /dev/null
```
再用 `--matmul-precision medium` 跑一次（输出 `inv_medium.json`）。显存 < 2 GiB【估计】；每次 < 2 分钟【估计】。

### B5（241 GPU）：账本步

```
… PY -B -m cl131.ledger --cache C/cache_probe --out C/out/ledger_probe --unitraj-root UR --bound-json bound_seed2.json \
  --checkpoint C/ckpt/<f> --checkpoint-sha256 <sha> --device cuda:0 --matmul-precision <D2> --batch-size 128 --store full < /dev/null
```
- 再执行一次同一命令，确认续跑时全部跳过（`skipped=16`）。
- 体积：每个前向 7,224 B + 约 150 B 元数据。16 个窗口约 1–5 万次前向【估计】，即 < 0.4 GB。工具在写入前自己检查是否超过 `/home` 剩余空间的 10%。

### B6（241 GPU）：短测速（标注"与种子 2/3 同机，不作正式测速"）

```
… PY -B -m cl131.speed --cache C/cache_probe --out C/out/speed_probe.json --batch-sizes 64,128,256,512 \
  --label "shared host with seeds 2/3; not the formal 7b-T measurement" … --windows probe_windows_h5.txt < /dev/null
```
- 不给 `--lw-summary`：dev 的 L_w 计数还没有，不做外推。
- 按 OOM 规则：批大小从小到大，第一次 OOM 即停止并记录。

### B7：取回结果

- `scp` 取回 `C/out/*.json` 和 `ledger_probe/LEDGER.jsonl`，账本分片只取回 SHA。
- 241 上 `C/` 下的文件保留，等用户决定是否删除。

## 2. 种子 2 结束后的正式运行（另行申请，这里只列顺序）

1. L_w 计数（第 2 项），只读场景即可，可以提前跑：`cl131.lw_report --counts-only`，在 243 上 CPU 运行。
2. 全量缓存（2,915 窗口，其中 2,132 个有张量）：B1 的命令去掉 `--windows`，约 15–30 分钟【估计】。
3. 7b-T 正式测速：GPU1 空出后，给 `--lw-summary` 做外推。
4. 账本：每个 checkpoint 一个输出目录；跨种子比较用 `ledger.align`。
5. 打分、预测器质量检查：要等登记修订定稿、用户给出解锁记录后才能运行（工具默认拒绝 dev）。

## 3. 账本体积估计（D1 / 停止条件"超过 /home 剩余空间的 10%"）

- 每个前向：`traj` 6×60×5×4 = 7,200 B，加上概率等约 174 B。
- dev 只有 2,132 个窗口有张量，平均 L̄ 未知（L_w 计数还没跑）：
  - L̄ = 20 → 约 0.63M 次前向，4.6 GB；
  - L̄ = 50 → 1.5M 次前向，11 GB；
  - L̄ = 100 → 3.0M 次前向，22 GB。
- 以上都是【估计】。上限是 /home 剩余空间（11-10 时为 5.56 TB）的 10%，约 556 GB，远高于上面几种情形。
- 如果改用 `--store xy30`，体积再降到约 1/5。
