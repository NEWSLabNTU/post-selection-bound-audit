# APPROVAL NOTE — CL v0.97 G3a 残留验收启动（执行批准）

**说明**
- 本文逐字保存用户 2026-10-31 16:26（Asia/Shanghai）消息中的 G3a 批准部分。本附言优先于 G3a_EXECUTION_REQUEST_DRAFT.md 与提示文本。
- 审查方已在设备上逐项核对 SHA-256，均与用户原文一致：
  - G3a_EXECUTION_REQUEST_DRAFT.md：6c7b7140…（在 CL97 清单第 8 行）
  - run_g3a_start.py：907380fc…（清单第 19 行）
  - wait_wrapper_g3a.py：696bc011…（清单第 32 行）
  - 最终 stdin：f50b3261…（FINAL_STDIN_AND_RUNNER_SHA.txt 第 3 行）
  - READ_WRITE_LIST_CL97.md：073c989bf51b8771ff1818cbec7b5b700d65871c49817a177c2a5777414ff51a
  - G1 报告：89f26937a03f3e9ce77bbb57fa1bff8f96a0c8a960e2874c082342baeff1eee5
- runner 内置的批准行：`批准 CL v0.97：G3a 残留验收启动`（run_g3a_start.py 第 12 行）。

## 用户原文（逐字）

G1 部署成功的证据已核，可以推进。批准 CL v0.97：G3a 残留验收启动。 不要求返工工具。
G1 报告完整 SHA 为 89f26937a03f3e9ce77bbb57fa1bff8f96a0c8a960e2874c082342baeff1eee5。原始证据支持一次 SSH 成功、配置 SHA 和权限相符、load_config 返回 0、代码与产物树前后未变；sshd 未知项也没有被改写成通过。
以下作为本次批准原文：
1. 文件绑定
目录：D:\Codex\2026-10-23\task-5\cl97_0001_accept_g1_g3\

* G3a_EXECUTION_REQUEST_DRAFT.md：6c7b714098b4c84ad3e2a396c916fa00181a91b6a980a1386e78a24cba59fd01
* run_g3a_start.py：907380fccb456ecbecfefa04def6952defc039b5edd1cd5906ea37267c7de39a
* runner_common_cl97.py：f57be496935d271b536ecf389de470912cb40b9ff58fe51724b27f298fa9661b
* 等待 wrapper：696bc011ff81b129164dca481dfd7294d654942764e0244b2e44543743b17f22
* 最终 stdin：f50b32615e3ec7644ac221f4ac4a08f729d82511f4f6b9ee59b83b815f1fdb16
* READ_WRITE_LIST_CL97.md：073c989bf51b8771ff1818cbec7b5b700d65871c49817a177c2a5777414ff51a
* 已部署配置：629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2

2. 执行范围
仅对 token 675f6a5dba724b13a7c382cb01884083 启动一次既有 accept_residual。一次 SSH，等待上限 7,200 秒；启动后最多观察 120 秒即返回，不等待整场验收结束。
启动前按现有工具重读并执行既定判据。external 例外和本会话 sshd 结构例外按已批准条件逐项判断，保留原始未知值；两个阶段闸、部分余量检查及其余条件不放宽，不沿用 G1 的现场读数。
3. 写入授权
按上述读取／写入清单明确覆盖：固定 launcher 目录及其 spec、wrapper、日志、启动与退出记录；TOKEN 下驱动 run 目录、两份 plan、两个验收外壳的日志与回执、expected_set.json、verification.json、ACCEPT_RESIDUAL_REPORT.json；通过时的 ACCEPTANCE 记录；以及清单列明的 /tmp、/dev/shm 既有受限临时输出。
这不是只授权 launcher，也不授权修改原产物根、驱动、验证器、资源参数或另作账本处置。控制目录没有聚合硬上限的限制继续披露，失败残留按既定规则保留并登记。
4. 现场确认与停止规则
先核完整 SHA，不带 --confirmed 做本地列示。你在执行会话看过结果后，亲自确认其他会话、闲置终端和 VPN NEWSLAB442 状态，再进入唯一一次 SSH；本批准不代替现场确认。
一旦启动尝试发生，不论返回码为何，均不得再次启动。返回 0 只表示取得可用回执，回执仍可能记载启动失败、驱动失败或信号退出，必须读取其实际状态；不等于验收成功。返回 1、7、255、超时或结果不明，保存证据、如实报告后停，不重连、不发信号、不清理、不重试。
5. 本次到 G3a 报告为止
G3b、G4、D0 均另行批准。断连存活未在服务器上证明、原 -9 原因未定等限制，本次接受披露，不再为此加工具或前置研究。
G3a 回来后，核对启动判定、实际进程／回执状态和写入范围即可，然后推进 G3b。不会把这一轮再扩成新的控制机制审查。
