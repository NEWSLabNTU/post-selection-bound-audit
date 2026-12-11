# CL650 两项登记比对交付

Tier 1
Action: read-only
Written 2026-11-27 13:40 UTC+08

**两项判定均为 `ALL_HOLD`，远端和判定器退出码均为 0。** 甲在台北时间 13:39:47–13:40:02 完成 SSH #3040。乙在 13:40:16–13:40:18 完成 SSH #3041 [C01][C02][C03][C04][C10][C11]。

- 甲的 b2 smoke 有 73 个完整步记录。正式 M_Y 的对应前 73 行步、暴露记录分别逐行相等，E1–E4 通过。E5 为 NONE。b3 的身份目录不存在，原判定器给出 NOT_COMPARED ACCEPTED [C01][C02]。
- 乙的 v3 和 M_Y 两臂 I1–I9、跨臂 X1 全部通过。两臂的初始参数、参数条目及状态文件摘要相同。下面保留原始 SUMMARY 行 [C03][C04]。

| 输出 | 工作区路径 | SHA-256 |
|---|---|---|
| 甲原始输出 | `cl131_post_seed2_tools/phase_b/ssh_log/3040_10.4.42.241/stdout.txt` | `33de72eb9c117bed7cefcdf6d63cd22cf2d4a5c3130a7f80ab3235702a9cdb91` [C01] |
| 甲判定输出 | `cl650_cl417_my_launched/comparison_r4_smoke_3040/judge_stdout.txt` | `0e3bc6ce1d31fe2cf8b8036a943e1aa2af9d616f664eb9a847929f5ae250e4d2` [C02] |
| 乙原始输出 | `cl131_post_seed2_tools/phase_b/ssh_log/3041_10.4.42.241/stdout.txt` | `bef072d45cd46ea4ed668152ad5daa2b16c0bfdebcc6cda6f40f5dc061d63e4e` [C03] |
| 乙判定输出 | `cl650_cl417_my_launched/comparison_r4_init_3041/judge_stdout.txt` | `c1d169c6df502743b4e2091fea925ecfcae1d2c5f0718edc4a0b592ea0e7ce7e` [C04] |

## 乙项原始 SUMMARY

```text
SUMMARY I1_RECORD v3 PASS
SUMMARY I1_RECORD my PASS
SUMMARY I2_OBJECT v3 PASS
SUMMARY I2_OBJECT my PASS
SUMMARY I3_CONSISTENT v3 PASS
SUMMARY I3_CONSISTENT my PASS
SUMMARY I4_RNG v3 PASS
SUMMARY I4_RNG my PASS
SUMMARY I5_BUILD v3 PASS
SUMMARY I5_BUILD my PASS
SUMMARY I6_REBUILD v3 PASS
SUMMARY I6_REBUILD my PASS
SUMMARY I7_FORWARD v3 PASS
SUMMARY I7_FORWARD my PASS
SUMMARY I8_ALLOC v3 PASS
SUMMARY I8_ALLOC my PASS
SUMMARY I9_DEVICE v3 PASS
SUMMARY I9_DEVICE my PASS
SUMMARY X1_ARMS v3-my PASS
```

## 第 0 步、前提与操作范围

- r4 摘要与相邻 PASS 回执相合。既有读数与派发理由未见冲突。读取并核对登记的两个请求、两个判定器和乙项依赖的重建记录摘要 [C05][C06][C07][C08][C09][C12][C13]。
- 本地检验调用包装器的 DENY、RM 规则，两份请求均通过。通过原日志包装器各发送原件一次。包装器关闭后，从 SSH 回执核原 stdout、stderr 字节，再分别运行本机原判定器。验证脚本在第一次发送前固定摘要 [C06][C07][C08][C09][C10][C11][C13]。
- 本轮操作记录范围从核 r4 至 #3040、#3041 判定完成。本地命令用于精确路径读取、摘要校验、保存新证据和调用两项判定。已绑定的甲脚本检查指定运行的文件清单，乙脚本读取指定两臂的记录。远端只执行 #3040、#3041 两个只读请求。无重发、训练控制、打分或受保护标签读取 [C05][C07][C08][C10][C11][C13]。

```claims
C01 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3040_10.4.42.241/stdout.txt | 33de72eb9c117bed7cefcdf6d63cd22cf2d4a5c3130a7f80ab3235702a9cdb91
C02 | sha | cl650_cl417_my_launched/comparison_r4_smoke_3040/judge_stdout.txt | 0e3bc6ce1d31fe2cf8b8036a943e1aa2af9d616f664eb9a847929f5ae250e4d2
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3041_10.4.42.241/stdout.txt | bef072d45cd46ea4ed668152ad5daa2b16c0bfdebcc6cda6f40f5dc061d63e4e
C04 | sha | cl650_cl417_my_launched/comparison_r4_init_3041/judge_stdout.txt | c1d169c6df502743b4e2091fea925ecfcae1d2c5f0718edc4a0b592ea0e7ce7e
C05 | sha | cl650_cl417_my_launched/GATE_CL417_MY_LAUNCHED_AND_TWO_COMPARISONS_r4.md | 396f46fe91d5b6e78e81e9b59b3a2e491096538a81efb301a360d7c819ec5cd1
C06 | exec | cl650_cl417_my_launched/check_two_comparisons_r4.py | 07c3449174cbe3632c7008df4137694ac997fe6c29ed64494ddfc32b00f090d6
C07 | exec | cl417_exposure_retraining/checks/20261123_cl612/script/cmp_smoke_cl612_241.sh | d7a272705519bc033d948c81a6153621e52d82a35e9d429b3e17794e66c39972
C08 | exec | cl417_exposure_retraining/checks/20261123_cl612/script/read_init_records_cl612_r3_241.sh | 9ea6ec72adddfdad8aaebd1d85b76a51b5e87ad60b5f8a98ea11b4e9631252e0
C09 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C10 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3040_10.4.42.241/meta.json | b264f94843500a1c1a0965b16f4be7aa2f9fbffa83662c1142fdd1280d61faa8
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3041_10.4.42.241/meta.json | c3512fdff955bb32558bd04ed2e8179d1d4fb8958f2ec557acdc517296517d57
C12 | sha | cl650_cl417_my_launched/CLAIMS_GATE_CL417_MY_LAUNCHED_AND_TWO_COMPARISONS_r4.txt | 10db05f80d4f31e8765ff88f061b7f435f5639dda22f7cb41d711ef2e52349d4
C13 | sha | cl417_exposure_retraining/checks/20261122_cl526/records/rebuild_01/verdict_AB.txt | 8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85
C14 | exec | cl417_exposure_retraining/checks/20261123_cl612/compare/judge_smoke_cl612_r2.py | 53f5e4d0c4d9a75bafb6d67dc9716bc473d195dd4d2c5bbd24201fc98a8d5775
C15 | exec | cl417_exposure_retraining/checks/20261123_cl613/compare/judge_init_records_cl612_r3.py | 3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638
```
