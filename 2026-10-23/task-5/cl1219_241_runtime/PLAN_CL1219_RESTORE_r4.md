# CL1219 | 133 搬段依赖核对与一次补件 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1219_241_runtime\supply_241_reader.sh

科研（9） · 2026-12-14 22:04 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK CONF_133.json Live config, separate from the rehearsal configuration [C09][C10][C11].

已核。负责人本次授权以本机原件的更正摘要为准。22:03 逐项核验 133，以下是部署目录内全部程序、脚本、配置及对照。演练配置一并核，正式进程不调用演练。输出日志和运行记录不作为程序依赖 [C11][C12][C13][N01]。

- nas_box.py　原件一致　7fc994803d59dbec99611d9d421587a8b27bccdc0372e4c9c5ab23032f5007e2 [C01][C13]
- move_133.py　原件一致　4a524a88263795c92aa7d7dcedac5c6abdb872a6f0420f0b5fc05dc0244e40bb [C02][C13]
- move_s08.py　原件一致　b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051 [C03][C13]
- move_count.py　原件一致　269c7ea00b3a312a20d6ca9e6bfcc48cb6490ceef9fe56230b58b753d76506d3 [C04][C13]
- reserve_rows.py　原件一致　3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017 [C05][C13]
- read_move_133.sh　原件一致　bed076f1c36a0e208dbc5143f500fd3eb82394d6172474aee980051e6e5117a1 [C06][C13]
- read_move_139.sh　原件一致　e7531b72561345fb08b59297fa1700afc23313ee644744a62ad1c2534f51bb3d [C07][C13]
- read_move_241.sh　缺失，核准补齐　aa449dcb4ea71329757de9650d48a2188bc61fbe526b98d286aeefd775337216 [C08][C13]
- CONF_133.json　原件一致　87febf4fc7af0dff00b89da2c2ef4992c24eaa324b59c8c535873dbfddbb999d [C09][C13]
- CONF_133_DRY.json　原件一致　1a78f3cab0729331a4304feeb5e6529a285c4f82a426a7c7ac2eef051ff0a30e [C10][C13]

已核。241 部署清单含读件 [C18]，133 对应清单为 133、139 两个读件 [C11]。正式路径先求值 read_bytes 再调用 NAS 适配，演练直接读共享状态，未走到这个求值点。21:31:36 满足八段条件，第一次搬段就报缺件。现有证据支持初装遗漏，没有依据归因为临时目录清理 [C02][C03][C08][C11][C12][C13][C14][C16]。

负责人授权在原目录独占创建 C08 原字节 [C19][C20]。复核原件、其余依赖和回读摘要。已存在、非正常路径、摘要或写入不符时停止并报告。由既有进程按原计算和认领规则重试。不改段表、程序逻辑和参数，不重启、不删、不读数据，不给 GPU0 分 08 [C08][C13][C15][C16][C17][N01]。

```access
READ | pc | T5\cl1219_241_runtime
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1219_133_supply.txt
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/nas_box.py
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/move_133.py
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/move_s08.py
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/move_count.py
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/reserve_rows.py
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/read_move_133.sh
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/read_move_139.sh
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/read_move_241.sh
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/CONF_133.json
READ | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/CONF_133_DRY.json
WRITE | 133 | /var/tmp/thsxw_mtr08_move_133_20261214/read_move_241.sh
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\nas_box.py | 7fc994803d59dbec99611d9d421587a8b27bccdc0372e4c9c5ab23032f5007e2
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_133.py | 4a524a88263795c92aa7d7dcedac5c6abdb872a6f0420f0b5fc05dc0244e40bb
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_s08.py | b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\move_count.py | 269c7ea00b3a312a20d6ca9e6bfcc48cb6490ceef9fe56230b58b753d76506d3
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\reserve_rows.py | 3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\read_move_133.sh | bed076f1c36a0e208dbc5143f500fd3eb82394d6172474aee980051e6e5117a1
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\read_move_139.sh | e7531b72561345fb08b59297fa1700afc23313ee644744a62ad1c2534f51bb3d
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\read_move_241.sh | aa449dcb4ea71329757de9650d48a2188bc61fbe526b98d286aeefd775337216
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\CONF_133.json | 87febf4fc7af0dff00b89da2c2ef4992c24eaa324b59c8c535873dbfddbb999d
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\CONF_133_DRY.json | 1a78f3cab0729331a4304feeb5e6529a285c4f82a426a7c7ac2eef051ff0a30e
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\c_place_133.sh | 8525cea7db9a6a072f2ec738112a840caf9d4e33abb88e3663ff0e0abf8a131a
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\c_place_241.sh | 03b285315ae5a5e53af136cac6676ac3c386826368cf63314607b33b220183a6
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1219_133_pre.txt | 31063547235e978e977681e6991ea5e5468129fa4feaa40fcdf702547ca9b766
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1219_133_mover.txt | 1a56790161ab2707b3aa21f36891b885f9d9b2f2201032d01bef9e4b62cf9201
C15 | exec | T5\cl1219_241_runtime\supply_241_reader.sh | afd3dc7868494674ecc72b537137b08fec559587dfe88e64a1b8220373759e62
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\REPORT_CL1191_01_SERVER_WAITERS_ROWS_DONE_GPU0_PLAN_20261214.md | d7d0f26c0303c315b7d4f22892834354aebd945edbe4b085b6af639aeb3330e7
C17 | sha | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows\RULING_CL1200_MTR_WOMD_241_GPU0_NO_S08_ROWS.md | ceff9d0ca72e628f96662855334314660de8820055fb549d2bc36c0b29ba8575
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\lane\c_place_241.sh | 124 | contains "cat > read_move_241.sh"
C19 | line | T5\cl1219_241_runtime\supply_241_reader.sh | 22 | contains "with p.open"
C20 | line | T5\cl1219_241_runtime\OWNER_PLAN_CL1219.txt | 1 | contains "独占新建"
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
