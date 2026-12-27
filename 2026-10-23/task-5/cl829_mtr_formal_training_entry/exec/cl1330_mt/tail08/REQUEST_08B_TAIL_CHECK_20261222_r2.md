# MTR WOMD 08：最后一次显卡检查不通过时怎么验收（申请草案）

Tier 1 - 判错会把有问题的 08 证书账本当成合格，或让两份证书顺序对照白等一天；原件不改，可按本件撤回并重新核对 [N01]。
Action: none

2026-12-22，原 MTR WOMD 执行端起草，交主线裁定。**本件不授权任何执行。** 未连服务器，依据是本机已有的代码和回执。08 证书账本（下称 08 C）正常关闭时，本件作废，按原流程走。取代同目录未交付的第 1 版。

## 一、请裁定三项

1. **口径。** 08 C 只在最后一次显卡检查处停下、其余全部通过时，允许用一次独立补验（08B）完成行政验收。原退出码 1 和失败标记永久保留并披露。
2. **08B 一次。** 在 139 原域、只用 CPU，按第三、四节执行。
3. **两份证书顺序对照（O_CERT）各换一个新号，各一次。** 08B 通过即视为 08 C 已完整验收。先 08，后 07，用原来没有用掉的额度 [C16]。

建议三项一起批，最好在 12 月 23 日 09:00 前。08 C 按近两小时的速度约在 09:31（139 时钟）生产完，之后还要回读和核对 [N02]。

## 二、会怎样失败

- **检查在最后。** 两臂生产、独立回读、数值核对、N4 和停机标记都通过以后，程序才查显卡，然后写关闭凭据 [C01][C02][C03]。
- **检查的是余量，不是结果。** 它要求空余显存至少 24,576 MiB，这是开跑前定的峰值 6,718 加余量 17,858 [C04]。连查两次，相隔 1 秒，不等待 [C05]。它之后只剩写凭据，没有计算。
- **能否通过取决于当时别人的占用。** 08 C 退出后会还回 6,444 MiB，换算如下 [N02]：

| 139 时钟，12 月 22 日 | 当时空余（MiB） | 08 C 退出后（MiB） | 与 24,576 相比 |
|---|---:|---:|---:|
| 03:05 [C06] | 24,779 | 31,223 | 多 6,647 |
| 05:25 [C07] | 17,899 | 24,343 | 少 233 |
| 05:33 [C08] | 24,779 | 31,223 | 多 6,647 |
| 07:01 [C09] | 18,001 | 24,445 | 少 131 |
| 16:55 [C10] | 至多 9,836 | 至多 16,280 | 少 8,296 |

- **不通过的后果。** 父程序写失败标记并以 1 退出，不写关闭凭据 [C11][C12]。两个顺序对照程序每两分钟检查一次，见到这个标记就会各自停止 [C13][C14]。07:01 的回执显示两份 O_CERT 都在等，额度未用；按票上的余量规则，08 C 结束前也不会再提前启动 [C09][C20]。
- **为什么需要裁定。** 科研（10）的现行记录写明，末检不通过时“保留原件和失败记录，不推定交还或重读” [C15]。O_CERT 的批准条件是 08 C“实退、完整验收、环境匹配” [C16]。

## 三、只有一种情形适用

08B 先只读行政文件判断停在哪里。下表第一行以外的情形，一律不继续，回报主线。

| 现场证据 | 判断 | 处理 |
|---|---|---|
| 退出码 1；失败标记为 ValueError、父进程 4021607；无关闭凭据；异常栈依次为 caller.py:14、control.py:106、site139.py:129、site139.py:117、pair139.py:16 [C02][C11][C12][C23][C24][C25][C26] | 只在资源余量处停下 | 适用本件 |
| 同在 control.py:106，但后续行号不同 [C02] | 卡号、驱动、票据或查询本身有问题 | 停，回报 |
| control.py 停在第 97 至 105 行 [C27][C28] | 前面的核对没有通过 | 停，回报 |
| 任一生产或回读的退出码不为 0 | 生产或回读失败 | 停，回报 |
| 异常栈不完整、没有退出码，或有共同停机标记 | 状态不明 | 停，回报 |

- 这几行的顺序和摘要已对照部署包核过 [C01][C02][C05][C17]。程序按行顺序执行，停在 106 行说明 97 至 105 行都已返回。
- 停下的那一行同时查显存、内存和票据期限。票据 12 月 30 日 13:31 前有效，可以排除；显存和内存分不出，因此只写“资源余量不足” [C04][C25]。另附事后读数，不当作原因证明。
- 异常栈只取文件名、行号、函数名和异常类型，不外传日志其他内容。

## 四、08B 做什么

新目录、新票据，只运行一次。不用 GPU，不重跑模型，不打开预测分片，不读标签。

1. 核对开始记录、放行件、代码包摘要未变，08 的父进程和生产进程都已退出。
2. 核对两臂各自的生产和回读回执：退出码均为 0，每臂 5,858 窗、3,150,786 个动作，两臂结束环境相同。主账 F 的凭据仍为已收的那一份 [C18]。
3. 用原核对程序原样再跑一遍 [C17]。原程序的核对结果只在内存里，停机后就丢了，因此不能只凭异常栈推断通过。这一步读两臂的索引和 5,858 份逐窗诊断。
4. 按原收货程序的口径核对 N4 汇总和各项计数 [C19]。
5. 写补验凭据，注明原退出码 1、失败标记摘要、停止位置，以及 `scientific_release=false`。

**通过条件：** 以上各项全部符合。任一项不符，不写凭据，不重试。原目录一个字节都不改，也不补写原来的关闭凭据。

