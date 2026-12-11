# CL211 执行记录（进行中）

brief SHA-256：373bde7ef85a1ec5c2abcc7a41dfe7ac4af60c65e2fd9ff6fe8e0d5f441c0b31。

依据哈希全部通过，详见 bindings.json。远端冻结 base_dataset.py SHA c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 已核对。

原生 base_dataset.py 第 313 行 ret.update(scenario['metadata']) 将元数据写入 ret；第 318 行 only_train_on_ego 为 False 后，第 324 行在 tracks_to_predict 缺失时进入第 325 行 trajectory_filter。转换脚本仅删除 metadata 中 tracks_to_predict，保留其他字段。运行时通过 sys.settrace 统计原生 trajectory_filter 函数调用次数；不改原生代码。

run_repilot.sh 在解释器启动前 export PYTHONHASHSEED=0，OMP/MKL/OPENBLAS/NUMEXPR 均为 1，CUDA_VISIBLE_DEVICES 为空。独立运行 repilot_a 与 repilot_b 串行，无训练或评估。

首次 df 剩余 548,989,538,304 B。全量空间门使用 100 倍实测缓存与转换体积，加 8 个分片的缓存、转换和 native_work 作为保守临时余量，并保留 100 GB。训练时间仅以 batch=128、100 epoch、0.39 s/step 外推。

第一步尚未完成，不代表确定性、空间门通过；cache_v2 未启动。旧目录全部保留。
