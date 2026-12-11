## inputs
POLL raw/watch_v3g_v7/state_20261123T085751.b64 222a9bd2b92f3f2ce780292de1578f9f8efd5b4b0b4bf75c49e534e9407ae6e7
FETCHED records/watch_v8/fetch_0020_20261123T085751.txt observed=6334928cda55d1cba70afceff7d9079cfbdbb682245bf5b0f9b7f6b63dfe4351 expected=6334928cda55d1cba70afceff7d9079cfbdbb682245bf5b0f9b7f6b63dfe4351
INPUT records/cl556/receipt_inventory_v2_final.txt 3f5ef75ea149438e61587b3ae5af869a92aa325869042fafde667bc52de30b11
INPUT ../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md 39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146
INPUT REPORT_CL447_SUPPLEMENT_14.md 63de16690c021c1145abae74b5813a9a5f52334dab81a8ca5943bf1961347a92
PROGRESS rows=25 sha=e2426c50318c04d72205fa0919171f81ae3f24c394be91ba09a64f76d760955a
LEDGER rows=43 sha=4c96c44301f1b0d5f4d4b4261ec6387582e6584f42a35ffe17510d755808dfb7

## completion (the one line of receipt_inventory_v2.py, unchanged)
FOUND COUNT progress_PASS=20 receipt_bound=20 items17=20 (of 20)
FOUND WITHOUT_ITEMS17 []
FOUND INVENTORY CHECKS_PASS

DEVIATION class I listed ['0002', '0003', '0005', '0008', '0013', '0019']; expected ['0002', '0003', '0005', '0008', '0013', '0019']; OK

