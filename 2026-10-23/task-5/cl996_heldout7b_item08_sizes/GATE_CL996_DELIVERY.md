# 把关记录 CL996：7b 第 8 项实测

Tier 0 - 写错的代价是第 8 项预算用错数；恢复途径：按所列 SSH 记录重核，或再读一次。
Action: none
写于 2026-12-06 22:05，会话「留出线7b」。对象：报告 [C01]，回执 PASS [C02]；派发 [C03]。[N01]

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 报告摘要与回执 | 本机重算 [C01]；回执末行 [C02] | 相符，PASS |
| 执行会话 | 报告第 0 节 [C04] | 收件方写的是做 CL995 的会话，实际由「留出H5前提」执行；本件只读元数据，不依赖 CL995 的状态，接受 |
| dev H5、缓存、特征、三个账本的字节数 | SSH #6155 原始输出第 19–24 行 [C05][C06][C07][C08] | 与报告表相同；三个账本各 12,452,154,388 字节 |
| dev 场景与演练输出 | SSH #6156 原始输出第 18、21 行 [C09][C10] | 11,124,966,117 字节；演练 224,799,773 字节，与 CL968 记录相同 |
| 可用空间 | #6155 第 45、48 行 [C11][C12]；#6156 第 31 行 [C13] | 241 `/home` 可用 2,432,196,042,752 字节，`/mnt/evo` 54,508,478,464 字节；243 `/mnt/disk1` 3,505,644,904,448 字节 |
| 只读 | 报告第 1 节 [C14] | 服务器上没写文件（执行方自述）；三次 SSH 的请求摘要等于所发脚本 [C15][C16] |
| 账本动作行数：未得 | 头文件里没有行数字段 [C17] | 我从本机原件补上：CL165 验收记 dev 动作总数 1,688,922，逐窗公式不符 0 [C18][C19]。公式只用缓存元数据，三个系统共用同一缓存 [C20][C24][C25]，三个账本字节数也相同 [C05]，所以三个系统的 dev 行数都按 1,688,922 取 |
| GitHub 收到时刻：未得 | 本机没有 gh [C21] | 负责人 22:02 裁定不需要，记提交时刻 2026-12-06T21:20:48+08:00 [C22] |
| 多一次 SSH | 241 第二次只读头文件结构 [C14] | 在派发允许的补读之内 [C23] |

SUPERSEDED-OK q241.sh 同目录较新的 q241b.sh 是第二次连接只读头文件结构的另一个脚本，不是取代关系

## 2 结论

接受。第 8 项按这些读数定稿，另见定稿文件。[N01]

```claims
C01 | sha | T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md | 7ec7e12c170237960c378fd599650ba7b4a5b343c1468d9848ef5c346c8e4492
C02 | output | T5\cl996_heldout7b_item08_sizes\exec\CLAIMS_REPORT_CL996.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 7e28a8e2f3f1f75eb1f10546b70903566bda65da70723bb09a6aac61b23bda6c
C04 | output | T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md | regex 收件方不是本会话 | exactly 1
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 22 | contains "formal_s20261006/ledger; du -sb bytes 12452154388; files 2917"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 19 | contains "dev_cl133/h5_b1; du -sb bytes 23079347573; files 6"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 20 | contains "cache_v2; du -sb bytes 2357324640"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 21 | contains "features; du -sb bytes 1503751696"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 18 | contains "task_D_dev_anchors_2026-10-23_v1; du -sb bytes 11124966117; files 2919"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 21 | contains "out_h0_a; du -sb bytes 224799773; files 59"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 45 | contains "7937302376448 5425073938432 2432196042752"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 48 | contains "1967846068224 1893316837376 54508478464"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 31 | contains "15873632428032 12207961751552 3505644904448"
C14 | output | T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md | regex 服务器上没有写任何文件 | exactly 1
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\meta.json | 5 | contains "ad135bc9f8743b2f909f6ffe127ddd18704aa186e0fafa338419a20707854558"
C16 | sha | T5\cl996_heldout7b_item08_sizes\exec\scripts\q241.sh | ad135bc9f8743b2f909f6ffe127ddd18704aa186e0fafa338419a20707854558
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\stdout.txt | 19 | contains "<top>: dict, 7 keys"
C18 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 93 | contains "**1,688,922**"
C19 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 94 | contains "n_actions = 1 + n_occ + 14·L_w"
C20 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 76 | contains "/home/thsxw/cl131/formal_s20261007/cache_v2"
C21 | output | T5\cl996_heldout7b_item08_sizes\exec\records\gh_check_01.txt | regex gh in PATH: not found | exactly 1
C22 | ruling | T5\cl997_heldout7b_approval_package\OWNER_MESSAGE_2026-12-06_2202.txt | 2 | contains "反正就记`2026-12-06T21:20:48+08:00`就行"
C23 | line | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 50 | contains "可以再连一次补读缺的量"
C24 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 76 | contains "/home/thsxw/cl131/formal_s20261007/cache_v2"
C25 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 76 | contains "/home/thsxw/cl131/formal_s20261007/cache_v2"
N01 | nocode | gate scope and conclusion; values bound by the claims listed
```
