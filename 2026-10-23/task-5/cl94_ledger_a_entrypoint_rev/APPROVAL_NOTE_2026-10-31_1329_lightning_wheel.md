# 批准附言 2026-10-31 13:29（用户原文，逐字）：Lightning wheel 下载与静态检查、Torch 来源有界查询

三份文件已独立核过，可以作为草稿收下。12 个目标文件的路径、大小和 SHA 均与 CL92 stdout 相符；CL94 v2 没有暗填配置，也没有预选 site 方案，仍不得派发。
我这边已从 PyPI 官方 JSON 取得 Lightning wheel 的直链、精确大小和完整 SHA，因此这一件不用再等一轮查询。
批准本机源码闭合的第一小步：下载并静态检查以下一个 Lightning wheel。

* 文件：pytorch_lightning-2.6.6-py3-none-any.whl
* 精确大小：853,045 B
* SHA-256：71f95c7b22f25c4f91cc659e1734bcdc6c69c8b66543f2ed2d78dbe29ce2f167
* 来源：[PyPI 官方发布元数据](https://pypi.org/pypi/pytorch-lightning/2.6.6/json)
* 下载：[该 wheel 的官方直链](https://files.pythonhosted.org/packages/4f/cf/ba8e4cc1b982ff6dc6f9fdef0e4074605438b82640f6270888a10e7e42c3/pytorch_lightning-2.6.6-py3-none-any.whl)

用本机 device shell 下载到 cl94_ledger_a_entrypoint_rev\source_closure\downloads\，不需要我操作浏览器。只新建，不覆盖已有文件；已有同名文件先核验。下载设置 120 秒超时、1 MiB 实际读取上限，大小或 SHA 不符就停并保留失败记录，不改用镜像或跳过 TLS 校验。
核验后可以把它当 ZIP 静态列目录，读取 RECORD、包元数据及清单所列的七份 Lightning/Fabric 目标源码，逐文件与服务器 SHA 比对。只将匹配结果登记为同字节副本；缺文件或不匹配照实留空。不得安装、导入、执行包内代码，也不自动下载依赖。安全解包时拒绝绝对路径、.. 和链接条目，输出仍只在 source_closure 内。
Torch 仍只批准有界的官方来源查询，不批准下载 wheel 或源码正文。
可以查官方 cu128／CPU 索引、PyPI 发布元数据及 GitHub 标签／提交／目录树元数据，记录精确文件名、大小、发布哈希和标签对应的 commit。每次请求最多 30 秒、最多 2 MiB，最多 10 次；不登录，不用令牌，不访问镜像。网络失败就报告，不改服务器网络或 VPN 设置。
两处措辞也要收窄：

1. 五个 Torch 目标合计 250,329 B，是服务器目标内容大小，不是已经确定的下载量。
2. 目前拿到的 adam.py 返回地址指向 main，所以只能说“这次取得的候选不匹配”，还不能据此判 v2.11.0 标签本身不匹配。先把 ref 绑定核清。

本轮只交下载校验、静态文件比对及 Torch 来源查询结果后停。numpy/scipy、Torch 大包、安装、import、SSH 和 CL94 实施均不在本批准内。
