# 本轮批准与服务器启动诊断记录

日期：2026-10-21，Asia/Shanghai。
状态：NOT_STARTED_GATE_FAILED — SSH_AUTHENTICATION。

用户批准：
- “好的，我同意”批准STAT-INFERENCE的D1–D3及双分支方案。
- 在明确本批仅预检、校验、6887个训练/开发DB成员字节解压、报告后停止的范围后，用户指示“OK，开始执行吧”。
- 本记录引用当前会话，不伪造消息ID和批准的精确时间。

已完成本地工作：
- 新建研究协议v1.2、STAT-INFERENCE登记v1及解压规范v1.2，旧文件未覆盖。
- 规范批准已落实；统计实现/合成验证门仍开放。
- 校验现有SSH连接配置、公钥指纹及本机密钥可加载性，未读取或输出私钥内容，未尝试密码/新凭据。

服务器连接诊断：
1. 20261021T103702+0800_69ce06f0：WSL既有id_ed25519，返回Permission denied (publickey,password)，SSH退出255。
   公钥指纹：SHA256:7ZyjZae47b3U4zUHLF6TQo+E8BneanCTFfly6tCTG3Y。
2. 20261021T103911+0800_e81f5c50：Windows既有id_ed25519，连接被服务器关闭，SSH退出255。
3. 20261021T103949+0800_0eb3d9b2：同一Windows身份的单次详细诊断。
   TCP连接及密钥交换成功；服务器主机密钥匹配本机既有known_hosts。
   日志含“Server accepts key”，随后“Connection closed by 10.4.42.243 port 22”。
   这说明服务器接受了公钥探测，不等于完整签名认证和登录成功。
   公钥指纹：SHA256:sPAfCO+UVo+JapfFytxCcgGAuBSjGXEiOT3DX1+hgW4。
   本机ssh-keygen可用空passphrase正常加载该密钥并导出匹配的公钥，退出0；未输出私钥。
4. 日志不足以确定服务器关闭的具体原因；不能归因于GPU占用、磁盘、账号策略或其他用户操作。

审计更正：
- 各preflight_client.json由首版捕获器填写的authentication字符串固定为WSL路径；第2/3次实际使用Windows路径C:\Users\12254\.ssh\id_ed25519，以本记录及详细stderr为准。保留原始日志，不覆盖。
- first_remote_action字段表示拟发送的第一条远程命令nvidia-smi；认证均未成功，该命令实际没有执行。
- 上述ID是本地连接尝试ID，不是成功预检后按服务器时间建立的远端run。
- 没有服务器nvidia-smi/负载/磁盘数据，不能报告为已核查。
- 未在服务器建目录、上传、哈希ZIP、读取中央目录、解压、打开DB、启动CUDA或操作任何进程。

证据位置：
D:\Codex\NewsLab RTX5090\数据集\nuplan_v2_selective_extraction\result\
每个上述尝试目录保留preflight.stdout.txt、preflight.stderr.txt和preflight_client.json。

停止原因与恢复边界：
当前需要恢复“现有Windows实验室密钥可完成SSH登录”的条件。停止重复认证尝试，不修改authorized_keys、known_hosts、密钥权限、服务器配置，也不转用密码或其他认证。
恢复后先重新运行完整安全预检，再验收解压代码并按冻结规范执行；现有解压授权无需重复申请。此时真实源/目标状态均未知，不能越过预检直接启动工作。

本机交付不代表服务器执行成功。本次无数据文件写入或删除。

