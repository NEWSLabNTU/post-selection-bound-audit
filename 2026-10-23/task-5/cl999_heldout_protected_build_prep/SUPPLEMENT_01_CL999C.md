# CL999C 补充 01：确认侧清单的确切路径（splits 子目录），从第 2 步接着做

Kind: supplement
Tier 2 - 判错的代价是第 2 步核错文件；恢复途径：清单核对按摘要比，文件不对就不通过、什么都不建，可重做。
Action: launch pb243_job_v4.sh [C01]
写于 2026-12-07 13:47，会话「留出线7b」。收件方：「留出H5前提」，最近交付 `exec_build\REPORT_CL999C_STOP01.md` [C02]。本件补充派发 CL999C [C03]，只改清单路径与访问块，其余条款照旧。[N01]

## 1 路径

- 停得对：派发把批准记录里的 `NL\数据集\split_registration_v2\` 直接接上了文件名，漏了子目录，是我的错。[N01]
- 确切路径：`D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\confirmation_recordings.csv`。[N02]
- 依据：同一次切分登记的开发集清单就在这个 `splits\` 子目录下，我 12-06 只读过它的表头 [C04]；切分登记报告把两份清单列在同一张正式文件表里，确认侧清单的摘要是 e0a2073f…（完整值见 [C05]）[C05]。我没有打开、列出或查看这个目录里的确认侧文件。[N02]
- 在这个路径上找不到，就停下报告，不在别处按名字找。第 2 步仍按摘要核对：文件不对，摘要就不相等，判定不通过，什么都不建。[N02]

## 2 接着做

从第 2 步接着做；开跑 243 作业前，照你说的再读一次两个正式根是否仍不存在、两台的可用空间。其余照派发。[N03]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\confirmation_recordings.csv
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_build
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/unitraj_av2_v1
WRITE  | 243 | /mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build
READ   | 241 | /home/thsxw
WRITE  | 241 | /home/thsxw/cl999_heldout_build
FORBID | pc  | T5\cl149_seed2_usability_gate
```

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C_STOP01.md | 55a58c3ea154f851e491973abae711791fb365ab764b355e3b165f9f8df4c335
C03 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999C_PROTECTED_BUILD_RUN.md | 4a17f78f17b4aec75ebfdddab0e1699161f5035ae779a2a2b6985680bad2807f
C04 | line | T5\cl999_heldout_protected_build_prep\DEV_LIST_HEADER_READ.txt | 1 | contains "(NL\数据集\split_registration_v2\splits\)"
C05 | line | T5\cl997_heldout7b_approval_package\SPLIT_REPORT_LINES_EXCERPT.txt | 8 | contains "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494"
N01 | nocode | scope of the supplement and the reason for the stop
N02 | nocode | the corrected path and its basis; the stop rule if the file is not there
N03 | nocode | continuation from step 2
```
