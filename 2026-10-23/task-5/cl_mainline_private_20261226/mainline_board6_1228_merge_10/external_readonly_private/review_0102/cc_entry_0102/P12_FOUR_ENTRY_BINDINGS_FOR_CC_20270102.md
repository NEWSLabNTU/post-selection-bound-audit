# 补充 08｜给 CC-NODE_A 的四格入口复核索引

Tier 1 - 绑定错误会把另一棵树的验收当成本格通过。可以用同一底本和补丁复算。
Action: none

**只供复核。** 台北 2027-01-02。AutoBot、Wayformer 的原件在 NODE_A 核过摘要。候选值由两份原始补丁在内存按行套用得到，尚未部署。NDPNet、DenseTNT 只列原岗软件清单。文中路径是定位依据，不扩大补充 08 的访问范围。〔[C01][C02][C03][C04][C05][C06][C07][C08][C09][C11][N01]〕

## 树与入口

以 `K=cl1329_keyan11/primary_29a/p12_29h/link_h/29i` 表示相对路径。M 为 `K/next/measured_next.py`，P 为 `K/29j/packet_fields_j.py`，T 为 `K/29k/fast30p/train30p/training_j.py`。后两格 T 位于 `K/29j/training_j.py`。

- **AutoBot** 以 `/REDACTED/local_v2_05d082cc10ac07c63a99dd7b/` 为根。外层 `formal_evo_entry.py`，树在 `tree/`，入口 `cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/entry.py`。
- **Wayformer** 根为 `/REDACTED/local_v2_d483bfbdb740887bc857b078/`。外层为 [private receipt] 的内嵌 shell，入口 `cl1328_wf_origin/p12_29h/fit_h/29i/entry_i.py`。两格 M 只在第 239 行绑定的 AutoBot seed_main 摘要不同。保留各自底本。〔[C03][C08][C09]〕
- **NDPNet** `/REDACTED/local_v2_b4a27f2318c8c057dc2893e0/`。**DenseTNT** `/REDACTED/local_v2_9ad705d22560aead9bbbb653/`。两棵树和各自输出区均不进入。〔[C03][C06][C07][C08][C09][C11][N01]〕

## 分别复算的 SHA-256

AutoBot 取训练 r5，Wayformer 取训练 r5 的 T、P、M 三段再叠加取证 r2。r5 里的 AutoBot 专属入口和外层不向 Wayformer 移植。〔[C01][C02][C03][C08][C09][N02]〕 表中列摘要前 12 位，页尾按编号列完整 64 位。

| 层 | 读取时 | 对应候选 |
|---|---|---|
| 两格 T | `3eaf56ed1680` [C12] | `cd473b15ae91` [C13] |
| 两格 P | `2566e525fea3` [C14] | `d1fdb119ae76` [C15] |
| AutoBot M | `ce4991745467` [C16] | `420d8d05e905` [C17] |
| AutoBot entry.py | `9dfe1c24055a` [C18] | `f08078dd2f9d` [C19] |
| AutoBot formal_evo_entry.py | `298cc6fa3913` [C20] | `bafef315fbad` [C21] |
| Wayformer M | `880415faaa74` [C22] | `838bde14a7b3` [C23] |
| Wayformer entry_i.py | `85c44fd87320` [C24] | `bc51f93a3059` [C25] |
| Wayformer 外层原文 | `04305ae89181` [C26] | 两补丁均未改。按 [private receipt] 第 258–272 行、LF、末尾无换行计 |

仅取证的 Wayformer M 为 `90ef5631e1e9` [C27]，仅训练为 `6a2610b44ea3` [C28]。二者都不能当合并值。若在 AutoBot 的隔离副本也更新未使用的 Wayformer 入口指针，须顺次重算 M → entry.py → 外层，结果分别为 `44ad9580804f` [C29]、`8abf2c5bcd2c` [C30]、`b9402d92fa8f` [C31]。这一变体与表中训练单补丁分开。旧 CODE_MANIFEST 和 Wayformer 旧 plan.code 只对应原件。取证 r2 用 [C02] 的未脱敏字节。〔[C01][C02][N02]〕

