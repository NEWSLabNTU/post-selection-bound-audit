# v0b04 固定工程证据只读回传链本地测试报告 v1

## 结论

最终合成测试 PASS。没有连接服务器、没有修改真实 `execution_policy.json`、没有读取真实数据或数组。

## 实际覆盖

- Python 3.9 `-I -B` 对 runner 和 gate 做只读语法编译：PASS。
- parser 正例：5 个固定文件、二进制内容、大小与 SHA 绑定：PASS。
- parser 负例：把 `stderr.bin` 改成未授权文件名后拒绝：PASS。
- 真实 gate 在真实 policy 副本上执行 init → open → close：PASS；open 时恰好 3 个授权开关为 true，close 后全部为 false、`execution_forbidden=true`。
- 真实 runner 走到 SSH `Popen` 边界，仅替换 `Popen`；验证脚本原始字节 stdin、`shell=False`、固定输出解析和本地 readback：PASS。
- approval 负例：`other_mainline_server_action_running_user_confirmed=true` 被拒绝：PASS。

最终测试命令退出码为 0，输出：

`PASS: parser positive/negative, real gate init-open-close, real runner to SSH boundary`

## 测试过程中的两次本地失败（保留披露）

1. 首次把 policy 副本放在受限临时目录，gate 的原子替换被 Windows 拒绝；未触及真实 policy。改为工作区内临时证据目录。
2. 第二次临时 record 根未预建，runner 在建立 attempt 目录前 fail-closed；未启动 `Popen`。测试夹具随后预建父目录。

这两项是测试夹具问题，不是生产实现的服务器失败；最终测试从头重新运行并通过。

## shell 语法检查局限

脚本 SHA 固定且由 Claude 逐行复审。当前受限本地环境中：WSL 启动返回 `E_ACCESSDENIED`；Git Bash 启动因 MSYS named object 权限失败。因此没有伪称 `bash -n` 已成功。脚本尚未发送服务器，也未执行。Claude 应把脚本语法列为本次复审项。

## 固定 SHA-256

- runner：`8dec336578e635c5b3bf89ff8472ce539f8d619ef2aa10cbe2f2fb8cad37d591`
- gate：`a80465cd735718929452c2ec23deed8672b4572db8766c562d53b5bd1223811b`
- shell script：`8cd52e121322f346a23f643d8fb6f75f0b78fc173fb91e6c5ef638e5205795e4`
- test：`21519bde299974be23771cf5473336793fd2e1dd05307b7623950ce97ca37fea`
- request：`67d1cc8113317664b2336ee4dd449332c78c4f8c4d9e88a5368fc151e7a258da`
- init draft：`f1e396a96006f7d6a89788216cf28587d05a0bb4abc833c46f121549453f5b84`
- approval template：`abf81634af77e38ea7806740a54087dfc6fffcd592f364e91c09612c6ab90894`

