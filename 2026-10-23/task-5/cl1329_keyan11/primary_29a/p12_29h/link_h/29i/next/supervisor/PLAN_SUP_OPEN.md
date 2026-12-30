# P12　行政流提前固定与实退增量 [C3374][C3404]

Tier 1 - 只核人工子进程与原写钩子。合成计量字段，不运行真实拟合、授权或读端 [C3374][C3414][C3420]。
Action: none

## 1　第零步和变更范围 [C3374][C3375][C3377][C3399][C3406][C3408]

原岗写钩子拒绝 owner 结束后才开的写流。按统筹补指，原版负例已留首证，另版只调整二进制流建立次序，钩子与 owner 内逻辑不动，写入仍在 owner 返回后。新表仅替换监督模块，首交入口名改为 supervise_p12_open。旧岗已自带监督的路径不套入。未见派发理由与原证冲突 [C3390][C3400][C3404][C3409][C3410][C3411][C3412][C3413][C3414][C3418][C3420][C3423][C3424][C3425][C3426]。

## 2　计划及来源 [C3319][C3353][C3420][C3421][C3422][C3427]

各行 C3427 为 check_sup.py 的路径与摘要；本机首轮输出 records/check_sup.txt。C3421 与 C3422 两个工作脚本只换导入名。使用手写行政报告，实际子进程运行，读端是进程内占位。不开真实保管入口 [C3403][C3409][C3421][C3422][C3425][C3427]。

- 写钩子只取原 require、_audit。旧顺序已退 73，唯一改动为提前开行政流，新顺序应实退零且完整收件，原负例不复跑 [C3404][C3414][C3420][C3421][C3427]。
- 同一 AutoBot 人工计量正常实退零可收；只改行政流写完后的退出状态至 17，管道字节须相同，终态必须不完整。每例先真退，后调用一次 after_wait [C3319][C3374][C3422][C3427]。
- 正常十九项均齐，白名单核每个值；只去读段时长必须保留原缺项且不完整，不能推零。两格均剔除人工附加的无关字段和双流文本 [C3231][C3319][C3374][C3422][C3427]。
- 正常同进程持有一份不可序列化对象。只在 owner 结束前改为报错，或只增加一次重复调用，各须退一且不完整，消费仍为一次，无明细异常 [C3374][C3420][C3422][C3427]。

## 3　底单与扫描 [C3374][C3377]

本轮扫描与编辑器失败随终件。一次核对含六个新工作子进程，原三个窗口试验不复跑 [C3415][C3417][C3418][C3425][C3427]。

```claims
C3231 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C3353 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\autobot_next_r2.py | 241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c
C3374 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_SUPERVISOR_29I.md | 6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa
C3375 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_SUPERVISOR_29I.txt | af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516
C3377 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_sup.txt | 307347ea54f402976e66828e499ad387ffc297eb64b22f7b44096b28f3e04feb
C3390 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12.py | 1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad
C3399 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_port.txt | 60454c2ecc8c4e77ab6f5af594ec9ae23a3535fa5067c551e945bad801f30dfb
C3400 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\PORT_SUP_FIXED.md | 21f9199d5b57c7ff5ce4ff5ec5854eda62fdc2ca221c5776a6c385c91e0f342b
C3403 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\standin_sup.py | f88c3d965875be22c141ce0bb0fded1b7fc73fd79a4a4816ab6998d6af34fd5b
C3404 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_next_r2.py | c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8
C3406 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_hook.txt | b3a2effdfe74562dcdde26228ad5d1ca56fbf195c2ba26a11f312aad3d8564c5
C3408 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\wf_shape.txt | 711867fecd9d063160caec7b3e8255b7bd8fb1884a7d2acd9a39f82c974897ee
C3409 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\audit_child.py | 140be58b6d9c200181addf94e0b60dd782b417c756464dceb30be81300dec9b9
C3410 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\probe_hook.py | 5cfe6933e7fa2341f08ec94b167affd0aecf64456b9558b26960cfda2591436c
C3411 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\PLAN_HOOK_SUP.md | 29f5ec20df7789166c4c5c8d920397ccf6e56d647015bc722b5549851b67574a
C3412 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\CLAIMS_PLAN_HOOK_SUP.txt | d315355c2d4c0eab22e38c6d0b2737c22f9c02a4f63f18a1bc20abbf5062ad5f
C3413 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\gate_hook_sup.txt | a906c1d4f6a904744df68642f0d3b564b7e8d1e7ef7cb14c18ad35d2970e7022
C3414 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\probe_hook.txt | 9b50ad573c0bd9b1c7364ac7672a3b1c1c8fd52fe4aaf82795be9a0bb01c9ef7
C3415 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\editor_first.txt | a018573e2712470745379d12e0ce68633f62926dbfcbe2d4eafc32008018204e
C3417 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\editor_shape.txt | 948a0887efcaebd2721de45c797f756079667eafbbec2fe541b79f6d9c9d30c9
C3418 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\OPEN_ORDER.txt | b4095ea240c4149409d506a355b317a99844f0baa4259661390eaed78cd5b414
C3420 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C3421 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\audit_child_open.py | cb1a88ac50e50c72c55866711e74c5606f11b3a724ef45a109c504eff7eaf3c1
C3422 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\standin_sup_open.py | b653a4d3584690a610ffafef45229c375c1bdcb41fb194d3df4af2e4ac6e90e1
C3423 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\diff_open.py | df8e9f81bbaaae941ba9af08c51f6e89225b8c5536c9ccdacf7f2019a0960f85
C3424 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\diff_open.txt | acdda5ec0eb0622863128c96f35951e25aede3589ff2a530db6bfd0a2a680a04
C3425 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\open_order.diff | 832cecd84b04ffa3c243d5fd71972ee397c7cabaf20560cbd0d91a521a0d5086
C3426 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\runtime_open.tsv | bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33
C3427 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\check_sup.py | 6f8bd804280ffba9335b81f747f191f1c36cddd4069434bf0b1c5bf5b2cc8d74
```
