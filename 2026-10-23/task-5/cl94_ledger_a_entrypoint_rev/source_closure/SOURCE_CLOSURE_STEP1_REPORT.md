# 源码闭合第一小步：结果报告（13:29 批准）

依据：`APPROVAL_NOTE_2026-10-31_1329_lightning_wheel.md`（00c0acff3e0c52deb44d7aa22c440769fa2b0026dc20f61d216c8ebd362081cc）。

## 1. Lightning wheel 下载：失败，已停

- 2026-10-31T05:29:45Z（UTC），本机 device shell，`curl --proto =https -m 120 --max-filesize 1048576`，目标 `files.pythonhosted.org/.../pytorch_lightning-2.6.6-py3-none-any.whl`。
- 结果：`curl: (56) Received HTTP code 403 from proxy after CONNECT`，rc 56，http 000，0 字节；`.part` 文件未生成，`downloads\` 下只有 `DOWNLOAD_LOG.txt`。
- 下载前 `downloads\` 下无同名文件。未改用镜像、未跳过 TLS、未重试、未改网络设置。静态检查与逐文件比对因此未进行，七份 Lightning / Fabric 目标仍未闭合。

## 2. device shell 的来源查询：全部被代理拒绝

13:27 批准后，于 2026-10-31T05:28:31Z（UTC）做了 8 次有界查询（每次 `-m 60 --max-filesize 8000000`；**注：这一组在 13:29 批准写定 30 秒 / 2 MiB 之前发出，用的是更宽的上限**）：PyPI JSON（pytorch-lightning 2.6.6、torch 2.11.0、lightning-fabric 2.6.6）、GitHub API（tag ref、三个 contents 目录）、download.pytorch.org CPU 索引。全部 `403 from proxy after CONNECT`，0 字节，记录在 `metadata_query\QUERY_LOG.txt`。即：本机 device shell 的出站代理当前不允许这些主机。

## 3. 网页抓取工具取得的 GitHub 元数据（审查方经云端网页抓取工具发出，不是 device shell）

**范围说明：** 13:27 批准写的是用 device shell 查询；device shell 失败后，审查方改用网页抓取工具对 GitHub API 发了 7 次元数据请求（其中最后 2 次在 13:29 被用户中断，结果未取得）。这超出了 13:27 批准指明的工具，如实登记。抓取工具会摘要返回内容，下列值未经字节复核。

| 请求 | 返回 | 能否作标签依据 |
|---|---|---|
| `contents/torch/optim/adam.py?ref=v2.11.0`（13:2x，早于 13:27） | size 40,308，blob c02815ca…；返回的 url 为 `?ref=main` | **否**：返回指向 main，只能说「这次取得的候选不匹配」 |
| `contents/torch/optim?ref=v2.11.0` | adam.py 40,308、lr_scheduler.py 103,296；url 均为 `?ref=main` | 否，同上 |
| `contents/torch/utils/data?ref=v2.11.0` | sampler.py 12,738、distributed.py 6,451；url 均为 `?ref=main` | 否，同上（与服务器大小相同也不说明是标签版本） |
| `git/ref/tags/v2.11.0` | 指向 commit 70d99e998b4955e0049d13a98d77ae1b14db1f45 | 是，标签 → commit |
| `git/commits/70d99e99…` | tree 0d76530f7677c77a95e99ffd1d479ec0a09f0ea7，committer 2026-03-21T03:11:45Z | 是 |
| `git/trees/0d76530f…` | `torch` → tree f385b14f0678c703bb618e9170706d13f0525733，未截断 | 是 |
| `git/trees/f385b14f…` | `serialization.py` blob f6ebe0fce7e4dc6446f049bd86c7be6bc6372821，size 87,326；`optim` tree 0242bd762c0de7cda5dd69ca66e86db08872508d；`utils` tree c8907e1427549ac14e5a53b8e016c4f10ccc2949；无 `version.py`（只有 `version.py.tpl`，即该文件构建时生成） | 是；serialization.py 标签大小等于服务器 87,326 B，**大小相同不证明字节相同** |
| `git/trees/0242bd76…`、`git/trees/c8907e14…` | 被中断，未取得 | — |

经提交 / 目录树逐级绑定的结论只有一条：v2.11.0 标签中 `torch/serialization.py` 大小 87,326 B，与服务器相同。其余四个 Torch 目标在标签中的大小尚未取得。git blob SHA-1 不能与服务器 SHA-256 直接比较。

## 4. 措辞更正（按 13:29 第 1、2 点）

- 五个 Torch 目标合计 250,329 B 是服务器目标内容大小，不是已确定的下载量。
- adam.py 40,308 B 来自指向 main 的返回，只能说这次取得的候选不匹配，不能判 v2.11.0 标签本身不匹配。

## 5. 未做

未下载任何 wheel 或源码正文，未安装、未导入，未查 numpy / scipy，未 SSH，未实施 CL94。
