import re,sys
import claims as K
K.T5='../../../'
c=K.Claims(); P='cl1005_multi_object_autobot_dev/heldout_port/'; D='cl1183_gate_multiobj_womd_reading_and_heldout_prep/DISPATCH_CL1183_MULTIOBJ_HELDOUT_LABEL_FREE_PREP.md'
R1,R2=P+'records/H1_READONLY.txt',P+'records/H2_BINDINGS.txt'
S4='cl999_heldout_protected_build_prep/exec_build/cl999d/scripts/s4_241_main.sh'; CFG='cl1005_multi_object_autobot_dev/code/config_real.json'
RJ='cl999_heldout_protected_build_prep/exec_build/cl999d/REPORT_CL999D.md'; JE='cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/formal_join_review_20261209/join_entry.COVERAGE_RECEIPT_CANDIDATE.py'
A=c.line
h1=open('../records/H1_READONLY.txt',encoding='utf-8').read()
assert h1.count(' equal ')==12 and 'DIFFERENT' not in h1, h1.count(' equal ')
t=f'''# CL1183 停报 01：第 1 步全部相符；真实前向要用的路径不在访问块里，请补批 {c.sha(D)}

Tier 2 - 判错的代价：多读几处只读的环境与模型文件；恢复途径：都是只读，可随时收回 [N01]。
Action: none
写于 {{{{NOW}}}}，会话「多对象」执行会话。没有打开留出 H5，没有开标签，没有写访问记录 [N01]。

## 1 请统筹定的一件事

派发第 3 步要求用真实模型 {A(D,'真实账本、真实模型')}，访问块里却没有 Python 环境、UniTraj 源码、检查点和源码绑定文件；派发又写明碰块外路径要停下报 {A(D,'要碰访问块之外的路径')}。所以我在这里停下，请在访问块里补下面八行，全部只读 [N01]：

```
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
READ   | 241 | /home/thsxw/cl131/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt
READ   | 241 | /home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt
READ   | 241 | /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt
READ   | 241 | /home/thsxw/cl131/formal_s20261006/code/bound_seed2.json
READ   | 241 | /home/thsxw/cl131/formal_s20261007/code/bound_seed2.json
READ   | 241 | /home/thsxw/cl131/formal_s20261008/code/bound_seed2.json
```

- 环境与 UniTraj 源码就是建这三份账本时用的那两处 {A(S4,'PY=/mnt/evo')}{A(S4,'U=/mnt/evo')}；建账本的命令用了检查点和绑定文件 {A(S4,'--checkpoint "$B'.split('"')[0].strip())}{A(S4,'bound_seed2.json')}。[N01]
- 检查点与绑定文件的路径取自开发集多对象运行的配置 {A(CFG,'formal_s20261006/ckpt')}{A(CFG,'formal_s20261007/ckpt')}{A(CFG,'formal_s20261008/ckpt')}{A(CFG,'formal_s20261006/code/bound_seed2.json')}。三份账本头里的检查点摘要与建账本报告的登记值相同 {A(R1,'header 20261006')}{A(R1,'header 20261007')}{A(R1,'header 20261008')}{A(RJ,'20042 MiB')}。[N01]
- 不用显卡的核对（Q-2、Q-3）也要这个环境：系统自带的 numpy 是 1.21.5 {A(R2,'numpy 1.21.5')}，换一套数值库不能保证逐位相同，所以没有拿它顶替。[N01]

## 2 第 1 步结果（只读）

| 项 | 结果 | 出处 |
|---|---|---|
| 缓存 | HEADER 以 edccc2b6 开头，WINDOWS.jsonl 以 908f3340 开头，等于登记值 | {A(R1,'cache HEADER.json')}{A(R1,'cache WINDOWS.jsonl')}{A(RJ,'W/cache')} |
| 三份账本 | 头与索引等于登记值，也等于封存包里的绑定；各 4817 行、3139908 个动作；索引里逐窗分片摘要与封存包登记的 4817 个全部相同 | {A(R2,'20261006 per-window')}{A(R2,'20261007 per-window')}{A(R2,'20261008 per-window')}{A(RJ,'W/ledger_s20261006')} |
| 三份交接物 | 等于封存包里绑定的摘要 | {A(R2,'20261006 handoff')}{A(R2,'20261007 handoff')}{A(R2,'20261008 handoff')} |
| 封存包 a1 | 封存清单等于绑定值 52671643；清单列的 10 个文件全部相同 | {A(R1,'a1 seal_manifest')}{A(JE,'REAL_A1 = ')} |
| 封存包 v0/L | 清单等于绑定值 3b6b5bcd；两个文件相同 | {A(R1,'v0L manifest')}{A(JE,'REAL_V0L_MANIFEST = ')} |
| 供体映射 | 三颗都等于包内登记的摘要；无空池，不同供体 4062 个，最多复用 2 次 | {A(R2,'20261006 donor map')}{A(R2,'20261007 donor map')}{A(R2,'20261008 donor map')} |
| 窗口 | 4817 个，243 个车日，243 段录制 | {A(R2,'windows 4817')} |
| 留出 H5 | 只做了 stat：40520953665 字节 | {A(R1,'H5 40520953665')} |

- **账本的批次排法：** 批大小 128，精度 highest，全量存储 {A(R1,'header 20261006')}。每窗按“S0、删除、替换”的固定动作次序从头切成 128 一批，不同窗口不混批，窗口末尾不足 128 的单独成一批 {A(P+'ref/server/cl999_ho7b_decision/code_r3/cl131/ledger.py','Batches never mix windows')}。[N01]
- 没有做的：分片文件本身没有逐个重算摘要，只比了索引；每次读分片时程序会现场核对 {A(P+'ref/server/cl999_ho7b_decision/code_r3/cl131/ledger.py','ledger shard SHA mismatch')}。[N01]
- 资源：13:24 时 GPU0 空闲 21059 MiB，高于 8192 的门；/home 可用 1822372569088 字节 {A(R1,'0, 21059 MiB')}{A(R1,'/home      1822372569088')}。[N01]
- 原始输出：{c.sha(R1)}{c.sha(R2)}；取回的绑定代码 46 个文件与服务器摘要全部相同 [N01]。

## 3 预计完成时刻

若今天 15:00 前补批，预计 12-15 10:00 交付，补批每晚一小时就顺延一小时。这是我的估计：写程序、新读取器和验收计划约 6 小时，开标签前的正式计算约 2 小时，整链演练、必败情形和修复约 6 小时，其余是核对与写交付 [N01]。

## 4 自行修复

- 本机解包脚本的一个参数旧版 Python 不认，去掉后重跑；不涉及任何内容 [N01]。

'''
t+=c.block('我的判断、估计、请求与未做事项')
open('../STOP01_CL1183_ACCESS_PATHS.md','w',encoding='utf-8',newline='\n').write(t)
