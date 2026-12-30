# P12　原写钩子与监督端边界预案 [C3374][C3404]

Tier 1 - 人工进程只覆盖写管道的问题，保留首证，不调用真实入口 [C3390][C3404]。
Action: none

## 1　第零步 [C3374][C3375][C3405][C3406]

已核原单及补指的字节。原岗写钩子对写打开拒绝，首版在 owner 返回后才对行政描述符创建二进制流。原岗 Worker 与 Supervisor 另有完整分工，不能套用两层。本例只取原 require 与 _audit 两个定义。未见与派发理由矛盾的实证 [C3390][C3404][C3407][C3408]。

## 2　先定单项 [C3409][C3410]

- C3410 为 probe_hook.py，C3409 为 audit_child.py，路径及摘要见下。原 owner 返回后写流是必须失败例，预期原 WF_WRITE，子进程在两次顺序标志齐且拒因精确时退 73，原 after_wait 一次，原回复 incomplete，阶段空。正例仅改行政流创建时点至 owner 之前，钩子不变，原样行政量在返回后才写，应退零并认收。若触发首拒先存原证，再按本轮确令另版计划，首次命令只测旧版负例，记录 records/probe_hook.txt [C3319][C3390][C3404][C3406][C3409][C3410]。

## 3　前提与扫描 [C3374][C3409]

本轮增量与手补随终件。无现场调用、读件或新增结果落盘 [C3374][C3409][C3410]。

```claims
C3319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C3374 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_SUPERVISOR_29I.md | 6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa
C3375 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_SUPERVISOR_29I.txt | af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516
C3390 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12.py | 1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad
C3404 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_next_r2.py | c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8
C3405 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\zero_hook.py | 497823d9e00da59319b04bd54a2a9aeb42912b523e950b97884f8b0e595d5bab
C3406 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_hook.txt | b3a2effdfe74562dcdde26228ad5d1ca56fbf195c2ba26a11f312aad3d8564c5
C3407 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\wf_shape.py | 8c1f728ce32bd35e86e2d26b1fbb691b64ed83be9c3b29b37d542eee7939b2f9
C3408 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\wf_shape.txt | 711867fecd9d063160caec7b3e8255b7bd8fb1884a7d2acd9a39f82c974897ee
C3409 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\audit_child.py | 140be58b6d9c200181addf94e0b60dd782b417c756464dceb30be81300dec9b9
C3410 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\probe_hook.py | 5cfe6933e7fa2341f08ec94b167affd0aecf64456b9558b26960cfda2591436c
```
