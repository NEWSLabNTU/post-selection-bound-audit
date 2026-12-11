# C v1.10.2 — 仅修正必要同步 fontconfig helper

基于 v1.10.1；保留责任域 fence、单转换 worker、双 token 生命周期、v1.2 ledger、预算/4TB、旧 HELD 精确例外和历史内容绑定。没有服务升级、并行化、subreaper、系统设置或数据定义变更。生产授权仍 false。

## D 接合

重绑 `code/` 全部 **17** 个 `.py` SHA。把本包 `font_discovery_policy.json` 原样部署为新只读配置，在 C dispatch sidecar 加：

```json
{"sync_font_discovery":{"path":"<部署后的font_discovery_policy.json绝对路径>","sha256":"<该文件完整SHA>"}}
```

该 sidecar 仍按已有规则绑定计划/hash。C 在任何 reserve 前检查字体策略、实际 source、stdlib subprocess 和 binary 的完整 SHA；worker 再验，每次 helper 调用前再验。不填此字段仍为 deny-all；不能以缺字段的新真实 SDK 运行再次尝试。生产模式缺字段在预占前拒绝。

可先只读检查（不执行 fc-list、不导入 Matplotlib、不 reserve）：

```text
<同一解释器> -B <本包>/code/sync_font_discovery.py --policy <部署配置> --policy-sha256 <SHA>
```

## 明确允许的唯一调用链

D v0.42 实际源码 hash 已核对：`matplotlib/font_manager.py` 为 `e630f2e5a443227d06af60d9c3f3869cd815ab0c4958742f711e95095f31a868`。只允许该文件 `_get_fontconfig_fonts` 函数中 AST 对应的两个同步 check_output 调用点，全部 argv 与行号同时匹配：

1. `['fc-list','--help']`，256 行。
2. `['fc-list','--format=%{file}\\n']`，260 行。实际参数末尾是 **反斜线和 n 两个字符**；以机器 JSON 为准，禁止换成 newline。

新执行显式使用 `/usr/bin/fc-list`，完整 SHA `30ced2d92eb30d217b509070e5b38c5d061294f0e7da93cc2f2a8f4583799422`；不经 PATH 搜索。该绑定来自当前只读证据，不倒填旧失败 worker 的未知 PATH/执行路径。

实际 Python 3.9 `subprocess.py` 完整 SHA 为 `1d966866e1a2ea259d152b501be8ea69149eb00aca0ad32750488434c62018ef`。已核实其 POSIX 实现直接调用 `_posixsubprocess.fork_exec`，不是猜测另一版本的 `_fork_exec` 别名。对实际 21 参数布局校验：单一 executable、close_fds、无 cwd/env 覆盖、无新 session、无 preexec、无 UID/GID/umask 变更。

仅在已验证调用点的当前线程中，Popen 创建期间取得一次性许可；构造返回立即撤销。没有全局 fc-list 名称白名单，也没有放开任意 check_output/Popen。所有其他创建/setsid/setpgid/后台路径仍拒绝。子进程继承 writer SID/PGID，核实 PID/start-ticks/PPID，再同步 communicate/wait；全部成功等待才返回字体查询结果。runtime 预占/写前授权和 df 检查在 helper 前后保留。

每条 helper 记录在 `recordings[].process_boundary.child_calls`：实际 argv、PID/身份、开始/等待时间、返回码和输出 hash/字节数。首 ready 时间包含真实字体初始化开销，不优化缓存或改变测量定义。

策略为每条 30 秒 timeout、stdout 检查上限 8 MiB。超时、非零、身份或预算异常一律 RuntimeError 继续向上失败，不让 Matplotlib 的原异常捕获把它伪装成成功。**不发信号、不自动重试、不 close/commit**；超时 helper 的退出状态明确为未确认，PID/身份保留，失败的 ACTIVE/HELD 仍计费。不得把未确认退出当作已等待。

## 验收与停止规则

C 本机已过 24 项：9 helper 契约（含执行 D42 原函数 AST、两个精确 argv、真实本机同步子进程、help-only 配置拒绝、错误 SHA、调用点/逃逸参数、超时不发信号、非零和原始 fork 参数约束）、7 RPC 生命周期、8 身份域。Windows fixture 和模拟 raw fork 明确标注，**不是服务器完整 Matplotlib 导入 PASS**。

D 按根批准使用全新隔离命名空间，**同一个新版本完整一轮**重跑两个 Linux 对照、真实 151+1、index-only 与六项全部验收。不得沿用 v1.10.1 的 Linux PASS；不处理旧失败测试 token。无需另开字体缓存优化或第三方全库审查。

全通过后仅整理生产批准材料，不能自动执行生产。若再暴露需改变进程模型/生命周期、ledger 语义、授权边界或数据定义的非局部问题，**停止连环补丁并报告路线重新评估**。本包没有任何生产 close/resume/H5/train 批准。
