# 28G AutoBot WOMD 菜单字段与对象名单

Tier 1 - 菜单行和轨迹标识错配会改变配对。核查普通源码，由原统计保管岗另核实物及历史绑定。
Action: none

1. **动作次序与索引。** 原生成器以 `(a_type, o_slot, i_index)` 顺序存账。S0 为 `(0, -1, -1)` 且居首。删除为 `(1, o_slot, -1)`，按已占用的非自车槽升序。合法替换为 `(2, o_slot, i_index)`，槽在外层、候选下标在内层。候选存在时要求原生槽已满，再枚举完整笛卡尔积。无候选就无替换行。内部原账本 `action_table` 投影的顺序是窗键、类型、剔除槽、剔除轨迹 ID、加入轨迹 ID。S0 的两个轨迹 ID 留空，删除的加入 ID 留空。评分写端另带 `i_index`，并用空字符串写缺失对象。C730 仅消费身份数组的第一个字段择类型和第二个字段比同槽，不能据它认定未用字段或原身份 JSONL 的完整序列化。[C03][C04][C05][C07][C08][C09]
2. **自车与名单边界。** 自车取场景元数据 `sdc_id`，与 provenance 的中心、槽 0 及同场景 H5 中心核对；删除和替换只触及占用的非自车槽，替换候选也不能是自车或原生列表内对象。重建全池时将原生处理的容量提高到至少内部轨迹数，从自车中心的全部历史有效行取 `order`，按 ID 去自车并独立核对非自车池计数。候选是这个池减原生占用集合，按轨迹 ID 的 UTF-8 字节排序；池的历史有效条件允许锚点无效的对象入池。候选下标因此不是全池中的次序。实际身份行可给出参与动作的非自车 ID。自车的轨迹 ID、截断前全池的原生顺序、历史及锚点有效性、截断和排除是否完整，须由同窗缓存及其上游 provenance 核证。[C07][C10][C11]
3. **物理编号与评分绑定。** `o_slot` 和 `i_index` 是窗内索引；物理轨迹标识用 `slot_ids[o_slot]`、`cand_ids[i_index]`。以同一完整窗键为边界，跨种子核对有序动作及实际轨迹 ID。沿用 28F 所定位的共序写出规则及 C730 接口。原配置将种子、原账本的 HEADER、INDEX、身份表摘要、缓存索引及索引所指分片绑定；正式读者按缓存场景键配对并从同一评分对象写有序动作与原评分。使用前由归口岗核三份实际身份行与各自同运行完成状态、产品清单、场景键及有序评分切片的对应。现有本机程序足以说明接法。本轮没有完整身份 JSONL 写出原件的授权核验、逐颗产品绑定或历史签收证据。[C03][C04][C05][C06][C08][C12][C13][C18]

代码定位为 `cl131/semantics.py:17–73`、`cl131/ledger.py:34–35,55–73,100–106,175–198`、`cl131/cache_build.py:168–186,207–241`、`cl131/native_rows.py:129–175`、`cl131/scoring.py:93–122`、`womdr/scoring.py:100–106,126–128`、`womdr/inputs.py:73–95`、`womdr/seed_main.py:238–252,265–270,315–332,346–347`、`womdr/writers.py:207–232`。C730 的消费位置为 `b2_item4b_01.py:370–392,399–407`。[C03][C04][C05][C06][C07][C08][C10][C11][C12][C18]

## 第零步、前提与扫描

28G 派发与相邻旁证摘要一致，旁证绑定已填时正本且末行为 `RESULT: PASS`。单独节录、核对纪律及第 07 版两技能均匹配，所读证据与派发理由相符。范围只含本机静核。[C01][C02][C14][C15][C16]

- 前提对应各段句末声明。第 1 项的普通源码只确证账本内部字段、原评分写出和 C730 实际消费的成员。第 3 项所需实际绑定待原统计保管岗核。
- 背景为 28F 派发，不重核旧偏移。工具为两技能、v4 和 v6，本次命令与产物范围见扫描。原 28F 停点保留。[C13][C15][C16][C17]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/DISPATCH_AB_MENU_KEYS_28G.md | 377d944fec5d0a4e4b5b87c0bbfb64263baf6b657aa89ee9b964eb1fd0824ece
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AB_MENU_KEYS_28G.txt | ee3fad0c1082cf9df0e4fd2cf50bc4a3cf5f99a14d142d29c323013196c2d920
C03 | sha | cl1329_keyan11/b2_1226/b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C04 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C05 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/scoring.py | 2b121c92a1979045b66646522fa6f2170fd6d62a777d334ac5ed7e196c850ea3
C06 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C07 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C08 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C09 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C11 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C12 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
C13 | sha | cl_mainline_coord_resume_20261226/takeover/DISPATCH_AB_WOMD_OFFSET_28F.md | 6b67d22df6e4629dcb0b862fe975b2e268b753b2e95d1a02b0a3f4fe54a9a34a
C14 | sha | cl_mainline_coord_resume_20261226/takeover/records/ab_scope_28g.json | 606ac1f7f143caaf30d6d4dd58cb0573af4854871d35bc1aec6018121c66aed6
C15 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C16 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C17 | sha | cl_mainline_coord_resume_20261226/takeover/ab_menu_28g/records/command_scan_28g.txt | 447954b366744e5a01aa64c56d15d9a76d1fd740ee9300e4907fa1a0be87559a
C18 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/writers.py | 6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba
```
