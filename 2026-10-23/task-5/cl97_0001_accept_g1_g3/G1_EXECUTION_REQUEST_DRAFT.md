# G1 执行申请（草稿，未批准）：部署第 0001 批残留验收配置

状态：DRAFT。本文件不批准任何服务器操作。批准行：`批准 CL v0.97：G1 配置部署`。

## 绑定

- runner `run_g1_deploy.py` 0f1e8d17f6d191ae473ceb403bfc1783461e56c119f2b69388875095ca8ff168；公共部分 `runner_common_cl97.py` f57be496935d271b536ecf389de470912cb40b9ff58fe51724b27f298fa9661b
- 最终 stdin 00ed65db45a1992256659b0deb85ebeb4d3cfb4736e2cc11e455d9985c2e850d（284,600 B）
- 配置 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2（109,657 B，G0 已采纳）；基底 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2

## 一次 SSH 内做什么

`nvidia-smi` → 身份与时钟 → 写前核 → 排他创建 → 写后核 → 路径型 `load_config`。

- **写前核：** 目标不存在；基底配置 SHA 相符；`CODE` 清单、SHA、0444 不变；无运行中驱动或 `h5-*` scope；进程引用规则；`acceptance/TOKEN` 与记录不存在。任一不符不写。
- **唯一写入：** `CTRL/serial_config_c2r_v4_1_accept_0001.json`，`O_CREAT|O_EXCL`，0600 写入，fsync，`fchmod` 0444。
- **写后核：** 普通文件、非链接、0444、大小、全 SHA；`CODE` 清单与 SHA、`OUT` 树前后不变。
- **`load_config`：** 绑定解释器 `-B -I`，子进程，cwd = `CTRL`，参数不含产物路径。

## 须确认的取值

- **SSH 等待上限 1,800 s：** 我的提议，只是等待上限，不是预计时长。超时、255 或结果不明记 `remote_completion_unknown` 后停，不重连、不向远端发信号。
- **本会话 sshd 缺口：** 按附言第 3 点逐次判定，判据见 `TOOL_NOTES.md` §3 第 8 条与 `remote_lib_cl97.py` 的 `own_session_gap`。适用时判据保持 None，另记 `own_session_sshd_gap_accepted` 与实际身份，并写明风险接受。不沿用 G2 的 PID 1510837。

## 失败处置

- 写前不符：退出 6，不写。
- 排他冲突、写入失败或写后核不符：退出 7，已写部分原样保留并登记，不覆盖、不删除、不补救。
- `load_config` 失败：退出 8，文件保留，报告后停。
- 任何情况下 attempt 都已用掉，再跑退出 4。**启动前被拦也一样**，需你裁定后续。

## 披露

控制目录写入这一项有固定字节数，但 G1 不验收任何产物，也不代替 G3 的现场核验。G1 报告审阅后才批 G3a。CL94 D0 继续后置。

## 执行前核对

```bash
python -B run_g1_deploy.py "批准 CL v0.97：G1 配置部署"
```

先不带 `--confirmed` 跑一次，应退出 5、打印上述 stdin SHA、不建 attempt 目录（2026-10-31 已试过一次，相符）。批准后再带 `--confirmed "<批准原文>"`，从 PowerShell 运行。
