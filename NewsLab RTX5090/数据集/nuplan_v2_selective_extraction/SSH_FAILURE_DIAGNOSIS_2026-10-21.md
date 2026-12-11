# SSH 连接失败诊断（只读）

日期：2026-10-21，Asia/Shanghai。状态：已定位到认证阶段附近，根因未确诊。
本轮读取已有日志、本机SSH有效配置和公钥文件元数据，查阅公开协议资料；未再次连接服务器、未修改任何配置。

## 已确认的事实

1. 历史split_registration_v1的connection_notes.txt及脚本共同记录：成功方式是Windows OpenSSH加C:\Users\12254\.ssh\id_ed25519；当时WSL密钥失败。
2. 20261021T103949+0800_0eb3d9b2的详细日志显示TCP建立、SSH版本交换、密钥交换成功；服务端主机指纹匹配已有known_hosts。
3. 同一日志到达Offering public key / Server accepts key，随后连接关闭。没有Authenticated to、认证成功或远程会话建立的记录。
4. 此前本地ssh-keygen可以加载Windows私钥并导出匹配公钥；没有私钥损坏或需交互passphrase的已知证据。未读取或输出私钥内容。
5. 用户报告手动密码连接也被denied，但未提供完整输出，不能假定密码已核实无误，或与密钥连接是同一种失败原因。
6. 11:46的重试只有Connection closed by 10.4.42.243 port 22短错误，不能仅凭它证明与10:39详细日志有完全相同的内部原因。
7. Windows有效配置显示host/user/port正确，使用明确指定的现有key；没有输出代理配置。不能因此排除VPN路径上的所有中间设备。
8. 所有失败均未运行远程nvidia-smi及其他任务命令；GPU/磁盘占用与服务端认证日志目前未知。

## 解释与排查优先级

公钥方法允许先询问服务端是否接受某公钥，再发送私钥签名。Server accepts key对应的探测通过，不等于完整签名认证或账号准入成功。[S1]

优先检查服务端此账号的认证日志及PAM/账号准入状态。若密码确认无误仍拒绝，锁定/过期/账号策略等更值得核查；这是排查方向，不是已经证实的结论。PAM在开启时可对公钥和密码都作账号/会话检查。[S2]

其次检查签名认证处理、sshd子进程异常、服务端资源或登录防护策略。现有客户端-vv日志不足以区分“客户端是否已发出签名”和“服务端是否已验证签名”，不能简单断言所有问题都在服务端。

单纯VPN不通、端口被完全阻断、主机指纹变化、密钥交换算法不兼容，与已有详细日志不符，因此不是该次失败的首要解释。

MaxAuthTries是每条连接的尝试限制；不能把几次独立重连直接等同于触发此阈值。并发未认证连接限制与防护也需要服务端证据，不能仅凭重试次数断言IP已封禁。[S2]

不建议仅据本日志重置密码、替换密钥、改authorized_keys、改权限、重启sshd或服务器。

## 解决根因所需证据

让管理员只读检查2026-10-21对应服务器时间附近、用户thsxw的SSH认证记录（Ubuntu常见auth.log或ssh服务journal），同时核查账号有效性/PAM限制及认证进程异常。客户端记录时间含+08:00，须与服务器日志时区对齐。

若有管理员/其他有权使用的账户可正常登录，可据此判断问题是否主要限于thsxw；本任务不尝试别人的账号。用户完整密码错误原文有助区分认证失败与连接关闭。

当前任务继续保持未启动，无服务器修复或数据操作授权扩张。

## 公开来源摘录

S1：
- URL：https://www.rfc-editor.org/rfc/rfc4252.html#section-7
- 类型：IETF SSH认证协议标准（January 2006）。
- 访问日期/记录时间：2026-10-21约11:48，Asia/Shanghai。
- 短摘录：“To perform actual authentication, the client MAY then send a signature generated using the private key.”
- 支撑：公钥可接受性查询与真正签名认证是不同消息；认证完成还需要成功响应。
- 不支持：无法据该协议判定当前服务器的具体拒绝原因。

S2：
- URL：https://raw.githubusercontent.com/openssh/openssh-portable/V_8_9_P1/sshd_config.5
- 类型：OpenSSH Portable官方8.9p1版本配置手册源文件；本轮服务器banner为OpenSSH_8.9p1 Ubuntu。
- 访问日期/记录时间：2026-10-21约11:49–11:50，Asia/Shanghai。
- 短摘录：“PAM account and session module processing for all authentication types.”
- 字段：UsePAM、AuthenticationMethods、MaxAuthTries、MaxStartups；MaxAuthTries按connection计数。
- 支撑：这些是可能的认证控制机制；服务端实际启用哪些仍未知。
- 不支持：手册默认值不代表当前Ubuntu机器实际配置，不能当作已实测。

其他访问：
- OpenBSD当前手册https://man.openbsd.org/sshd_config用于初步索引；具体版本论证改用上述8.9p1官方源。
- Ubuntu jammy手册公开URL本轮抓取超时，未尝试认证或绕过，未用于结论。

本文件保存关键摘录，未保存全文镜像；自身SHA256另记于SSH_FAILURE_DIAGNOSIS_2026-10-21.md.sha256。

