# 241 容量一次采样与归还记录 [C8160][C8161]
Tier 1 - 对本次调度的时点容量负责。误用旧量会超额安排，启动另由统筹核定 [C8220][C8221]。
Action: none
台北 2026-12-29 13:51。按第 07 版 research-core、research-analysis 和纪律 v4 交原统筹。118 原岗的单次取号短口已交还，原两项前台未动 [C27][C1800][C7600][C4038][C8160][C8166][C8237]。

## 0　第零步与受理 [C8160][C8161]
相邻文件末行及填时后摘要吻合。复核本令 17 个绑定的路径、版本与原回执，前号用统筹核回的行政证据，其他岗日志仅按原令回执和取号所需的目录名核对。前两笔观测已退以当班交口为据。原任命、接班、时窗、唯一性、原口字节与手例未见矛盾。最后发前核对为台北 13:41:39。未另发探测 [C13][C5800][C6148][C6158][C8162][C8163][C8164][C8165][C8222][C8223][C8224]。

## 1　原件、结果与验收计划 [C6137][C6138]
第 12835 号在台北 13:41:51 至 13:41:52，包装器与远端均实退 0。标准错误为空，标准输出唯一一条 sample_only，首句静默设备帮助。原命令如下，已执行一次，只供核读 [C8220][C8221][C8225][C8226][C8227][C8228][C8229][C8166]。
`python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh --timeout 90` [C3895][C6139][C8166]
主机可用、硬限后及高线后均为 98,547,527,680 字节。亲和 24 核，CPU 可用上界为 24,000,000 微核，任务槽余量 337,767。各可见层级深度 3。软限 AS 与 CPU 均为 -1，NPROC 为 511831，NOFILE 为 1024。原进程放置、不可见上级、软限适用、并发已承诺而尚未计入的增量、临时空间与节点仍由调度核实。采样不作两格可同时启动的结论 [C8168][C8230][C8231][C8232][C8233][C8234]。
R1　复用原岗五行计划与首验实退。采样原件 1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad [C6139]。原验收器版本和输出在 d80aa2ff1f60741790ea0e4bcb52ef1df1a4540eba52b8499caf6e5cd6670031 [C6156]。既定双格恰足时可入，单减祖先余量一 GiB 则双格拒绝，不复跑。此次无新增采样算法或合成项 [C8235][C8238][C8239]。
R2　实收依原令第 2 项。resource_before_29n.py b121b40a2349f4ae913fc95e5baa1700b01f43d8487e7fd2bf34bc77f71e5d12 [C8164] 及 resource_after_29n.py 7896f121a215c7e4d54f9dcfba77e5e6a080f5511cb50578f88d83a4ca58dc0c [C8171]。按原请求实退零、空错与唯一帧验收，若仅把远端退码改非零则不得收，未编辑或重放现场原件。逐项观测和预期见 records/resource_before_29n.txt 和 records/resource_after_29n.txt [C8165][C8172][C8221]。

