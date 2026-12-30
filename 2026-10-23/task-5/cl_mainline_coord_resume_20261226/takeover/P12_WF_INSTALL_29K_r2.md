# P12 Wayformer 241 原域计量软件 WF29K01 [C4038][C4642]
Tier 1 - 独立新根，程序不执行 [C13][C4660] [C4801]。
Action: run
台北 2026-12-29 11:14 [C4801]。我批准在 12:10 前由统筹独占本次行政调用，向 10.4.42.241 由 C3895 发 C4821 原 --script 一次，--timeout 180 [C4801]。与原 AutoBot 进程独立目录和编号 [C4801]。只按原授权准备普通程序，不触输入、封存、标签、模型、真值或评分 [C13][C27][C1800][C3895][C4038][C4642][C4660][C4661][C4777][C4780][C4821] [C4801]。
1. 同一解释器，设备帮助后禁卡禁转储 [C4801]。仅在原用户下新建 P12_WF_29K01 和指定树，全部私有，不改父目录已有件 [C4801]。32 件 225396 字节，21 目录 [C4801]。按 C4785 第二列装 31 份软件加范围表 [C4801]。逐件原域同字节核回，回安装计数、固定摘要、目录身份和资源，另案执行 [C4785][C4786][C4817][C4818][C4819][C4820][C4821][C4824][C4825][C4826][C4827] [C4801]。
2. 新程序名命中文证保护，首拒保留，绝不借此打开任何保护件 [C4801]。引用首拒前记录与两清单，原工具没有直接查该源码 [C4801]。独立核本单既有包与全表、入口及第 74 行单独绑定 [C4801]。PC 3.9 不支持 strict 参数，另版先比长度再比每行，预期不改 [C4783][C4784][C4785][C4786][C4787][C4797][C4822][C4828][C4829][C4830][C4831][C4832][C4833][C4834] [C4801]。
3. 核 SSH 实退、原请求、双流、资源及完整清单，异常不重发 [C4801]。启动另单 [C3895][C4821][C4833][C4834] [C4801]。
SUPERSEDED-OK verify_WF_bundle_k.py 仅留首次异常脚本，以另版为准 [C4828][C4831][C4801]。
SUPERSEDED-OK verify_WF_bundle_k.txt 仅留首错记录，实际采信 r2 全项输出 [C4829][C4832][C4801]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C3895] ssh_log.py:12,36-58 literals only [C4954]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C3895] ssh_log.py:12,36-58 literals only [C4954]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /home/thsxw
READ | 241 | /home/thsxw/P12_WF_29K01
READ | 241 | /proc/meminfo
RUN | 241 | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\request.sh
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl_mainline_coord_resume_20261226\takeover\records
WRITE | 241 | /home/thsxw/P12_WF_29K01
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # [C4821] read-only executable, directory anchor or pinned input, new private children limited by WRITE [C4802]
NOWRITE | 241 | /home/thsxw  # [C4821] read-only executable, directory anchor or pinned input, new private children limited by WRITE [C4802]
```
SUPERSEDED-OK ssh_log.py 原站既定渠道，第 12 行两处路径是命令检查字串，只可读本机原程序中的两个常量。两处实目录禁止访问。第 36–58 行写出仅在本机审计目录 [C4954]。其他专项版本不适用 [C3895][C4201]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29k.json | d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f
C4660 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C4661 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_METER_FIRST_29K.txt | 6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362
C4777 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_FOREGROUND_29K_r2.md | 5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf
C4780 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12782_10.4.42.241\stdout.txt | 17f5617d27bcb97a2df28a857c39a684e3669233259b0ed7501baf6cfd9384d0
C4783 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\worker_wf_k.py | 74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577
C4784 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\stage_k.py | 43c592cc27e025ebe5429778c30d8d17da8a3565e8bfda9f425fcac5610ef7d9
C4785 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\WF_29K_STAGE.tsv | 91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299
C4786 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\WF_29K_RUNTIME.tsv | e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e
C4787 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\measured_wf_k.py | 42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78
C4797 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\records\outer_check_k.txt | d0bd1e16c5d9028ab3fc01581b24fc30ec53bedd62d22ea79f44daac1dd4e04a
C4817 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\FILES.tsv | c914a80b23111ecf0ad3a6ad2d112448acd65106d63c11814fd7e654c1f19a0b
C4818 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\build.py | 4044dd2bad3b773b182fa6adecca98c1aac329b236937825828d4f95fc1203d4
C4819 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\install.py.in | ec42d6ebb90475894e34bc09fa8ab2ac4d3cdec438eb31d15f64123349c314d1
C4820 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\records\build.txt | d393296d06ff1ffe992071fd35100b7f23230c85be1e02f73c87d6159a49b14a
C4821 | exec | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\request.sh | 9c94d97ac64b34cd54187364fd12a3159d3fc537bd3e2ed9f4106c50c95861f5
C4822 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\CLAIMS_HANDOFF_WF_29K.txt | 00db419bcdf5aa1f3a7905c93aa499c0a084c15ccbe5fc4823e28ed8028ee645
C4824 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\test_deploy.py | 2c0d60de8ab65cbff017b9ffbcbcc92814f220897224e3e07e24f50e41dd932c
C4825 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\PLAN.txt | 146b155ddc2fab75e86f875e6bc3c36191ee3656612da6edff80c90aa10867a7
C4826 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\records\test.txt | b1e413e9c104e10b1b79ef8c4fcb51f99c9a40054e3cb787c02a8b32d914b1c3
C4827 | sha | T5\cl_mainline_coord_resume_20261226\takeover\wfdeploy29k\records\pre.txt | 66af6bc57bcaf5d0ed09b2eceaf6394abd2572d82afee262ca4cc45fed76e379
C4828 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify_WF_bundle_k.py | a80ba095ce7060c22c35679c96aab8c02a556fbe84c0deaa0ae9bdc8e2719585
C4829 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_WF_bundle_k.txt | 46b142fbee81c1fb7907b3ce828d5cacaaf3628885daa131a7e62c25da1102f6
C4830 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\WF_verify_compat.diff | af5027143864e8e0dd90b06252e7cd4a30cb7226d2d907017ec30fce370d7a44
C4831 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify_WF_bundle_k_r2.py | 8628d79d2030005a709eb697d376dedae7fd201014b636e1e3f3ac07401ff250
C4832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_WF_bundle_k_r2.txt | 835e1b0df88636368afd00f37ce08a826203558c1f5c21bf897688397ad12eb7
C4833 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\HANDOFF_WF_29K_r2.md | 83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329
C4834 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\CLAIMS_HANDOFF_WF_29K_r2.txt | b37d8c1fdfc2ad942acee939be48691c848aed748cf653d5a3ad2d04a5991b61
C4954 | plan | LOG.P1-local-only
C4801 | plan | WF_INSTALL.P1-P3
C4802 | plan | WF_INSTALL.P2-exact-new-child
```
