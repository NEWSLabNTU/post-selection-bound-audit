# CL999A 补充 03 停止报告 01：三份真实交接物在权限为 0 的封存目录里，读到它们要先改封存目录的权限；真实配置还有几类输入不在本件 241 的读取范围里。241 上只读，未写任何文件 [C01][C09][C10]

Tier 1 - 判错的代价是为了读交接物去改封存目录的权限，或拿不全的输入写出正式配置；恢复途径：本轮在 241 上只做了两次只读探查，没有复制文件，没有改任何权限，W/inputs 没有新增文件。[N01]
Action: none
写于 2026-12-08 10:28，会话「留出套用连接」。补充 03 [C01]，回执 [C02]。交给「留出线7b」。[N01]

## 0 结论

- **停在动手之前。** 补充 03 第 2 节写明：要改禁用片段表、v5 代码清单或已绑模块才能过的，停下报告，不改检查让它通过 [C03]。读交接物要先改三处封存目录的权限，这件事不在本件的写入范围里，同属"改了才能过"，所以停下。[N01]
- **已核过的部分：**
  - 三张已发布回执的文件摘要，分别等于批准草稿第 26 行列的三个值 [C04][C05][C06][C07]；
  - 三份已发布绑定的文件摘要，分别等于各自回执里的 `binding_sha256` [C08][C11][C12][C13][C14][C15]；
  - 回执里的 `h5_sha256` 等于 `realbind.py` 绑定的开发集 H5 摘要 [C16][C17]，与补充 03 第 0 节第 1 条一致。[N01]
- **241 上没有写入，r3 还没写。** r3 的改动不依赖下面的答复，答复到了之后与复制、配置、P3、P4 一起交。[N01]

## 1 交接物不可达

- cl449 在回执提交之后，把 `sealed/s<系统>` 改名就位，并把这个目录的权限设为 0 [C09]。[N01]
- 241 上三处目录条目本身的 stat，都是 `directory mode 0 owner thsxw` [C10][C18][C19]。对其下 `HANDOFF.bin` 做 stat，三处都是 Permission denied [C20][C21][C22]。我没有列任何目录。[N01]
- 要读到 `HANDOFF.bin`，得先给目录加权限，读完再设回 0。这会改动封存目录的元数据，状态改变时间也会变。访问块只给了这三个文件的 READ，没有给这三处目录的修改权限 [C01]。[N01]
- **请定一种做法：**[N01]
  1. 在派发里明确授权我做：对三处 `sealed/s<系统>` 各加一次只读与进入权限；按确切路径把 `HANDOFF.bin` 复制进 W/inputs 下的新目录；核对复制件摘要等于回执的 `handoff_sha256`；再把目录权限设回 0 并复核。前后各记一次 stat，报告只给摘要与字节数。[N01]
  2. 由负责人亲手复制，我只核复制件的摘要与字节数。[N01]
  3. 其他做法。[N01]

## 2 真实配置还缺的输入

现在 W/inputs 里只有 `exposure_ho7b.json`、`window_attributes.csv`、`windows_ho7b.csv`、两份开发对照文件，以及两个 cl999e 传输目录 [C23][C24][C25][C26]。正式配置还要下面这些，它们都不在本件 241 的读取范围里：[N01]

- **安全键与受保护回执。** 它们在受保护构建根 `/home/thsxw/cl999_heldout_build` 下，CL999D 读它们用的就是这个根 [C27][C28]。补充 02 已定：按摘要复制进套用输入目录再读 [C29]。复制需要这个根的 READ。[N01]
- **参照文件与参照资产目录。** r2 演练用的参照文件在 `/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input` 下，参照资产目录是 `/home/thsxw/cl131/policy_real_cl231/runs/own/final` [C30][C31]。正式运行是否沿用同一份参照文件，以及它的路径，请一并定。[N01]
- **P3 的代码根。** P3 要做代码核对，所以 241 上要有一个按摘要核过的代码根。r2 的代码来源都不在本件读取范围里 [C32][C33][C34]：
  - 241 上的 `stage1_r2_retry/code` 与 `cl449_v5_frozen`；
  - PC 上 cl965 的 `exec2`（`anchor_keys_v1.py`、`coverage_v1.py`）。

  代码根放在 W/inputs 之下，还是另给一个写入目录，也请定。[N01]

