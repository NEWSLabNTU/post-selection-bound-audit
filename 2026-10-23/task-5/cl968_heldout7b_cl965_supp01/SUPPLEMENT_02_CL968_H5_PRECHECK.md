# 补充 02（CL968 只读前提）：原始数据根目录用 dev 自己的 146 个数据库文件定位，只报个数

Tier 1 - 只读，可重做；写错的代价是 7b 凭据第 9 项写错场景转换的数据来源；恢复途径是按本件所列原始输出重核。本件不放行任何构建、传输或留出输入的读取。
Action: run
写于 2026-12-05 17:35，会话「留出线7b」。收件方：交付了 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP01.md` 的会话「留出H5前提」[C01]。本件补充派发 [C02] 与补充 01 [C03]，其余各节不变。[N01]

## 1 对交付的处置

- 第 1、3、4 项接受：241 的 CL133 写入环境与 CL133 记录逐项相符（28 项）[C01]，转换入口与环境的摘要、版本已记下 [C01]。第 2 项停在“根目录是启动时命令行传入、没有写进文件”，停得对 [C01]。[N01]
- 241 脚本带旧过滤照原样发送：这是我的补充 01 里“照原样发送”与“过滤规则写进脚本”两句自相矛盾，错在我；它的输出里录制名为 0 [C01]，不要求补做。[N01]
- 第 3 轮打印的续跑输入分片名与录制名之后的数字区间（录制名已遮）：由「留出线7b」并入 7b 凭据第 12 项的同一条声明，你不需要再做什么。[N01]

## 2 第 2 项改用 dev 自己定位（只读）

1. 候选根目录照你列的三个：`data/raw/nuplan`、`extracted/nuplan-v1.1/trainval`、`data/extracted`（相对 `/mnt/disk1/thsxw/unitraj_av2_v1`）[C01]。[N02]
2. 从本机 `cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json` 取出 dev 146 段录制各自的 `member_path`（相对形式 `data/cache/<分片>/<日志>.db`）[C04]，写成一个只含这些相对路径的输入文件随脚本带上 243；这是开发集，不是留出集。[N02]
3. 对每个候选根 R，只报 `R/member_path` 存在的个数（0 至 146）与总数 146，不打印任何路径或名字。146 个全在的那个就是 dev 转换的根。若没有一个是 146，或不止一个，停下报告各自的个数。[N02]
4. 在确定的根下只计数：`data/cache` 下各一级分片目录的 `.db` 文件个数与总个数；分片名形如 `train_*`、`val_*`、`test_*`、`mini_*` 的照打，其余名字只计数不打印；不进入分片目录以下。[N02]
5. 同一根下的地图根：冒烟报错里的 `data/raw/nuplan/maps/extracted` [C01] 现在有没有 `nuplan-maps-v1.0.json`，只报有无。[N02]

## 3 约束（不变）

派发第 2 节与补充 01 第 3 节照旧 [C02][C03]：脚本带录制名过滤与服务器端自检，过滤规则在发送前写进脚本并记摘要；不打开切分清单；服务器上不写任何东西。SSH 经包装器 [C05]，先执行 `nvidia-smi` 与 `free -g`。交付：报告带声明块并过提交检查，放 `exec_h5pre\`，交付后停下。[N03]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900、CL949 与 CL966 派发
```access
READ   | pc  | T5\cl968_heldout7b_cl965_supp01\*
READ   | pc  | T5\cl133_dev_to_241_and_783\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\*
READ   | 243 | /mnt/disk1/thsxw
FORBID | 241 | *
FORBID | 142 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP01.md | 4911acc3848eba4a7e40389168fe14752767651e1f9c24f489194a5fe3c20db0
C02 | sha | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 6f94ee19e6f82723218d7af9681f61e89433f55242a25c899a0b17ed09d2b25a
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a
C04 | line | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 16 | contains "data/cache/train_vegas_1/"
C05 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的处置与记账安排；不是对代码行为的断言
N02 | nocode | 要做的只读项目，由执行方写脚本
N03 | nocode | 约束与交付要求
```