## per batch (PASS attempt)
| batch | attempt | PASS (243) | records | A targets | class I | AutoBot keys | anchors | 0.h5 bytes | seconds | config | 0.h5 SHA-256 | manifest SHA-256 | file_list SHA-256 | receipt SHA-256 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0001 | 2 | 11-21 11:25 | 15,772 | 15,772 | 0 | 15,772 | 1,416 | 23,854,441,378 | 2451.4 | wf_config_v4.json | `a60b7ccaada4d215бн` | `68d5506be8b0f859бн` | `c19fa662cefd2d76бн` | `0785c635eb0d1427бн` |
| 0002 | 1 | 11-21 13:53 | 37,292 | 37,291 | 1 | 37,292 | 3,622 | 56,403,701,464 | 8854.4 | wf_config_v4.json | - | `a919a83dfc2146e1бн` | `e5ce9901a2ed40d9бн` | `3d2ca88036713b83бн` |
| 0003 | 1 | 11-21 17:16 | 37,194 | 37,193 | 1 | 37,194 | 3,826 | 56,255,469,603 | 16534.9 | wf_config_v4.json | - | `9035386436179c73бн` | `43ecb410480dbd45бн` | `a5de99d187fd1ae8бн` |
| 0004 | 1 | 11-21 18:39 | 33,900 | 33,900 | 0 | 33,900 | 3,501 | 51,272,174,353 | 17168.0 | wf_config_v4.json | `8cb963d53af96951бн` | `2687e27ffc322010бн` | `bbcc1543a708ca17бн` | `ef9ad3c3ddb01ac6бн` |
| 0005 | 1 | 11-21 21:35 | 34,287 | 34,286 | 1 | 34,287 | 3,501 | 51,857,474,945 | 15350.0 | wf_config_v4.json | - | `919800929787102eбн` | `2a71e38b4bd2fb7eбн` | `9db06b44f5935bb6бн` |
| 0006 | 2 | 11-22 09:58 | 41,600 | 41,600 | 0 | 41,600 | 3,532 | 62,919,169,279 | 18649.5 | wf_config_v5b.json | `681e4f084e10bb00бн` | `e193cdad3d226224бн` | `cf8a47f13a9fa9c2бн` | `f73291c69d872081бн` |
| 0007 | 1 | 11-22 07:07 | 38,063 | 38,063 | 0 | 38,063 | 3,605 | 57,569,766,353 | 30973.3 | wf_config_v5b.json | `f7e878db3e173adeбн` | `e48534644b5afbaeбн` | `737fb755f0258d4eбн` | `cf82a6284ca35f7dбн` |
| 0008 | 1 | 11-22 06:25 | 33,590 | 33,589 | 1 | 33,590 | 3,617 | 50,803,331,814 | 28434.5 | wf_config_v5b.json | - | `d0ac71f8b75f910fбн` | `1f5950d18336575cбн` | `d291df0164d1234eбн` |
| 0009 | 1 | 11-22 08:55 | 35,485 | 35,485 | 0 | 35,485 | 3,620 | 53,669,321,675 | 15613.5 | wf_config_v5b.json | `f7977cfdac1ba6c0бн` | `05ab61d215a35166бн` | `3ade6f952f76d95aбн` | `98babe99a143a3dfбн` |
| 0010 | 1 | 11-22 09:55 | 35,179 | 35,179 | 0 | 35,179 | 3,538 | 53,206,555,667 | 16270.1 | wf_config_v5c.json | `23f842d32e11d4e7бн` | `6964cf6236f85101бн` | `3f9efdc8fba3870fбн` | `e02a3aed00a8a782бн` |
| 0011 | 3 | 11-22 15:22 | 34,902 | 34,902 | 0 | 34,902 | 3,731 | 52,787,589,507 | 15776.1 | wf_config_v5e.json | `865bbeb16e5c03dcбн` | `a72eefe2a5d77b2bбн` | `35da788887840a2cбн` | `56ca7227927cd0b0бн` |
| 0012 | 1 | 11-22 14:02 | 35,005 | 35,005 | 0 | 35,005 | 3,563 | 52,943,363,611 | 14082.4 | wf_config_v5d.json | `f9c38e7400e45df1бн` | `e684dae2efd993f3бн` | `8d317ea19664cb7cбн` | `28b5d5b9b695fabfбн` |
| 0013 | 1 | 11-22 19:28 | 33,947 | 33,946 | 1 | 33,947 | 3,509 | 51,343,251,189 | 14134.3 | wf_config_v5g.json | - | `90da7ae83fba3147бн` | `b6b554e3a4d0bd97бн` | `6f87dbda7467dcf4бн` |
| 0014 | 1 | 11-22 20:10 | 35,426 | 35,426 | 0 | 35,426 | 3,744 | 53,580,076,368 | 16631.8 | wf_config_v5g.json | `14e552d151e1c7fbбн` | `7fbb413c45f572d5бн` | `d05bc7284e61045cбн` | `286bc3a14baa76d2бн` |
| 0015 | 1 | 11-23 00:22 | 43,764 | 43,764 | 0 | 43,764 | 3,708 | 66,192,011,175 | 17587.8 | wf_config_v5g.json | `ac5783c4b6a1ecabбн` | `617b4252dfe0a7c9бн` | `b9b76df76a19460aбн` | `d5e81b5cc446a65fбн` |
| 0016 | 1 | 11-22 23:39 | 31,464 | 31,464 | 0 | 31,464 | 3,605 | 47,587,954,783 | 12523.9 | wf_config_v5g.json | `ac5aa5b309bb3417бн` | `b3b65e6266182670бн` | `2db365461a722438бн` | `4ee58923e3f61b46бн` |
| 0017 | 1 | 11-23 04:41 | 42,567 | 42,567 | 0 | 42,567 | 3,782 | 64,381,676,609 | 18117.2 | wf_config_v5g.json | `612ae5cb166cd918бн` | `4cae0ecbc7f6267eбн` | `c2f8c237b2f5beabбн` | `c902bacdc70c5a69бн` |
| 0018 | 1 | 11-23 05:32 | 37,754 | 37,754 | 0 | 37,754 | 3,502 | 57,102,431,121 | 18653.8 | wf_config_v5g.json | `5f899c93419b74cdбн` | `fd2c9d6c2361da50бн` | `22fabbb3cc927136бн` | `9e92b264bfbf0b01бн` |
| 0019 | 1 | 11-23 08:48 | 37,185 | 37,184 | 1 | 37,185 | 3,538 | 56,241,868,147 | 14840.0 | wf_config_v5g.json | - | `7393e33f6a96eaa8бн` | `a6faf005b008f403бн` | `942ad64e32e06b20бн` |
| 0020 | 1 | 11-23 08:33 | 31,456 | 31,456 | 0 | 31,456 | 2,689 | 47,575,838,025 | 10827.4 | wf_config_v5g.json | `21da51401518163bбн` | `dd9dbc8dc78c2a48бн` | `0a3ee0be579479a6бн` | `4b6e9859f2d885d6бн` |

