# 复审 093 后动作二与本地修复报告

日期：2026-10-31（北京时间）  
状态：`STAT_REQUEST_UPLOAD_PASS / LOCAL_REPAIRS_SYNTHETIC_PASS / PENDING_CLAUDE_REVIEW`。

## 1. 动作二 stat-request-upload

用户绑定请求文档 `136686305e130ad7f8f1d3b8d3a806df88fb311b03a99b8b138f12e1a53ad1f8`、runner `eec570b62df6d6bb7795f113f4b6eb22fd233de57519d34c114d99f3f78f9930`、prepare `b26847054555c85b22b35ae4a41baa09c31b0434a9ec9ef1f244ebd13401794f`、finalize `b317e84ad0a69bc0e6dae97791bb76a77e591b068aa3da5618874b86e9390972` 和 canonical request `098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`，只批准动作二一次。

执行前静态核对 runner `require_policy` 的 30 个键和值，并确认 `FULL_STAT_REQUEST_UPLOAD_V1_ATTEMPT1` 不存在。固定 argv 唯一执行返回 0 后，在读取证据前已关闭全部动作、服务器连接和写入授权。

第 4 节验收 PASS：prepare/SCP/finalize 三步均 returncode 0、stream complete、transport error null、stderr 0 B。服务器回读 request：

