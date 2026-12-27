# 放行：NDPNet S5 新号 E9-S5-125705-p01

Tier 2 - 若有错，白跑至多 64 小时 CPU；换新号可重跑，换号要负责人批 [N01]。
Action: release outer5.py entry5.py

写于 2026-12-22 20:54，统筹（Claude 会话）。收件：科研（11）。先调用 research-core。

## 一　结论

移植核收通过，放行 p01。**先探一次路，通过后直接起，不用再问我，也不用再问负责人。**

- 负责人三项授权 [C01]，绑定四处提速文件在内。连带的绑定（`projection_bindings.py`、`main.py` 清单、`dev35.tar.sha256`、`code.json`）是同一件事，一并认可。
- 包：`4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952` [C02]。我重算了包内全部 102 个文件，都与清单相符；旧包正是原 S5 在 241 上用的那一份 [N02]。
- 我用自己的脚本比了三份结果：旧码串行、新码串行、新码三路，107 组和归约全部相等 [C03][C04][N02]。
- 提速文件与 DenseTNT 正式 T1 那棵树逐字节相同 [C05][C06][C07][C08]。
- 真实步骤表 [C09]，证据表 [C10]。

|项|值|
|---|---|
|根目录|`/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01`|
|三路分桶|A=[1,4,5,6,7,8,9]，B=[2,10,11,12,13,14,15]，C=[3,16,17,18,19,0]|
|总上限、尾段、放大系数|230,400 秒、7,200 秒、1.25|
|每进程内存上限|20 GiB|
|CPU|起跑时挑三个空闲核，避开 a02 的核|
|`owner_sha256`|填本件的 SHA-256|

## 二　附录戊要补的一处

除了根和 `admin/`，还要建 `restricted/` 和 `restricted/packets/`，都是 0700。守卫查前一个 [C11]，记录器查后一个 [C12]。后一个缺了，空跑照样通过，正式起跑才停，而那时外层已经占了退出记录的名。起跑前把四个目录的属主和权限列一次。

## 三　先探路，约几分钟

241 上还没有走通过的是：独占记录、句柄检查、隔离、外层退出记录。正式号只有一个，所以先用 `E9-S5-125705-p00` 的临时根走一遍 [C09]。

- 同一个包，同样的四个目录，三路都走外层启动，走到隔离完成就停。可以用包外的小程序在绑定输入之前叫停，包里一个字节不改。
- 不读十件输入的内容，不起任何一组。
- p00 只是探路，不算新号，也不产生结果。目录留着，不删。

|要成立的|该拒的例子|
|---|---|
|三路都走完独占登记、句柄检查和隔离|隔离以后去读清单外的一个文件，必须被拒|
|隔离以后还能读另两路的状态和结果包目录|隔离以后新建文件，必须被拒|
|外层写下退出码、用时和峰值内存|同一路再起一次，必须因占名被拒|

探路不过，属于接口问题的由你直接修：只限 `entry5.py`、`outer5.py`、`rec5.py`、`bridge5.py` 四个文件。修完重跑本机那 24 项和探路，都过就用新包摘要起 p01，把差异和新摘要一起报我。`lanes5.py` 的分桶、顺序、首组判定，以及包里其余文件，不能动；要动就停下问我。

## 四　起跑和回报

1. 探路通过，建 p01 四个目录，三路空跑，都 `dry=ok`、`compiled=true`、组数 36、36、35，就正式起三路。
2. 起来后报一次：三个进程号、三个核、开始时刻。
3. 三路首组都跑完后报一次：`decision` 记录里的首组秒数、预计总时长、峰值内存。任何一路判超过 64 小时，三路停，报我。
4. 运行中断或报错：留全部记录，不重试，报我。换新号要负责人批。
5. 跑完先报退出码、组数和 `E9.json` 的摘要。结果由原端核收，读数不外传。

## 五　S5 跑着的时候

把 T1 入口备好，S5 一收就能接。只在本机用自造数据，不接标签。

- T1 换用同一批提速文件，按你附录己列的七处绑定改。**这一步必须做**：正控和 T1 用同一套读取程序，正控才能给 T1 作证。
- 首读一次交回的字段：照 DenseTNT 这次的清单 `sumx2.py`，再加逐窗出手标志。出手标志的写法问「主线总表（二）」 [C13]。
- 核收程序改成认三路退出码加 20 份桶登记，交我看一次。

## 六　其余

- 08 C 继续每小时只读看一次。
- DenseTNT 汇总导出这件已核：行政记录 12 项相符 [C14]。两份先验的 C_eval 是否就是负责人的原意，由「主线总表（二）」答。
- 普通工程问题自己解决，事后记录。其余照核对纪律 v4 [C15]。

```access
READ | pc | T5\cl1333_ndp_s5_release
READ | pc | T5\cl1329_keyan11
WRITE | pc | T5\cl1329_keyan11
READ | 241 | /home/thsxw/womd_recv_v1/ndpnet
READ | 241 | /mnt/evo/thsxw/cl1137_reader_real_inputs
WRITE | 241 | /home/thsxw/cl1330_ndp_s5_E9-S5-125705-p00
WRITE | 241 | /home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
FORBID | 241 | /home/thsxw/cl1330_ndp_s5
```

```claims
C01 | sha | T5\cl1329_keyan11\ndp_s5_port\ORDER_OWNER_NDP_S5_241_20261222.md | b821197412cfd26830277e8df5607dd09b2edb1352ad356f034b5a7db3bba6f5
C02 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\FILES.json | 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
C03 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\checks_r2\P1_ref_old_vs_ref_new.txt | 3 | contains "equal rows: 107"
C04 | line | T5\cl1329_keyan11\ndp_s5_port\runs\f4\checks_r2\P1_ref_old_vs_L3.txt | 3 | contains "equal rows: 107"
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\menu28.so | ac6ce0125627f3d97ac9b668ba06835c26aca2f92cea1a2be0e006194104a459
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\draws.py | edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C09 | sha | T5\cl1333_ndp_s5_release\WALK_NDP_S5_P01_20261222.md | 63e06d6a3effedfe895ca2803eebf46b02194057bc943960384d399b64a0976c
C10 | sha | T5\cl1333_ndp_s5_release\EVIDENCE_NDP_S5_P01_20261222.md | 24f521133e9b904fec9eeda6ba81cb7e93a21e29ff774f12428d713b9b5ca482
C11 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\site_entry.py | 62 | contains "root/'restricted'"
C12 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\rec5.py | 50 | contains "self.packets.is_dir()"
C13 | line | T5\cl_mainline_claude_takeover_20261222\HANDOFF_COORDINATOR_20261222.md | 53 | contains "NDPNet 的 T1 入口在首读前要补上逐窗出手标志"
C14 | line | T5\cl1329_keyan11\dense_t1_sum\admin_sum2_10485.txt | 14 | contains "RESULT: PASS"
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C16 | exec | T5\cl1329_keyan11\ndp_s5_port\nl04\code\outer5.py | 3f9f711c46c1e502edca8c2c018b3b97fd89b425e0c589586a29928c744354dc
C17 | exec | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 569874b5b25283fdc7aa5dff11769518995f5de36cc58d9b28b8bc77802031c4
N01 | nocode | 分级说明
N02 | nocode | 统筹自己的核对：清单逐件重算、原 S5 启动回执 10360 至 10364 里的包摘要、三份摘要文件逐组比较，都用脚本做
```
