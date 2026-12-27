# D 盘清单删除报告 · 2026-12-12

执行时段 2026-12-12 14:29:00 +08:00 至 2026-12-12 14:29:01 +08:00。使用 Windows 普通用户权限。

## 第 0 步核对

清单路径为 D:\Codex\NewsLab RTX5090\数据集\d_drive_cleanup_20261212\D_DELETABLE_20261212.tsv。

| 检查项 | 结果 |
|---|---|
| SHA-256 | 077c90c0abc27a6c13204178cc66a75a14d05f34e73a4a03f5a77fb4089cd7fd，与指定值完全一致 |
| 表头 | path 为完整路径，bytes 为字节数 |
| 数据行和字节总数 | 373 行，162,829,788,154 字节，均与指定值一致 |
| 路径 | 373 个唯一的 D 盘绝对路径，均无通配符，均位于已核对的 7 个直接父目录，排除了 Codex、WSL、目录及重解析点 |
| 存在和大小 | 373 个普通文件均存在，逐项大小与清单一致 |
| VMware | 删除前本机会话可见 385 个进程，vmware.exe 和 vmware-vmx.exe 各 0 个 |

## 第 1 步逐文件删除

依照清单顺序，对每个文件单独执行 Remove-Item -LiteralPath。成功删除 370 个，合计 161,791,128,946 字节（150.680 GiB）。失败或无法核实 3 个。

### 失败路径与原因

- D:\LeStoreDownload\6172-2026-06-08120057-1780891257706.exe — Access to the path 'D:\LeStoreDownload\6172-2026-06-08120057-1780891257706.exe' is denied.
- D:\LeStoreDownload\9394-2026-07-02100516-1782957916072.exe — Access to the path 'D:\LeStoreDownload\9394-2026-07-02100516-1782957916072.exe' is denied.
- D:\LeStoreDownload\QQ9.9.31.49738_lenovo_x64.exe — Access to the path 'D:\LeStoreDownload\QQ9.9.31.49738_lenovo_x64.exe' is denied.

## 第 2 步核对与空间

逐项核对直接父目录中的全部文件和目录名，已确认 370 / 373 个清单路径不存在。

| D 盘可用空间 | 数值 |
|---|---:|
| 删除前 | 23,101,857,792 字节（21.515 GiB） |
| 删除后、写入报告前 | 184,893,538,304 字节（172.196 GiB） |
| 可用空间净变化 | 161,791,680,512 字节（150.680 GiB） |

### 删除后变空并保留的目录

- D:\3uTools9\Other
- D:\Users\12254\Documents\Virtual Machines\hamburger\caches\GuestAppsCache\appData
- D:\Users\12254\Documents\Virtual Machines\hamburger\caches\GuestAppsCache\launchMenu

## 校验说明

正文 SHA-256 为 8c8789c0475d525e4692cbb948a588ebe87a314574e84856104af5111148a606。范围为文件起始至本节标题前的全部 UTF-8 字节（含空行）。含本节的完整文件 SHA-256 在写入后计算，见交付回复。
