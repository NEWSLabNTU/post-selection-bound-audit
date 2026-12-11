# Claude cross-model review request — v0b04 fixed failure-evidence readback v1

请做一次二级工具复审。只读本地文件，不连接服务器，不打开数组，不修改真实 policy。

## 背景

v0b04 前 18 个父日志工程接受；第 19 个 `2021.07.22.17.54.22_veh-17` 为 `FAILED_PRESERVED`，本机只知道 extraction wrapper exit 4 / supervisor_error，具体原因未知。用户要求：先准备只读回传请求，Claude 核对后再由用户批准；查清原因前不准备下一批。

## 请重点核对

1. 远端脚本是否只读取固定根下 5 个白名单文件，且不会列目录、写服务器、读取 DB/地图/数组/其他路径。
2. 路径、非符号链接、普通文件、大小上限、完整 base64、SHA/大小绑定是否 fail-closed。
3. 四项预检是否在读取目标文件前执行，字段缺失/格式错误/超限是否拒绝。
4. runner 是否以 `shell=False`、原始脚本字节 stdin、二进制 stdout/stderr、单次 SSH、固定超时运行；是否拒绝额外/缺失/篡改文件。
5. gate 是否只允许恰好 3 个开关，一次尝试，要求 running=false、有效 hold、20分钟安静窗口、PASS复审，并可可靠 close。
6. 请求、init 草案、approval 模板的 SHA 和字段是否与实现一致。
7. 由于本机权限环境无法完成 `bash -n`，请逐行检查 shell 语法；这是明确披露，不得把未运行写成 PASS。
8. 合成测试是否走了真实 gate 和真实 runner 到 SSH Popen 边界，负例是否足够。

请给出 PASS/BLOCK、blocking 与 non-blocking 清单，并记录审查者身份、模型家族和会话是否 fresh。PASS 只表示工具/请求可交用户审批，不授权服务器动作或下一批。

