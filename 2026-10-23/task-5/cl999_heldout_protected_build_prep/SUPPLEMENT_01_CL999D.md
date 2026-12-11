# CL999D 补充 01：补两处只读路径；清单照 CL999C 的办法加密送到 241；GPU0 按负责人 00:36 的话；接着做第 2 步

Kind: supplement
Tier 2 - 判错的代价是缓存或账本没照开发集的做法建；恢复途径：缓存与账本可在新目录重建；本件不读任何未来真值。
Action: run cache_build.py [C01]
写于 2026-12-08 00:51，会话「留出线7b」。收件方：「留出H5前提」，最近交付 `exec_build\cl999d\REPORT_CL999D_STOP01.md` [C02]。本件补充派发 CL999D [C03]，其余条款照旧。[N01]

## 1 裁定

1. **两处路径补进只读范围。** UniTraj 源树（开发集三份正式账本用的就是它 [C04]）与开发集对照输入目录 [C05]。只读，不写。漏列是我的错：写派发时没去查开发集正式运行实际读了哪些路径。[N01]
2. **清单照你的建议送到 241。** [N01]
   - 在 241 写入目录下生成密钥对，本机加密整份确认侧清单；241 上解密后先核摘要等于期望值（期望摘要文件 [C06]），不等即停；只取录制、车日、城市三列用；内容不打印、不进日志。[N01]
   - 明文清单作为文件留在 241 写入目录里，权限只给本人。理由：241 上的留出 H5 本来就含有这些录制的全部数据，清单不多给任何标签信息；整份送才能在 241 上核摘要，这比少暴露三列以外的几列更要紧。[N01]
   - 城市照你查清的取法：清单的 city 列，按车日取 [C07]。[N01]
3. **GPU0：照负责人 00:36 的原话“剩余显存够用就行”** [C08]。满占用或已有别的进程都不算阻碍。开跑前读一次 GPU0 剩余显存，报出来；跑时显存不足报错就停下报告，不换卡、不改 batch size。[N01]
4. **残留的只读 find：** 不停它。下一次调用时看它是否已退出，报出来即可。[N01]

## 2 接着做

从第 2 步接着做（入口与开发集对照），然后第 3–6 步。账本参数照你走查读到的开发集正式值；开发集当时跑在物理 GPU1，这次在 GPU0，第 2 步的逐字节对照正好检验换卡能否复现，不一样就停下报告。[N02]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl131_post_seed2_tools\tools
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\confirmation_recordings.csv
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision
FORBID | 243 | *
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D_STOP01.md | f8a453721d80a9df1c54cedf07240686db961aaf7f67cf1145973a33571bd977
C03 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999D_HELDOUT_CACHE_FORWARD.md | 74e125e6ce871a83b7a4929f650fe2a9690e8417fe3124bfb64713857735dd1e
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6373_10.4.42.241\stdout.txt | 61 | contains "--unitraj-root /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6376_10.4.42.241\stdout.txt | 12 | contains "D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133"
C06 | sha | T5\cl999_heldout_protected_build_prep\EXPECTED_HELDOUT_LIST_SHA256.txt | a0a89a0db687c37831abf33880bf7079ebce01c0766d7ca6d3f803aafd0ffc9b
C07 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\join_folds_city_01.txt | 1 | contains "in both 40 city_stratum equals list city 40 differ 0"
C08 | ruling | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\owner_message_2026-12-08_0036.txt | 2 | contains "剩余显存够用就行，100% 占用且有两个进程不是阻碍"
N01 | nocode | my rulings on the executor's two stop reasons, the GPU condition and the leftover read-only process
N02 | nonacceptance | continuation from step 2; the failing cases stay in the executor's acceptance plan
```