- 路径：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/full_stat_v3_20261031/request.json`
- SHA-256：`098d537442ecb117abe9461a546e59bff1049a0f552d6a4aebd6374c22c01647`
- 大小：650,308 B
- hard links：1
- mode：400

prepare/finalize 预检分别为 load1 `21.90/21.51`、MemAvailable `39,574,756/38,808,464 KiB`、I/O PSI some avg60 `0.06/0.05`、full avg60 `0.04/0.04`，均满足固定门槛。没有重试或清理。独立验收报告 `STAT_REQUEST_UPLOAD_ACTION2_SECTION4_ACCEPTANCE_20261031.md` SHA-256 `68b148d81ea14e619e281edc1eb9aa3b4b25e714bfe81b8b2019304bd6dc9b7b`。

动作三 full-stat 未执行，未打开 DB/GPKG，未访问 `data/h5` 或 `runtime`。

## 2. 新版本实现

旧版保持不变：

- driver v2：`ecb30567c09dce0fd7b7cf39ed67e06f76505e18bd4e88b6f2576d6b0eba7f27`
- worker v1：`fa757717607f208e8dcd808169262b5e2e98539ce9a6293aa94fe70b64dec4c9`

新增：

- `formal_scaleout_driver_v3.py`：`9e814c889a96e5b87bb1b377108b75b5165ad271a322dcde0264cda52ccb41e9`
  - 固定 Windows CPython 3.9 和 `C:\Windows\System32\OpenSSH\ssh.exe`；
  - 单 SSH 上限 3,000 秒，即 1,800 + 1,080 + 120 秒；
  - Windows 超时只用 `process.kill()` 和 10 秒有界等待；文件中没有 `os.killpg`、`start_new_session` 或 POSIX signal 调用；
  - ledger 在读取链前即要求处于 work root 内；`parents.csv` 继续复用冻结 helper 的路径门禁；
  - plan/summary 分别版本化为 v3。
- `formal_scaleout_remote_worker_v2.py`：`d5ea9b1b9ab3ab19004bfa93f3b93314e22803aa5824ea4bee89ade8dc21d5a4`
  - request 版本化为 v2、result 版本化为 v3；
  - 强制 `--as=8589934592` 恰好一次；
  - 强制内层 `/usr/bin/timeout -k 5 900`；
  - 磁盘门禁固定为当前父日志 output cap 加 8 GiB reserve。

测试文件：

- `test_formal_scaleout_driver_v3.py`：`8eaf4b06ab4ac898676d722d8844802f77436ca1f1aa7559eae11c8a0bddcd2c`
- `test_formal_scaleout_remote_worker_v2.py`：`71984030079e18e51b5b202a89622926d5fc9fd405911209de84025942912e5f`

## 3. 合成测试

### Windows driver

解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9.13。

- attempt 1：16/16 PASS，exit 0；随后只删除 driver v3 中不可达的 POSIX 兼容分支，证据保留。
- attempt 2（最终代码）：16/16 PASS，0 skip，0.702 秒，exit 0。
- 最终 stderr SHA-256：`e730bf3c233db9b8243cdccb15da1aea5d64aa78a74500a408b9a2ae10a8127e`
- stdout SHA-256：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- exit-code 文件 SHA-256：`9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`

覆盖固定 Windows ssh 路径、`shell=False`、无 `start_new_session`、3,000 秒本机上限、Windows kill 超时、完整角色账本路径、表外 ledger 路径拒绝、`load_frozen_parents` 表外路径拒绝、非 `NOT_STARTED` 拒绝、60 秒冷却和首错停批。`Popen` 为 mock，没有网络连接。

### WSL worker

解释器：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python 3.9.25。

- attempt 1：11/11 PASS，0 skip，0.049 秒，exit 0。
- stderr SHA-256：`b23db4540e78d31d3d97e5c995cc388fb829f57785f743f35031b507d1fc36be`
- stdout SHA-256：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- exit-code 文件 SHA-256：`9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`

覆盖 address-space/timeout 精确值拒绝、非保守 PSI 后连续两次通过再启动提取、磁盘阈值差 1 B 即拒绝、stderr 逐字白名单、硬闸失败和进程超时。全部为合成文件；仅既有 first-D0 `stderr.bin` 用于 warning 字节回归，不读取数组、DB 或地图。

测试命令记录：

- `run_post093_windows_driver_tests_v1.ps1`：`1d664a59336eb39c2a6e44d02007584a953d3d54b230d6ec9822e099d09c6f86`
- `run_post093_windows_driver_tests_v2.ps1`：`42eae92586a8ca05cd9f6e3eeb5036c1d13a4a82fa7e1363f1dbf4074b190f21`
- `run_post093_wsl_worker_tests_v1.sh`：`670986840aadb894e590434489f59fbd833c16f983da0f8b3832bf7063bb9fdc`

这些 `.ps1`/`.sh` 是命令记录，不是生产实现代码。

## 4. 设计 v7

`FULL_EXTRACTION_DESIGN_DRAFT_POST093_V7_20261031.md` SHA-256 `6076e993cfa509d725ab4ef087125aa919b0f16cb2a4a2755e9035197631b81e`。它明确：

- stat report 上传服务器与四城 map report 回读本机是两个分别复审、分别批准的动作，跨机副本绑定同一 SHA；
- ledger 链在本机生成和首次验证，验证材料另批上传，服务器重新验证回执并生成硬链接，finalizer receipt 再另批回读；
- 首个 D0 导入固定使用 receipt v2，因为既有 supervisor receipt 是 v4 schema；
- 磁盘口径与 worker 统一为当前父日志 cap + 固定 8 GiB，每个父日志重新检查，失败关闭。

## 5. 完整 diff

- driver v2→v3：`602144ceeabcfee790428c28a34a2cf1345e2f80c83723aa62e2ea4083e849f3`
- worker v1→v2：`020a68eddad285d9192e536fa463dc9761a1bad162961ebdbf0e629c786425f5`
- driver test v2→v3：`540549e7c05f0effc26dc5bfc963984b91d67addbc838f1ec5132e3e63318c7c`
- worker test v1→v2：`f2e7348cd01c4f4c097ea7fb8bebbbba4912d2c3084a991371a66477afb207da`
- design v6→v7：`c5605a07453f63561bdddd5dafd5105b27a7008251e30e76058acae66c7e2711`

## 6. 边界

本地修复阶段没有连接服务器、读取真实 DB/GPKG/mini、安装依赖、使用 GPU、运行 loader/模型或作科学分析。没有自审。所有执行开关保持 false，`execution_forbidden=true`；动作三和后续真实批次均未授权。下一步仅交 Claude cross-family 复审。