**两格仅对摘要**。原 T 和 P 均与上表原版相同，M 均不同。未向下列入口套补丁，无新版本值。〔[C06][C07][C11]〕

| 格 | 外层与模型接口 | M |
|---|---|---|
| NDPNet | owner_bridge.py · start_production `3435b476b660` [C32] → start_n.py `00bc255aaef9` [C33] → engine.py `d8067c07c7aa` [C34] | `6ce3b93674f1` [C35] |
| DenseTNT | launch_dense.py `457dc7fb5bcc` [C36] → batch_n.py `3e95565e9065` [C37] | `7a45a3648521` [C38] |

## 第六项与替身入口

**完整回执**在 `/REDACTED/local_v2_6debbfb53f10bd7a235ae9f0`，SHA-256 `262aa2ea816a` [C39]。同目录 original.py、candidate.py 分别等于表中 T 两列。四个世界共 60 折，未过项从 88 降为 0，权重与预测不变。程序只走到训练核验，不含分带、机制尾段或正式写出。〔[C04][C05][C10]〕

**已存最小人工例**。以下是 31I 原有的两条续算入口，仅供在已有获准副本中辨认或复现。需配套 ready_31f 底本、aim_31f 同名覆盖、原人工输入和 accept16。原文件在 T5 的 `cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/`。不直接运行原装配脚本。〔[C40][C41][C42]〕

```sh
py=/REDACTED/local_v2_53db598b6605cba2cb2c1dc6
v=cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/verify_fields_j.py
"$py" -IB -u "$v" Wayformer continue
"$py" -IB -u "$v" AutoBot continue
```

上述命令各自从 artificial(live_each=2, shift=1) 经 AB 替身世界、三颗五折、finish 到 profiled。这里的 AB 是世界名。文件开头明确排除了首读件、Cursor、补充 04、正式写出与工人通道。第 5 项若要求走到最后一次写出，不能以这两条命令的成功替代。〔[C40][C41][C42]〕

**正式顺序对照**。先在获准的隔离副本用原有替身材料。不能从真实启动行运行。原两外层都没有可直接启动的纯替身选项。若没有现成的隔离供给，按补充 08 第 5 项记录未走通。不得为此取真目标、原首读件、旧授权或打开受保护目录。〔[N01][N02]〕