## 2　前提文件和破坏性命令扫描 [C8211][C8212]
原口下 12835_10.4.42.241 的 request.txt 第 1–109 行为 CRLF 副本 0da09e7cf90f33e42d1d0f7d2861d9df56c3cc741da41bab5e1d57849c0d9a45 [C8167]，核回发送原 LF 字节。stdout.txt 第 1 行 d4832d31a484d80a480f61d3b6fe9831a39e1dae7fb6490dc7f4aa76be41a9d7 [C8168]，stderr.txt 空 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 [C8169]，meta.json 第 1–10 行 7c9de6154287492bededef21484d84a7a2dd42c5968c250dcba6a174a97e2fd0 [C8170]。本机终端留本见 [C8166][C8172][C8237]。
附本岗 Codex 原会话扫描 scan_join_res_n.py 3b4e25d246f55f18d3f4850ec9a08cc4084b9ad70abe55206c7ebc0f364149fc [C8211] 与 records/scan_join_res_n.txt 3c7ea2904adfc1bb3d41277397b9f95e95cda3ab0ab4fbf5a8fa2b9999018484 [C8212]。第 2 行列实际源与起止，157 条工具输入。三处词面为原包装器规则名称和说明内的 SSH 字样。逐行标注及动态命令补列在后段。同期两笔测盘和软件核对另归前单，未因本单重复。扫描后的本交接、原门填时与读回均为本机文证工作，未作站端缺件断言 [C8236][C8237][C8183][C8184]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。
SUPERSEDED-OK owner_primary_29n.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C5800][C7600]。
SUPERSEDED-OK ssh_log.py 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C3895][C7600]。
SUPERSEDED-OK HANDOFF_RUNTIME.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6137][C7600]。
SUPERSEDED-OK capacity_29n.sh 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6139][C7600]。
SUPERSEDED-OK CLAIMS_HANDOFF_RUNTIME.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6138][C7600]。
SUPERSEDED-OK PRIMARY_SIGN_AND_ENGINE_29N.md 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6148][C7600]。
SUPERSEDED-OK verify_runtime.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6156][C7600]。
SUPERSEDED-OK check_real12832_29n.txt 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C6158][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C6137 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\HANDOFF_RUNTIME.md | 783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9
C6139 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\capacity_29n.sh | 1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad
C8160 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_RESOURCE_ONLY_29N.md | 2071d874f195c060079bcf968af81732d5cd87908cab5a02e0c1c2bd2add8541
C8161 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_RESOURCE_ONLY_29N.txt | 7e111644a0678de72d7c3d600188cda91e2c812fc4c590d84f6c9f4d64ca4aad
C8162 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\res_zero_29n.py | 869be7fed9a0eed8327d9e6ded8d390f43d52f1fa583a3c20546604e14ec9959
C8163 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\res_zero_29n.txt | 0414a2c9292a45fd1fb2afe2bd464fa34c325e50734a38dde03418027cd969a7
C6138 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\CLAIMS_HANDOFF_RUNTIME.txt | e662fb0130adfec5c2f4cabf70797c0c17b96bd88db8fb1c8abb5963806ca3d6
C6148 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52
C6156 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\records\verify_runtime.txt | d80aa2ff1f60741790ea0e4bcb52ef1df1a4540eba52b8499caf6e5cd6670031
C6158 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_real12832_29n.txt | 8eb38295c6c82f9f03d533904b98bb486ea47503027ec50bf829f4f65856c7e4
C8164 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\resource_before_29n.py | b121b40a2349f4ae913fc95e5baa1700b01f43d8487e7fd2bf34bc77f71e5d12
C8165 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_before_29n.txt | 9736ec3425bc929d727056445024c61bb2dc85f922256766024b7c75edb495c3
C8166 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_terminal_29n.txt | 4863d08834a3dc3a125e6ff9d3ce00a856cac07a045a8cddb0a903a40181787a
C8167 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\request.txt | 0da09e7cf90f33e42d1d0f7d2861d9df56c3cc741da41bab5e1d57849c0d9a45
C8168 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\stdout.txt | d4832d31a484d80a480f61d3b6fe9831a39e1dae7fb6490dc7f4aa76be41a9d7
C8169 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C8170 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\meta.json | 7c9de6154287492bededef21484d84a7a2dd42c5968c250dcba6a174a97e2fd0
C8171 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\resource_after_29n.py | 7896f121a215c7e4d54f9dcfba77e5e6a080f5511cb50578f88d83a4ca58dc0c
C8172 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_after_29n.txt | efaf48b269d27993737835de3beb22f7022eb46e639f901ddaf71257a2c1cf0e
C8183 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_FIELD_29N_r2.md | 4dd2e203c17600ecc65ae5dec92d2d5a422e502913f8f3bdaf552c99e907b949
C8184 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\CLAIMS_HANDOFF_FIELD_29N_r2.txt | d085c70f05f54007750a5fac5e56aa342caed0896a202c5da8f8a50c2646b1b1
C8211 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\scan_join_res_n.py | 3b4e25d246f55f18d3f4850ec9a08cc4084b9ad70abe55206c7ebc0f364149fc
C8212 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_join_res_n.txt | 3c7ea2904adfc1bb3d41277397b9f95e95cda3ab0ab4fbf5a8fa2b9999018484
C8220 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_RESOURCE_ONLY_29N.md | 5 | contains "只回既定聚合容量和时间"
C8221 | line | T5\cl_mainline_coord_resume_20261226\takeover\P12_RESOURCE_ONLY_29N.md | 6 | contains "空错和唯一 sample_only"
C8222 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_before_29n.txt | 15 | contains "all order bindings observed 17 expected 17"
C8223 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_before_29n.txt | 102 | contains "identifiable prior sends observed []"
C8224 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_before_29n.txt | 112 | contains "13:41:39"
C8225 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_after_29n.txt | 34 | contains "PC real exit observed (True, 0)"
C8226 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_after_29n.txt | 41 | contains "12835"
C8227 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_after_29n.txt | 42 | contains "13:41:51+08:00 2026-12-29T13:41:52+08:00"
C8228 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_after_29n.txt | 59 | contains "('sample_only', 1, 1)"
C8229 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\resource_after_29n.txt | 51 | contains "stderr 0 bytes"
C8230 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\stdout.txt | 1 | contains "98547527680"
C8231 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\stdout.txt | 1 | contains "24000000"
C8232 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12835_10.4.42.241\stdout.txt | 1 | contains "337767"
C8233 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\HANDOFF_RUNTIME.md | 12 | contains "再减其他作业未体现增长"
C8234 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\HANDOFF_RUNTIME.md | 11 | contains "可能隐藏上级"
C8235 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\records\verify_runtime.txt | 85 | contains "ancestor one GiB short"
C8236 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_join_res_n.txt | 166 | contains "call count 157"
C8237 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\records\scan_join_res_n.txt | 534 | contains "request.txt L1-109"
C8238 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\HANDOFF_RUNTIME.md | 20 | contains "双格恰好可入"
C8239 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\runtime\records\verify_runtime.txt | 79 | contains "host, ancestor hard, lower high, CPU, tasks"
```