## totals
BATCHES 20 (distinct 20)
TOTAL records      705,832 expected 705,832 OK
TOTAL AutoBot keys 705,832 expected 705,832 OK
TOTAL A targets    705,826 expected 705,826 OK
TOTAL anchors      69,149 expected 69,149 OK
TOTAL class I      6 expected 6 OK
TOTAL 0.h5 bytes 1,067,547,467,066; PASS-attempt seconds 323474.3

## attempts that did not pass
| batch | attempt | progress failure | verification_status | 0.h5 bytes | allocated bytes | seconds | receipt from | output root reused by a PASS attempt |
|---|---|---|---|---|---|---|---|---|
| 0001 | 1 | RuntimeError: VERIFY shell returned 1 | VERIFY_FAILED | - | - | 6290.8 | local | no |
| 0006 | 1 | RuntimeError: cross-model check failed | XCHECK_FAILED | - | - | 34311.4 | local | yes |
| 0011 | 1 | RuntimeError: exit proof failed after WRITE | FAILED_BEFORE_JUDGEMENT | - | - | 3147.4 | local | no |
| 0011 | 2 | RuntimeError: exit proof failed after WRITE | FAILED_BEFORE_JUDGEMENT | - | - | 2963.9 | local | no |

## code versions per attempt (from the config each receipt names)
| batch | attempt | status | config | driver | cross-model check | writer | verifier | native | receipt from |
|---|---|---|---|---|---|---|---|---|---|
| gate-0001 | 2 | PASS | wf_config_v2.json 5ddc5214 | wf_driver.py f7db21c3 | wf_xcheck.py 583cee96 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0001 | 1 | FAILED | wf_config_v3.json 949b283d | wf_driver.py f7db21c3 | wf_xcheck.py 583cee96 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0001 | 2 | PASS | wf_config_v4.json b3b631b7 | wf_driver.py f7db21c3 | wf_xcheck.py 583cee96 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0002 | 1 | PASS | wf_config_v4.json b3b631b7 | wf_driver.py f7db21c3 | wf_xcheck.py 583cee96 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0003 | 1 | PASS | wf_config_v4.json b3b631b7 | wf_driver.py f7db21c3 | wf_xcheck.py 583cee96 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0004 | 1 | PASS | wf_config_v4.json b3b631b7 | wf_driver.py f7db21c3 | wf_xcheck.py 583cee96 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0005 | 1 | PASS | wf_config_v4.json b3b631b7 | wf_driver.py f7db21c3 | wf_xcheck.py 583cee96 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0006 | 1 | FAILED | wf_config_v4.json b3b631b7 | wf_driver.py f7db21c3 | wf_xcheck.py 583cee96 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0008 | 1 | PASS | wf_config_v5b.json 04b7a77e | wf_driver_v3.py 31145655 | wf_xcheck_v2.py 626f7780 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0007 | 1 | PASS | wf_config_v5b.json 04b7a77e | wf_driver_v3.py 31145655 | wf_xcheck_v2.py 626f7780 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0009 | 1 | PASS | wf_config_v5b.json 04b7a77e | wf_driver_v3.py 31145655 | wf_xcheck_v2.py 626f7780 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0011 | 1 | FAILED | wf_config_v5c.json 6192a02c | wf_driver_v3c.py 42e09dd7 | wf_xcheck_v2.py 626f7780 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0010 | 1 | PASS | wf_config_v5c.json 6192a02c | wf_driver_v3c.py 42e09dd7 | wf_xcheck_v2.py 626f7780 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0006 | 2 | PASS | wf_config_v5b.json 04b7a77e | wf_driver_v3.py 31145655 + wf_resume_xcheck.py | wf_xcheck_v2.py 626f7780 | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0011 | 2 | FAILED | wf_config_v5e.json fe16a2bc | wf_driver_v3e.py d90833a7 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | local |
| 0012 | 1 | PASS | wf_config_v5d.json d1ae7413 | wf_driver_v3c.py 42e09dd7 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |
| 0011 | 3 | PASS | wf_config_v5e.json fe16a2bc | wf_driver_v3e.py d90833a7 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |
| 0013 | 1 | PASS | wf_config_v5g.json ff5603c2 | wf_driver_v3g.py 476a5ba1 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |
| 0014 | 1 | PASS | wf_config_v5g.json ff5603c2 | wf_driver_v3g.py 476a5ba1 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |
| 0016 | 1 | PASS | wf_config_v5g.json ff5603c2 | wf_driver_v3g.py 476a5ba1 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |
| 0015 | 1 | PASS | wf_config_v5g.json ff5603c2 | wf_driver_v3g.py 476a5ba1 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |
| 0017 | 1 | PASS | wf_config_v5g.json ff5603c2 | wf_driver_v3g.py 476a5ba1 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |
| 0018 | 1 | PASS | wf_config_v5g.json ff5603c2 | wf_driver_v3g.py 476a5ba1 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |
| 0020 | 1 | PASS | wf_config_v5g.json ff5603c2 | wf_driver_v3g.py 476a5ba1 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | fetched |
| 0019 | 1 | PASS | wf_config_v5g.json ff5603c2 | wf_driver_v3g.py 476a5ba1 | wf_xcheck_v3.py c87a8a5c | run_full_wayformer_h5.py 10f28c94 | verify_full_h5_wf.py 4ee24535 | wf_native.py cb660212 | poll |