正式运行前，先用合成数据走通实际入口，并确认下面四种情况都会被拒绝：异常栈停在 100 行；一份逐窗诊断的计数被改；已有关闭凭据或退出码为 0；失败标记的类型不同。

## 五、两份 O_CERT 怎样接上

- **只改接线。** 参照从原关闭凭据改为 08B 凭据；只认摘要完全相同的那一个失败标记；沿用已关闭的 08 O 和 07 O [C09][C20]。
- **先核旧号。** 两个旧程序都已实际退出，且没有建立证书目录。只要有一份已启动过，该份不换号，回报。
- **数值条件不变。** 仍为 highest 精度、原机原卡原权重，每份 148,468 个动作，另核 32 窗、11,603 个动作和末槽对照。
- **显存够用。** 每份按原计划要 12,288 MiB。按 16:55 的占用，两个外部程序不走也还有约 16,280 MiB，但只能一份一份跑。
- **互不拖累。** 07 等 08 那份实际退出后再开始。08 那份若只是自身失败，07 照常；若像是共同原因，07 也停下回报。
- **时间。** 按 08 C 现在每秒约 15.9 个动作推算，每份约 2.8 小时。241 上 06 那份的生产实测 102 分钟 [C21][N02]。

## 六、建议和备选

**建议按第一节批准。** 不通过的只是余量门槛。卡号、驱动和运行库在 08 C 生产结束时另有一次核对，并须与 F 完全一致 [C22]。O_CERT 开始前也会按自己的门槛再查一次显存。

**主要风险：** 这是对一项既定检查的例外，可能被当作先例。因此只限本号、只限第三节第一行，失败记录随结果一直披露。08B 若算出任何不一致，本建议即作废。

**备选：** 08B 照做，但要等卡上空出 24,576 MiB 才算通过。这样不需要例外，但不增加数值证据，要等多久取决于别人，且资源票 12 月 30 日 13:31 到期 [C04]。

**可以先试着避免：** 16:55 时另外两个程序占 9,432 和 6,785 MiB，都不在本账户的进程表里 [C10]，我不查也不动。如果负责人方便问对方，较大的那个在 08 C 收尾前结束就够；只结束较小的，还差约 1,511 MiB [N02]。

## 七、不变的和还不知道的

- 08B 通过也只是生产验收。07 科学验收仍未通过，三颗的科学锁和正式首读都不变。
- 08B 要多久没有实测。08B 和两个新号的代码还没有写；获批后先在本机写好，经差异独审再执行。
- 是否真的会不通过，要到收尾那一刻才知道。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\control.py | 100 | contains "diagnostics=reconcile(root)"
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\control.py | 106 | contains "if s=='08':gpu_idle(s)"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\control.py | 107 | contains "create(top/'CLOSED.json'"
C04 | line | T5\cl1330_keyan10\mt\decision08p\resource.json | 1 | contains ""margin_mib":17858,"mode":"shared","peak_mib":6718"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\site139.py | 7b03dfd59cd35751fe931c93b1caad27232d4f24c6f005f47f0f42a2ffd92c46
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139s08_collect08_handover_0704.out | 5 | contains ""last_free_mib":24779"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139s07_collect07_handover_0530.out | 3 | contains ""free":17899"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139s07_collect07_handover_0704.out | 5 | contains ""last_free_mib":24779"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139s07_collect07_handover_0704.out | 3 | contains "WAIT {"phase":"certificate_admission""
C10 | sha | T5\cl1329_keyan11\status\link139\k11d001_139.out | 05bb8943c9c497a350d1b7e4467956e6fd9e80c1532cd48ee9bffc5eb853dbb3
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\caller.py | 16 | contains "create(top/'HOLD'"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\launch.sh | 7 | contains "/EXIT"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s08\supervisor.py | 84 | contains "not os.path.lexists(p/'HOLD')"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\order139s07\supervisor.py | 86 | contains "not os.path.lexists(p/'HOLD')"
C15 | line | T5\cl1330_keyan10\mt\primary30\CURRENT.md | 29 | contains "保留原件和失败记录，不推定交还或重读"
C16 | line | T5\cl1330_keyan10\mt\primary30\DELEGATED_139_08.txt | 5 | contains "实退、完整验收、环境匹配"
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\reconcile.py | fb0f90c3edb74d59e8bc5d5ec324346d4dcc4d4dd093b8b3cd6700f28508aeb1
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\receive08\capture08.py | 62 | contains "0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439"
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\receive08\capture08.py | 6921b4dcac72d779e58fb6e668a6a9f611384e241d45cfd69b3c6d86733f704d
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\order139s08_collect08_handover_0704.out | 14 | contains "formal CLOSED fdac890182183c41c7342aedf2e8e90e93d8fc0e160df12191bd435855ef003e"
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10304_10.4.42.241\stdout.txt | 436a13ee4ba06fb6108eb88aaa331c75e30a0ed03846636781782f83a7796ec4
C22 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\pair139.py | 183 | contains "if cert:need(final==read(root/'formal'/'RUNTIME_END.json'))"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\caller.py | 14 | contains "request(s)"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\site139.py | 129 | contains "assess30(data['schedule'],query,GPU,initial)"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\site139.py | 117 | contains "need(room30(local,now,int(free),busy,ram,0,12288,0))"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\pair139.py | 16 | contains "raise ValueError('139 pair mismatch')"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\control.py | 97 | contains "f=close_arm(s,root,'formal',start,None)"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\overlay\control.py | 105 | contains "need(read(top/'START.json')==start and package==verify_package(s))"
N01 | nocode | 申请的风险与撤回方式，由正文说明
N02 | nocode | 由 tail08\numbers.py 从已保存的本机回执换算，输出见 tail08\numbers.txt
```