## 3 定了之后我要做的

- **r3：**
  - 真实模式下，回执的 `h5_sha256` 必须等于 `realbind.py` 的值，替身模式维持"必须为空" [C16]；
  - 三张回执的文件摘要按系统内嵌为批准草稿第 26 行的三个值 [C04]。

  其余照补充 03 第 1、2 节。[N01]
- **其余交付：** 复制记录、真实配置及其摘要、P3 探查读数、P4 分支表，以及过提交检查的报告。[N01]

## 4 SSH 调用（都经包装器，每次先 `nvidia-smi` 与 `free -g`）

- 6463：W 与 W/inputs 的名字和大小，以及三处交接物的 `test -f`。只读 [C35]。[N01]
- 6464：三处封存目录条目的 stat。只读，不列目录 [C36]。[N01]

SUPERSEDED-OK SUPPLEMENT_02_CL999A.md 同目录的 SUPPLEMENT_03_CL999A.md 是补充 03，补充而不取代补充 02；这里引用的是补充 02 第 4 条的裁定

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999A.md | 8b1afd4db0f78840815445e59cb27e6869eb4481fcfff33f3932eb82bc503823
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_03_CL999A.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_03_CL999A.md | 22 | contains "停下报告，不改检查让它通过"
C04 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 26 | contains "bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317"
C05 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C06 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
C07 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
C08 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\bindings\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C09 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 362 | contains "os.chmod(sealed, 0)"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\stdout.txt | 7 | contains "s20261006 dir entry: directory mode 0 owner thsxw"
C11 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\bindings\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C12 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\bindings\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C13 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261006_a1_RECEIPT.json | regex "binding_sha256":"531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41" | exactly 1
C14 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261007_a1_RECEIPT.json | regex "binding_sha256":"491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0" | exactly 1
C15 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261008_a1_RECEIPT.json | regex "binding_sha256":"1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca" | exactly 1
C16 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 18 | contains "H5_SHA256 = 'ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa'"
C17 | output | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\receipts\CL984_s20261006_a1_RECEIPT.json | regex "h5_sha256":"ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa" | exactly 1
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\stdout.txt | 9 | contains "s20261007 dir entry: directory mode 0 owner thsxw"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\stdout.txt | 11 | contains "s20261008 dir entry: directory mode 0 owner thsxw"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\stdout.txt | 8 | contains "Permission denied"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\stdout.txt | 10 | contains "Permission denied"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\stdout.txt | 12 | contains "Permission denied"
C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6463_10.4.42.241\stdout.txt | 29 | contains "exposure_ho7b.json"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6463_10.4.42.241\stdout.txt | 30 | contains "window_attributes.csv"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6463_10.4.42.241\stdout.txt | 31 | contains "windows_ho7b.csv"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6463_10.4.42.241\stdout.txt | 25 | contains "cl999e_xfer"
C27 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 25 | contains "R=/home/thsxw/cl999_heldout_build"
C28 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s4_241_main.sh | 48 | contains "--safe-keys-sha256 a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c"
C29 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_02_CL999A.md | 29 | contains "受保护构建的安全键与回执按摘要复制进套用的无标签输入目录再读"
C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\prep_rehearsal_inputs_02.py | 25 | contains "RETRY = Path('/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input')"
C31 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\prep_rehearsal_inputs_02.py | 26 | contains "FINAL = '/home/thsxw/cl131/policy_real_cl231/runs/own/final'"
C32 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\make_launch_02.py | 21 | contains "S1 = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/code'"
C33 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\make_launch_02.py | 22 | contains "FIT = '/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen'"
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\make_launch_02.py | 15 | contains "EXEC2 = T5 / 'cl965_heldout7b_apply_entry/exec2'"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6463_10.4.42.241\meta.json | 5 | contains "dc2887f247765a113f8c1babe3179b2aa4582283ae4c05acede8becb5103a80d"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6464_10.4.42.241\meta.json | 5 | contains "8f8277611ece460c07d8f5a2fc46493c0b874d81f4656551564974b13fbb0dd4"
N01 | nocode | executor stop report: what was checked, why the step stops, options asked for, inputs missing from the access block, SSH calls
```