## space (decimal bytes)
| time (243) | label | free on /mnt/disk1 | Wayformer committed (driver) |
|---|---|---|---|
| 2026-11-21T00:51:56+0800 | driver start mode=gate | 6,630,547,832,832 | 0 |
| 2026-11-21T01:18:57+0800 | driver start mode=gate | 6,630,500,372,480 | 0 |
| 2026-11-21T01:32:11+0800 | driver start mode=batch | 6,630,026,084,352 | 442,380,288 |
| 2026-11-21T03:17:03+0800 | driver end | 6,605,944,893,440 | 442,380,288 |
| 2026-11-21T10:44:48+0800 | driver start mode=run | 6,605,793,583,104 | 442,380,288 |
| 2026-11-21T21:35:24+0800 | after 5 batches | 6,348,992,507,904 | 240,386,551,808 |
| 2026-11-21T22:31:25+0800 | driver start mode=run | 6,348,955,992,064 | 240,386,551,808 |
| 2026-11-22T04:11:16+0800 | driver end | 6,239,786,516,480 | 240,386,551,808 |
| 2026-11-22T05:24:00+0800 | driver start mode=run | 6,186,000,965,632 | 240,386,551,808 |
| 2026-11-22T08:55:11+0800 | driver end | 6,132,638,691,328 | 402,629,951,488 |
| 2026-11-22T09:55:12+0800 | driver end | 6,079,801,614,336 | 455,903,485,952 |
| 2026-11-22T10:07:26+0800 | driver start mode=run | 6,079,801,462,784 | 518,903,119,872 |
| 2026-11-22T10:10:14+0800 | driver start mode=run | 6,075,921,100,800 | 518,903,119,872 |
| 2026-11-22T14:02:11+0800 | driver end | 5,921,088,786,432 | 571,912,032,256 |
| 2026-11-22T15:22:36+0800 | driver end | 5,921,069,834,240 | 624,765,292,544 |
| 2026-11-22T15:33:17+0800 | driver start mode=run | 5,921,066,201,088 | 624,765,292,544 |
| 2026-11-22T23:39:18+0800 | after 15 batches | 5,701,925,421,056 | 777,464,664,064 |
| 2026-11-23T08:48:38+0800 | after 20 batches | 5,476,053,319,680 | 1,069,328,011,264 |
| 2026-11-23T08:48:38+0800 | driver end | 5,476,053,319,680 | 1,069,328,011,264 |
SPACE_GATES 24 all_ok=True min_free_after_worst_case=5,407,450,677,248 (over 24 gates holding it)
MIN_FREE over 43 ledger rows 5,476,053,319,680 floor 4,000,000,000,000 OK
DEV_H5 REPORT_CL447_SUPPLEMENT_14.md:15 -> 50,936,357,525 bytes (on 241, built under supplement 14)
| output root | batch | attempt | status | 0.h5 bytes | allocated bytes |
|---|---|---|---|---|---|
| `gate-train-s02-batch-0001-wayformer-sample-a2` | gate-train-s02-batch-0001 | 2 | PASS | 441,647,341 | 442,380,288 |
| `train-s02-batch-0001-wayformer-full` | train-s02-batch-0001 | 1 | FAILED | - | - |
| `train-s02-batch-0001-wayformer-full-a2` | train-s02-batch-0001 | 2 | PASS | 23,854,441,378 | 23,884,615,680 |
| `train-s02-batch-0002-wayformer-full` | train-s02-batch-0002 | 1 | PASS | 56,403,701,464 | 56,474,259,456 |
| `train-s02-batch-0003-wayformer-full` | train-s02-batch-0003 | 1 | PASS | 56,255,469,603 | 56,325,259,264 |
| `train-s02-batch-0004-wayformer-full` | train-s02-batch-0004 | 1 | PASS | 51,272,174,353 | 51,336,232,960 |
| `train-s02-batch-0005-wayformer-full` | train-s02-batch-0005 | 1 | PASS | 51,857,474,945 | 51,923,804,160 |
| `train-s02-batch-0006-wayformer-full` | train-s02-batch-0006 | 2 | PASS | 62,919,169,279 | 62,999,633,920 |
| `train-s02-batch-0007-wayformer-full` | train-s02-batch-0007 | 1 | PASS | 57,569,766,353 | 57,641,725,952 |
| `train-s02-batch-0008-wayformer-full` | train-s02-batch-0008 | 1 | PASS | 50,803,331,814 | 50,865,758,208 |
| `train-s02-batch-0009-wayformer-full` | train-s02-batch-0009 | 1 | PASS | 53,669,321,675 | 53,735,915,520 |
| `train-s02-batch-0010-wayformer-full` | train-s02-batch-0010 | 1 | PASS | 53,206,555,667 | 53,273,534,464 |
| `train-s02-batch-0011-wayformer-full` | train-s02-batch-0011 | 1 | FAILED | - | - |
| `train-s02-batch-0011-wayformer-full-a2` | train-s02-batch-0011 | 2 | FAILED | - | - |
| `train-s02-batch-0011-wayformer-full-a3` | train-s02-batch-0011 | 3 | PASS | 52,787,589,507 | 52,853,260,288 |
| `train-s02-batch-0012-wayformer-full` | train-s02-batch-0012 | 1 | PASS | 52,943,363,611 | 53,008,912,384 |
| `train-s02-batch-0013-wayformer-full` | train-s02-batch-0013 | 1 | PASS | 51,343,251,189 | 51,406,127,104 |
| `train-s02-batch-0014-wayformer-full` | train-s02-batch-0014 | 1 | PASS | 53,580,076,368 | 53,646,798,848 |
| `train-s02-batch-0015-wayformer-full` | train-s02-batch-0015 | 1 | PASS | 66,192,011,175 | 66,274,357,248 |
| `train-s02-batch-0016-wayformer-full` | train-s02-batch-0016 | 1 | PASS | 47,587,954,783 | 47,646,445,568 |
| `train-s02-batch-0017-wayformer-full` | train-s02-batch-0017 | 1 | PASS | 64,381,676,609 | 64,463,446,016 |
| `train-s02-batch-0018-wayformer-full` | train-s02-batch-0018 | 1 | PASS | 57,102,431,121 | 57,173,962,752 |
| `train-s02-batch-0019-wayformer-full` | train-s02-batch-0019 | 1 | PASS | 56,241,868,147 | 56,312,909,824 |
| `train-s02-batch-0020-wayformer-full` | train-s02-batch-0020 | 1 | PASS | 47,575,838,025 | 47,638,671,360 |
TRAIN_PASS_0H5 1,067,547,467,066
ALL_ROOTS_ALLOCATED 1,069,328,011,264 (distinct output roots, latest receipt each: gate, 20 PASS, failed products kept)
CAP train PASS 0.h5 + dev 0.h5       1,118,483,824,591 cap 2,250,000,000,000 OK
CAP all roots allocated + dev 0.h5   1,120,264,368,789 cap 2,250,000,000,000 OK

FINAL_TABLE CHECKS_PASS stops=0
