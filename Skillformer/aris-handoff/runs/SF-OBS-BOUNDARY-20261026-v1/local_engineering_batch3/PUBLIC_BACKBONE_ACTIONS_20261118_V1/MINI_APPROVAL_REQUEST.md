# 待批准 · mini 三锚点逐字节比对

项目合同 SF-OBS-BOUNDARY-20261026-v1 r2。批准范围由 [MINI_ACTION.json](MINI_ACTION.json) 固定。动作 SHA-256 为 `bdbb2e8c08cb13d05cb359708e5d47fae7091869c7dee616b08d2054e70ba847`。可回复 `批准 mini bdbb2e8c08cb`。

## 范围

- 本机 WSL Ubuntu-22.04、CPU、一次尝试，执行硬时限 600 秒。工程角色 `MINI_ENGINEERING`。沿用历史请求绑定的一份 mini DB、一个 GPKG 及地图元数据，并在运行前按当前历史排除账本及正式角色名单重验父日志。
- 唯一父日志为 `2021.05.12.22.28.35_veh-35`。固定锚点的 lidar 时间（微秒）为 `1620859181200966`、`1620859186200035`、`1620859191200503`。
- 先只读三个锚点的 R03 采样包络内的 lidar token、lidar 时间和 pose 时间，核查全部历史、未来及相邻窗约束。每个包络是相对于锚点的 `[-2.15s, +3.15s]`。记录 ID 从既有回执绑定。随后为这三锚点提取 R03 历史自车及其他参与者、锚点姿态与交通灯、已批准向量地图的车道输入。未来的数值查询仅为 `nearest_grid_v3` 选中的每窗 30 行 ego pose 的 x/y，共最多 90 行。查询绑定 lidar token 和两种时间。
- 对同一次有限提取，R03 v5 内存存储路径与 AutoBot-Ego 转换路径独立比较记录、时间、坐标、掩码、float32 Y 与三个 q 的模型输入视图。旧 mini 回执用于固定 roster。转换通过证明同一份 R03 数据进入适配器后保持对齐。
- 任一窗口、记录、约束或字节不符，保留失败原因并结束。只在 `MINI_ATTEMPT1` 保存选择时间、Y 摘要、状态和计数。原始数组不落盘。范围限本次工程 pilot，涵盖 3 个已接触锚点及新增 90 行未来 XY。正式数据和 GPU 在本请求范围之外。

## 确切命令

```powershell
& 'wsl.exe' '--distribution' 'Ubuntu-22.04' '--user' 'thsxw' '--exec' '/usr/bin/timeout' '--kill-after=5s' '595s' '/usr/bin/env' 'CUDA_VISIBLE_DEVICES=-1' 'PROJ_NETWORK=OFF' 'GDAL_PAM_ENABLED=NO' 'OPENBLAS_NUM_THREADS=1' 'OMP_NUM_THREADS=1' '/home/thsxw/miniconda3/envs/wayformer/bin/python' '-I' '-S' '-B' '-X' 'pycache_prefix=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/PUBLIC_BACKBONE_ACTIONS_20261118_V1/MINI_ATTEMPT1/pycache' '/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/PUBLIC_BACKBONE_ACTIONS_20261118_V1/mini_alignment.py' 'bdbb2e8c08cb13d05cb359708e5d47fae7091869c7dee616b08d2054e70ba847'
```

执行先在 live policy 增加本动作专用许可，绑定上述完整 SHA，时效 30 分钟，仅一次尝试。直到收到明确批准才开锁。命令结束后立即关闭该项，并保留结果。批准本项只批准上述命令与数据范围。 [实现](mini_alignment.py) · [此前回执](../../mini_compat/RUN_20261029_01/summary.json)