1. AutoBot 原顺序为外层 → entry.run_autobot_entry → prestart(8) 与 Engine31H2 → 三颗替身首读与原序抽号 → run_autobot_mechanism → 按 06、07、08 依次 run_seed 与同一 hook → hook.finish → packets.receive_summary。原 seed_main 固定传 real。check_ji.py 的 through_training 只对应其中训练段，不能直接重跑它来代替完整写出。
2. Wayformer 原顺序为 launch_NODE_A → prestart(8) → 三颗替身首读缓冲 → keeper.run_NODE_A → 原 schedule 和 Engine31H2 → wayformer_31f → 同轴替身 bank → prepare → mechanism → writer.write → receive_summary。旧 measured_next.wayformer 只走模拟分支。外层原行丢弃标准错误，取证 r2 新增 failure.json，旧行不提供私有错误流。
3. 完整路径仍需每个世界三颗五折和原 2,000 抽。单窗例仅查单臂数学，不能代替上述输入。现有第六项目录未提供两格全链替身启动行。〔[C08][C10][N02]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\AB_TRAINING_PROOF_r5.patch | f2c39c06f7c957d74cd48da53370186fb61d9abf37b83f2469c5ea81c0f23e2e
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_2133\CC_NODE_A_WF_P12_BING_PROPOSED_r2_20270101.patch | e7e3b93eaeaf69682f6c38934c8b0ddc3ff6d9864ab70fa7b9570922d9ebc058
C03 | sha | WITHHELD_INPUTS/record_v2_cb5c72cc3615d1b7fe47cef0 | b86fbfbe32049ec6dda82bbe238b26dbb0a7e193501e77330c0eae49a219a7e3
C04 | sha | WITHHELD_INPUTS/record_v2_cfdd22bd5a9d47060c2dbedd | 4b22955c1060ce5977d0ec71ae71e5d271f18d09ffc886c901a3a4fb991d980e
C05 | sha | WITHHELD_INPUTS/record_v2_275521dd4b58e7cd6ed0c0c7 | 27679fb22b1175964673f7c42f4abdf3a530614677b4771772c892d83aa8466b
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\first_read\r2\SOFTWARE.tsv | 64ba0a32ac248f14b0b92d84d3d31444652e6e68bf9b7130a131154c8f620c29
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\issue_f029\SOFTWARE.tsv | 2bf97a15f8ba9870625e0f10a347b37bb0082b010b52424c8029978d9ce7e7c0
C08 | sha | WITHHELD_INPUTS/record_v2_35518b590143d940003f9de1 | 44de1a45637d41fbc7e38e748f80c1b698c028321a0ba442bda09907a9304ba6
C09 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\CODE_MANIFEST.json | 63386c1710ab2cf3e14d4d481d6cc552047c7abb04013708e194cb18f704a83b
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\second_use_r5_interface\p12_ab_31f_20270101\evo20_r5\acceptance_ji\expect_ji.json | 64207610d826fd42fb38c1b9f4c3b3ef0c6f454859d77690bf9e85b8f026450d
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\8D522A0732031C8BD3B5\P12_ND_WOMD_0101_01.withheld-request | 00488289141940e3b16e7538d4c246f133f9c02ac60666d13359bf49e3fc9652
C12 | output | WITHHELD_INPUTS/record_v2_cb5c72cc3615d1b7fe47cef0 | regex 3eaf56ed1680941c133bfb099ef8bfdd9d28024adf0e58e3cbc7420d513c8c2a | exactly 2
C13 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^T\.r5 cd473b15ae9175d1b3d78762a2caf4b2ff2e4cbf046f5a5c039c9fe5448ee32b$ | exactly 1
C14 | output | WITHHELD_INPUTS/record_v2_cb5c72cc3615d1b7fe47cef0 | regex 2566e525fea340c2e40d15edd4802ee840f90ebc6e9e39a05e1e14377bfb7e0c | exactly 2
C15 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^P\.r5 d1fdb119ae76f5388ea5dc033731f11ea64872b72a1fbe85ec2ab116c76f0358$ | exactly 1
C16 | output | WITHHELD_INPUTS/record_v2_cb5c72cc3615d1b7fe47cef0 | regex ce4991745467031decf98dd34c87546da524fa46fd53b270586cfd9ebf510eb1 | exactly 1
C17 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^AB\.M\.r5 420d8d05e905bc1c3fdd07c95ab12119c766c5dfbd5fe2eac5c23323c80d2446$ | exactly 1
C18 | output | WITHHELD_INPUTS/record_v2_cb5c72cc3615d1b7fe47cef0 | regex 9dfe1c24055a4ac5f49b266b3c82546b221348302a924031b9bad824739b1edf | exactly 1
C19 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^AB\.entry\.r5 f08078dd2f9df1985b0bdbe78e08e4281bfcec779368745467d74b85769462ca$ | exactly 1
C20 | output | WITHHELD_INPUTS/record_v2_cb5c72cc3615d1b7fe47cef0 | regex 298cc6fa39135207253dff9e3530cf9c9c6070c91c80f7b5b07f1dc152feffd4 | exactly 1
C21 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^AB\.outer\.r5 bafef315fbadf9c7a4daf937a64b46661a17b7e217258d7959e206c59715648c$ | exactly 1
C22 | output | WITHHELD_INPUTS/record_v2_cb5c72cc3615d1b7fe47cef0 | regex 880415faaa74f69fc32d97e415bdd6972cacd2e5a400bc764fcda46c1d03e360 | exactly 1
C23 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^WF\.M\.combined 838bde14a7b35657a4383d62a3b572f131ca980c9a0822d29576a90167a0fc0f$ | exactly 1
C24 | output | WITHHELD_INPUTS/record_v2_cb5c72cc3615d1b7fe47cef0 | regex 85c44fd87320fb05cdabd2cb117454b0910626fcbb5f1f9bf0d5887b1f66afe8 | exactly 1
C25 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^WF\.entry\.r2 bc51f93a305931de93da11782f64ec0804e6246e6a85ac3911f735fd2a9323a3$ | exactly 1
C26 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^WF\.shell 04305ae89181acb7cf143fc11221cfdfc36a6d49be6687cacaa5c73d762e791a$ | exactly 1
C27 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^WF\.M\.r2_only 90ef5631e1e97da037bac4313fe4522a1fa4382201493a392f3ee5a6eb08a413$ | exactly 1
C28 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^WF\.M\.train_only 6a2610b44ea396e4c05d8ee7246e16d5f77308c00019f3fba923c3a9d87ef329$ | exactly 1
C29 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^AB\.M\.both 44ad9580804f5b357e65a3a75771006d9cafc2373bf021bd847dd47a44202a99$ | exactly 1
C30 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^AB\.entry\.both 8abf2c5bcd2c2b0c3baa157045dbf2fb7ec913018e1c0cdda3c5cb675d83e938$ | exactly 1
C31 | output | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\external_readonly_private\review_0102\cc_entry_0102\SHA256_ENTRY_VERSIONS_20270102.txt | regex ^AB\.outer\.both b9402d92fa8f4b0a84eeafcaf3be22fef32ee828a43da1ae5889ba3d735826da$ | exactly 1
C32 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\first_read\r2\SOFTWARE.tsv | regex 3435b476b6607dc43505a89548f99ff3d6a03efe4afc291025178403dcdf984c | exactly 1
C33 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\first_read\r2\SOFTWARE.tsv | regex 00bc255aaef920c06c7bfd163dc87d683f670f520897b27c974059d4f981fe92 | exactly 1
C34 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\first_read\r2\SOFTWARE.tsv | regex d8067c07c7aab726a8c7371ee9851ac17704f16d564a82ca239934d1007778d4 | exactly 1
C35 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\first_read\r2\SOFTWARE.tsv | regex 6ce3b93674f1384e6a318a3acbf9caaa06087624abddb1c6a22d316c244b2935 | exactly 1
C36 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\issue_f029\SOFTWARE.tsv | regex 457dc7fb5bcce27b83f3b8218720f73d8ceb25aa5b8140b74c0959f5ba6b5ce8 | exactly 1
C37 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\issue_f029\SOFTWARE.tsv | regex 3e95565e9065f7a3e20389b899bfbb6d4f3f56dfb1c7cce294d149ba9df0c8b4 | exactly 1
C38 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\issue_f029\SOFTWARE.tsv | regex 7a45a3648521b730144c7e34d033c751d035d11c691cf693b4dee809a56dfb98 | exactly 1
C39 | output | WITHHELD_INPUTS/record_v2_cfdd22bd5a9d47060c2dbedd | regex 262aa2ea816a9f0649e1d01c855dba7abd6a53e6c83de62881555768c1641110 | exactly 1
C40 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\verify_fields_j.py | 2edeaa536a18de0f4e051b495a2fb65f7a932d2e1db36bb8893df471f06b9202
C41 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\REQUEST_NODE_A_FIELDS_31I_continue.sh | afa13b8736cb8aafe89454b03e43ca85377cdbf4b20e5a5ce383ec2cc836eb93
C42 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\artificial_i.py | 993a976f67d8259aff808ec8e89f8daf78c2c7616b0a926fd5566f0859082b11
N01 | nocode | 负责人仅要求交接已有程序与路径。DenseTNT 根据原岗的发布记录。两格托管树仅用清单。
N02 | nocode | 逐段核对上下文并在内存合并，未部署或运行。外层摘要是 shell 实参的摘要，未计传入值。正式代码条件据两入口与调用函数。未认定存在已获准的全链替身命令。
```
