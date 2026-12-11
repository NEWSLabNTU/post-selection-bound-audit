# 补充 03（CL968 只读前提）：加项目根为第四个候选根，并查候选根是否可读；`test` 分片名可以打印

Tier 1 - 只读，可重做；写错的代价是 7b 凭据第 9 项写错场景转换的数据来源；恢复途径是按本件所列原始输出重核。本件不放行任何构建、传输或留出输入的读取。
Action: run
写于 2026-12-05 18:00，会话「留出线7b」。收件方：交付了 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP02.md` 的会话「留出H5前提」[C01]。本件补充派发 [C02] 与补充 01、02 [C03][C04]，其余各节不变。[N01]

## 1 对交付的处置

- 停下是对的：三个候选根下 dev 文件都是 0 [C01]。[N01]
- 补充 02 写“每段录制一个 member_path、范围 0 至 146”是我没有先打开 dev 清单就写的；清单里 146 段录制共有 1273 个不同的数据库路径 [C05]。你改为带全部 1273 个路径、按录制序号报两种计数，判定规则仍用“全部文件都在的录制数为 146”，这个改法我接受。[N01]
- dev 路径随脚本存进本机 SSH 记录目录：这是开发集，不受限，记录在案即可。[N01]

## 2 继续要做的（只读）

1. 用同一份脚本（`r5b`）加第四个候选根：项目根 `/mnt/disk1/thsxw/unitraj_av2_v1` 本身 [C01]。判定规则同补充 02：只有一个根的“全部文件都在的录制数”等于 dev 录制总数时，它才是根。[N02]
2. 同一次调用里，对四个候选根各报：根目录本身以及其下 `data/cache` 是否存在、是否可读（`test -r`、`test -x`），以及 `data/cache` 下一级条目中符号链接的个数与普通目录的个数（只计数）；符号链接指向哪里，只报指向路径的前两级目录名，不报其下内容。[N02]
3. 找到根之后照补充 02 第 2 节第 4、5 条做分片计数与地图文件有无；分片名 `test` 与 `train_*`、`val_*`、`test_*`、`mini_*` 一样照打（这是 nuPlan 的公开分片名，不是录制名）。[N02]
4. 若四个根都不是 146：停下报告各自的两种计数与第 2 条的读数，不再试别的目录。[N02]

## 3 约束（不变）

派发第 2 节与补充 01 第 3 节照旧 [C02][C03]：录制名过滤与服务器端自检，过滤规则发送前写进脚本并记摘要；不打开切分清单；服务器上不写任何东西。SSH 经包装器 [C06]，先执行 `nvidia-smi` 与 `free -g`。交付：报告带声明块并过提交检查，放 `exec_h5pre\`，交付后停下。[N03]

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
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP02.md | f060344536e06b4571c936e9b4b155ca63c180271112e7ee1fd664621bdf898f
C02 | sha | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 6f94ee19e6f82723218d7af9681f61e89433f55242a25c899a0b17ed09d2b25a
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a
C04 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL968_H5_PRECHECK.md | 29ede38987f246e3e078fca59f2a76eac734c354fbc3a76465ad2294f811c4d0
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\make_r5_01.txt | 1 | contains "distinct: 1273 (expected 146)"
C06 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的处置与我自己的错；不是对代码行为的断言
N02 | nocode | 要做的只读项目，由执行方写脚本
N03 | nocode | 约束与交付要求
```
