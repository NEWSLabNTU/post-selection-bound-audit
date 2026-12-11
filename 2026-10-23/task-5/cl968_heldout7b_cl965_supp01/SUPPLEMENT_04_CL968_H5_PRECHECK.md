# 补充 04（CL968 只读前提）：查 `data/raw/nuplan/zips` 里的压缩包是否装着 dev 的 1273 个数据库文件，只读包的目录，不解压

Tier 1 - 只读，可重做；写错的代价是 7b 凭据第 9 项写错场景转换的数据来源；恢复途径是按本件所列原始输出重核。本件不放行任何解压、构建、传输或留出输入的读取。
Action: run
写于 2026-12-05 18:21，会话「留出线7b」。收件方：交付了 `T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP03.md` 的会话「留出H5前提」[C01]。本件补充派发 [C02] 与补充 01 至 03 [C03][C04][C05]，其余各节不变。[N01]

## 1 对交付的处置

- 接受：四个候选根下 dev 文件都是 0；项目根的 `data/cache` 里除了试跑缓存没有别的，可读性与符号链接都排除了 [C01]。脚本换成 r6 的理由已写在文件开头，判定规则与 dev 清单不变，接受。[N01]
- `data/extracted` 下那 19 个被名字过滤挡下的条目与 `extracted/nuplan-v1.1/trainval` 下的 2 个：名字带受保护词，按规则不进入、不探测，本件也不要求。[N01]

## 2 要做的（只读，不解压）

1. 列 `data/raw/nuplan/zips` 下的压缩包：文件名（经录制名过滤与受保护词过滤，nuPlan 公开的分片包名照打）、大小、修改时间、个数。[N02]
2. 对每个压缩包只读它的目录（`unzip -Z1` 或等价方式），统计其中有多少条等于 dev 清单 1273 个相对路径之一（`data/cache/<分片>/<日志>.db`）；只报每个包的命中个数、全部包的命中合计、命中的不同录制数（按录制序号，不报名字）。包内条目名一律不打印。[N02]
3. 同时报每个包的条目总数，以及以 `.db` 结尾的条目总数（只计数）。[N02]
4. 不解压、不写任何东西。若合计命中 1273 且 146 段录制全齐，压缩包就是 dev 转换的数据来源，停下报告；若不齐，也停下报告各项计数。[N02]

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
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP03.md | 79d226542f7aeddefe385c36c9963c16e6d63b79ec89de54e0ed6bd066d7179e
C02 | sha | T5\cl968_heldout7b_cl965_supp01\DISPATCH_CL968_H5_HOST_PRECHECK.md | 6f94ee19e6f82723218d7af9681f61e89433f55242a25c899a0b17ed09d2b25a
C03 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | eeca5674399e4ea62673f2c488cdad15b843d573044db61884bf293e56466b0a
C04 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_02_CL968_H5_PRECHECK.md | 29ede38987f246e3e078fca59f2a76eac734c354fbc3a76465ad2294f811c4d0
C05 | sha | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_03_CL968_H5_PRECHECK.md | 07cb1ab9317c980397a95008b763e528ac7b7c2ee48a13c08ebe233f94a5b780
C06 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本会话的处置；不是对代码行为的断言
N02 | nocode | 要做的只读项目，由执行方写脚本
N03 | nocode | 约束与交付要求
```
