# AutoBot P12 29K 域内准入增量与 AB29K01 调用

Tier 1 - 本机新程序和人工核对，现场由统筹另发。
Action: none

## 第零步和可安装件

29K 派单及 29J 前件的相邻 PASS、填后摘要、本人原话及 v4 均核对。新源、入口和壳共三件，装入同一站根 `/home/thsxw/cl436_womd_reader/p12_29j/29k`。tar 只含这三份普通文件，原 t5 的 51 件、原壳和 C4513 原入口保持原绑定。安装文件名、摘要和包分别见 C10 至 C14。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]

指定 `attempts/AB29K01`，统筹另有 `admin_AB29K01`。部署核回和确令前，C15 只作待核的审批正文。确令后将这些原字节放为 `29k/AB_29K_RELEASE.json`。其摘要在任何原域输入打开前已固定，只绑定用途、格、主机、号、签发配置与清单、29J 安装清单和三件新代码。没有工件读取后产生的自批凭据。命令参数的摘要由统筹从批准件独立给出。[C01][C10][C11][C12][C13][C15][C16][C17][C18]

```sh
/bin/sh /home/thsxw/cl436_womd_reader/p12_29j/29k/launch_ab_29k.sh <release_SHA256>
```

## 原窗、逐件资格与实际调用

- 静态先核签发配置、代码清单和原 29J 清单。缓存只打开经本令点名的 `WINDOWS.jsonl`，原写端给出封闭行字段。核锁定全件 SHA 后才解析，缓存的路径字段不作后续任何打开来源。正式首读同摘要的折、历史表、三份 INDEX 和动作身份逐项比对原窗的 `scenario_id/window_id`、`superset_index` 和顺序。锚标识是在内存原样编码这对已核的原键。通用消费者只将该对用于身份，仍以原第一颗 S0 构造四世界并让同窗三颗共用目标。[C01][C10][C16][C17][C18][C19][C25][C26][C27]
- 首读锁定的原 CL250 头、索引与身份按整件 SHA 验后解析。两份原转发程序均把同一个工具摘要固定在原入口，三颗 HEADER 均须同值。分片的角色与路径从原账目录和已验 INDEX 的唯一相对名确定，整件 SHA 先验，然后核 NPZ 封闭列。原 CL250 生产定义给出完整预测与身份字段。CL279 原写端给出历史、原折与前两颗 S0 的封闭写法。仅当这些原身份链成立才打开，第三颗旧 S0 排除。第三颗仍从同次已验原账缓冲按原列与原格式重建，只有原签整件摘要相符才进入现有解码器，不落盘。[C01][C10][C16][C17][C19][C20][C21][C22][C23][C24]
- 本号壳在原隔离解释器中调用 C4513，子进程继续使用一次原岗 `read_ab` 和一次同格原计算。禁卡、禁缓存、线程池各一及禁 core 沿前件。结果由原域 owner 进程单份持有，外监督照原实退后收原行政计量。本岗未加进程或者资源监测。[C01][C06][C08][C09][C10][C11][C12]

## 写出和首轮验收

写入是 `attempts/AB29K01/START.json`、`attempts/AB29K01/OWNER_RETURN.json` 及 `admin_AB29K01/CL436_INPUT_ADMIN.json`。本岗行政副本只有格、阶段、固定原因码与按种子和角色的打开次数，域内保留。正常标准输出沿 C4513 的阶段、耗时、树峰值、漏测和终态范围。新增文件使用排他检查，原有两个标记规则、C4513 钩子和统筹行政监督保持原样。若放行或软件绑定在占位前失败，未进入本号。统计范围里不传原路径、逐窗、敏感指纹或异常正文。[C01][C08][C09][C10][C11][C28][C29][C30]

十二项新增人工核对首轮通过，退出 0 且标准错误空。正例分别验双键原锚、20／36 两支持、20 次互异实物替身打开、第三颗内存重建；改一个 INDEX 轴或一颗工具摘要都止于首个分片之前。同摘要人工混入额外 NPZ 成员也拒绝。人工 common 错误留下原因码和阶段，不回传字符串。未重跑原 29J 验收，未启动真实格。实际站端还待统筹逐件核部署、实际资源门、外部批准及精确命令。[C01][C28][C29][C30][C31][C32][C33]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_METER_FIRST_29K.txt | 6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C05 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_29k.json | d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f
C06 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C07 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/HANDOFF_AB_FIXED_29J.md | 36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64
C08 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/CLAIMS_HANDOFF_AB_FIXED_29J.txt | df719796e89190da97483ed3803f73202a74b21868420fc142b5928db4701d66
C09 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/worker_ab_29j.py | 92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3
C10 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/source_ab_29k.py | 1f5e2de3f049f1781804e69cd0e39f7c33d375b4b65d05dfb76d3ee8dccf55cf
C11 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/worker_ab_29k.py | 513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a
C12 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/launch_ab_29k.sh | b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b
C13 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/AB_29K_OVERLAY.sha256 | 7bba5680230065f279189593c88081b771aeb796018a66069c4d4c22604e6707
C14 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/AB_29K_OVERLAY.tar | 025f8a171915b718f2f6329169b4986e6887b849a36c4b65c59bbf2107851a81
C15 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/AB_29K_RELEASE_REVIEW.json | 8d3aeca61e607c096f6c56d19e60b1d0f3c1196b9c9ee9c7fbfd62eed452abd7
C16 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/config.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C17 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C18 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv | 3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776
C19 | sha | cl250_womd_eval_ledger_forward/prepare_inputs_cl250.py | 9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4
C20 | sha | cl250_womd_eval_ledger_forward/forward_cl250_r3.py | c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21
C21 | sha | cl250_womd_eval_ledger_forward/forward_cl250_s3.py | 1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07
C22 | sha | cl279_womd_analysis_port/port/adapters.py | 3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481
C23 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C24 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/rebuild_s0_29i.py | 79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3
C25 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/records/source_binding_first.txt | 826bda32216b892269b32d1b284f229067a9c825aaa787c3e18eb2a91924c0e3
C26 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C27 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py | 78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae
C28 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/PLAN_AB_29K.md | a61febd91c2ebaa9882ec13d997d4833c85a1e541770cd1a7a6ce1461adea9e2
C29 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/check_ab_29k.py | 09f7c6a3c04554e0d880d5622a1fec4be982c2c919be01fd156f615268617dde
C30 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/records/first.stdout.txt | daf1608ecbbcc6d14820c1f73ac33480a710fccba96ca0cc572c281ef5c1a1b7
C31 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/records/first.exit.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C32 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/records/command_scan_ab_29k.txt | f76f5751c645b975665a8792663d9a5d93dbe305cfafd6d19593e96d08a086c4
C33 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/records/first.stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```
