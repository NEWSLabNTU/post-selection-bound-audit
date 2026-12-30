# P06　两卷空目录请求的事前验收 [C5400][C5401]
Tier 1 - 防止接管已存在的目录或错误占用评分位置。只准备原请求和本机替身 [C5420][C5421][C5445]。
Action: none
台北 2026-12-29 10:18。沿第 07 版 research-core、research-analysis 及核对纪律 v4 全文。目录 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i。没有现场令、目录写入、测量、正式启动或外部花费 [C27][C1800][C5400][C4802][C5422]。

## 0　第零步 [C5400][C5401][C5402][C5403]
相邻回执末行、填时摘要及 16 件原证已核。第 12771 号只证明原时点三处祖先可写可进、各自首缺及清单相符，未见抵触。重核在未来请求内完成。只复用旧回执，不另取现场读数 [C5423][C5424][C5425][C5426][C5427][C5428][C5300][C5301][C5307][C5309][C5313][C5060]。
待审 P06_DIRS_29I.sh SHA-256 fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7 [C5404]。先记本计划填时后摘要及相邻文证，再用相同正文跑内存文件系统。主机只静核外壳，测试不调用外壳、真实文件系统接口或网络。原始输出 records/accept_dirs.txt [C5405][C5431][C5440][C5441]。

## 1　同目录验收计划 [C5421][C5441]
P1　accept_dirs.py SHA-256 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4 [C5405]。正例为原解释器、静默帮助、禁卡禁缓存，三祖先和五级范围仅有目录写入。只改控制末级、只去禁缓存位、只添列目录调用、只改模式或只让分量跟随链接，逐例各拒 [C5421][C5445][C4807][C5431][C5432][C5433][C5442][C5444]。
P2　accept_dirs.py SHA-256 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4 [C5405]。正例为原账号与同一非特权身份、三处祖先设备及 inode 符合原回执，属主及权限合格。只改用户名、有效身份、末祖先 inode、设备、属主、可写可进状态或组继承位，均须在首次创建前拒绝 [C5421][C5429][C5430][C5434][C5435][C5307]。
P3　accept_dirs.py SHA-256 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4 [C5405]。正例为全路径逐级无链接、三个首缺齐备。只给第三处放已有目录或悬链、只换中间一级为链接、只在打开时替换第三处祖先，均须零创建拒绝 [C5421][C5434][C5436][C5444]。
P4　accept_dirs.py SHA-256 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4 [C5405]。正例按 home 一层、evo 两层、控制两层排他创建。只注入第三级抢占，保留两级。只改第五级为空间失败，保留四级。两例均非零退出，不回滚 [C5421][C5426][C5427][C5428][C5434][C5437][C5442]。
P5　accept_dirs.py SHA-256 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4 [C5405]。正例逐级用目录句柄核同卷、私有 0700 及属主。只改第二级设备、模式或属主，分别在第二级已建未验时拒绝，保留前两级 [C5421][C5430][C5434][C5438][C5439][C5443]。
P6　accept_dirs.py SHA-256 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4 [C5405]。正例为最终逐级身份再核相同、只回行政字段，五件受核且关闭句柄。只在末级新建时换掉第一级身份，须保留五件且终核拒绝。此项防止只采信中间状态 [C5421][C5434][C5439][C5440]。

## 2　前提及扫描 [C1800][C5400]
第 0 节用新单、原分量回执和本机核对记录。第 1 节用原账号、现场行政锚点、固定模板及双卷回调定义。命令底单和扫描随交接，合成不替代现场验证，无后续业务授权 [C3895][C5307][C4807][C4606][C5402][C5403][C5404][C5405][C5422]。
SUPERSEDED-OK P06_ENV_29H.in.json 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4807]。
SUPERSEDED-OK disks06.py 仅沿 29I 第 1 项与 29H 交接指定的原版核对增量，原收件和既有测试不重做 [C4606]。
SUPERSEDED-OK ssh_log.py 仅用本轮指定的原部署稿、原接收工程或原日志包装器核历史时点和接口，其他版本不适用 [C3895]。
```claims
C5400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_DIR_PREP_29I.md | e8a973ce41ce1ba99e0dda205e28a2ca32889b346f477b8784185628959855e7
C5401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_DIR_PREP_29I.txt | 5009e7336a96532cc17d827e875583c8f102ba1288e7ba5d55310038a094f9d5
C5307 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\stdout.txt | c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae
C5309 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12771_10.4.42.241\meta.json | 206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4802 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C5300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_COMPONENTS_29I.md | 2843b1fec75ac4f9fd5ba79e4e383238a0815e99ba1619e83021ede6a7d4f7ca
C5301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_COMPONENTS_29I.txt | d22ccbb25c14561432f8e6392438903e0f79f41a4f4c94a8350fed4588ab8faa
C5313 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a
C5060 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh | b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50
C4807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C5402 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\step0_dirs.py | fd74f2cd10839dfcd7ead1d0d17449d2385cabafb7272778f57fe40a50a9f1b6
C5403 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_dirs.txt | 1a57a9ac18d2ffc3de6975f05c0e6ce9adc7313eb6a0d105cf6a16c2f33c14f6
C5404 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7
C5405 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 9acaed8fd3fa0714d452d93ece6faf84e1af4a1225964c726bc0c4965a7362d4
C5420 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DIR_PREP_29I.md | 4 | contains "先定项与摘要后合成"
C5421 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DIR_PREP_29I.md | 5 | contains "先整体核三处父和本次首缺"
C5422 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DIR_PREP_29I.md | 6 | contains "原双卷测量实发另交时段"
C5423 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_dirs.txt | 56 | contains "RESULT: PASS"
C5424 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\step0_dirs.txt | 10 | contains "count observed 16 expected 16"
C5425 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 51 | contains "ALL_LISTED_MATCH"
C5426 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 41 | contains "measured home MISSING depth 3 wx True"
C5427 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 45 | contains "measured evo MISSING depth 3 wx True"
C5428 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\records\receive_c.txt | 49 | contains "measured control MISSING depth 4 wx True"
C5429 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 45 | contains "thsxw@"
C5430 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 130 | contains "control_device"
C5431 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 136 | contains "P1 envelope"
C5432 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 141 | contains "P1 canonical"
C5433 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 151 | contains "P1 operation allow list"
C5434 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 234 | contains "'ok','CREATED','final',5,5"
C5435 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 235 | contains "'account','ACCOUNT'"
C5436 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 239 | contains "'present','EXISTS'"
C5437 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 241 | contains "'race','CONFLICT'"
C5438 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 242 | contains "'mount','VOLUME'"
C5439 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 243 | contains "'final','CHANGED'"
C5440 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\accept_dirs.py | 253 | contains "try:exec(payload"
C5441 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 39 | contains "第一次运行前记下计划的摘要"
C5442 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 82 | contains "os.mkdir(name, 0o700, dir_fd=fd)"
C5443 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 87 | contains "stat.S_IMODE(value[3]) == 0o700"
C5444 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh | 11 | contains "os.O_NOFOLLOW"
C5445 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_DIR_PREP_29I.md | 5 | contains "禁列目录"
```
