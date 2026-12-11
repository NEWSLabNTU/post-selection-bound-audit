# 241 AutoBot-Ego 短跑逐动作复审

日期为 2026-11-18（台北）。申请 native Codex GPT‑6 Astra、xhigh。两名复审者的实际服务模型未披露，均为同家族暂定复审。

## 首轮与修正

- Fresh reviewer `/root/autobot_gpu_action_review` 对 SHA-256 `782f6babf700dedfdfbb7f8a236b4343a7a92bdb1989aa55e801f3fa6c48fca5` 给出 BLOCK。PyTorch 2.7.1 AdamW 初始化通过 Dynamo 依赖生成临时 Python 文件，超出首版仅允许本机结果写入的范围。WSL 同版本 CPU 路径确认此行为。 [保留首版](REVIEW_V1_BLOCK/SMOKE_ACTION.json)
- 修订明确申请本次私有 `/dev/shm` 目录，设置 TMP、HOME、缓存路径，限制 Python 的创建和写打开路径，并以单独受控的退出清理删除该目录。复审人指出中间版 `ulimit -f` 会受远端 shell 单位影响。最终改用 Linux `RLIMIT_FSIZE` 的 2,097,152 字节上限。 [保留中间版](REVIEW_V2_INTERIM/SMOKE_ACTION.json)

## 最终复审

- Fresh reviewer `/root/autobot_gpu_action_r2_review` 给出 PASS，0 项阻断。复审所见的最终 [SMOKE_ACTION.json](SMOKE_ACTION.json) SHA-256 为 `e53dfbe9bb8c17c9d912f8fa571ec73b99354d0801f5ad8e0073ca814c27fb8e`。
- 核对了单次固定 SSH、两次显存准入、PyTorch allocator cap、225 次更新预算、临时目录范围、清理时限、结果身份及完成判断。复审为静态。执行方在下面另登记离线验证。

## 本地验证

- 4 项离线测试通过，覆盖受控准入、结果缺失／超限拒绝、完整终态与原样载荷入口的 CPU 合成测试。
- WSL PyTorch 2.7.1+cu118 在 CPU 跑完 9 格、225 步，核对临时生成文件在私有目录，目录外 Python 写入被拒绝，单文件软硬限均为 2,097,152 字节。Bash 本地替身验证了退出与超时后的目录清理。
- `sh` 和 Bash 语法检查通过。本地替身对错误目标 IP 拒绝。最终精确命令在真实 policy 未授权时拒绝，未创建尝试目录。

计时含数值诊断，排除模型构造、数据准备和 GPU 状态查询。CUDA 驱动和库内存可能处于 PyTorch allocator 之外，按本进程观测采样披露。实际 241 准入与 CUDA 运行结果待用户批准后取得。 [确切请求](APPROVAL_REQUEST.md)
