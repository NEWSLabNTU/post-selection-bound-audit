# D v0.44：地图锁失败的最小只读分类

结论：已证的是 **mkdir 调用被 guard 拒绝**，尚未证明本次实际需要新增目录、锁文件或地图数据写入。不能据此直接放宽 guard，也不能把后续可能的真实写入都称为无操作。

## 1. 当前目录状态，不冒充历史证明

唯一一次新只读 SSH 先执行 nvidia-smi，随后仅读取两个部署源码文件、目标 `.maplocks` 的 lstat 和目录项。无 SDK 导入，无 mkdir，无锁操作，无服务器新文件，无权限修改。

服务器取样时间 `2026-10-25T00:21:45.957503410+08:00`；本机开始/结束 UTC 为 `2026-10-24T16:25:37.643369+00:00` / `16:25:38.410365+00:00`。两时钟分别记录，不混为同一时刻。

目标：`/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0/.maplocks`。

当前是非 symlink 的目录，inode `474224767`，mode `040755`，uid `1000090`，gid `1000001`，logical/allocated 均 `4096 B`，目录项 0；mtime/ctime 均 `1792202822138692658 ns`。时间早于失败，与“既有目录”的解释相容，但不是失败前独立快照，不能证明整个期间一直存在或未被改动。v0.43 没有记录失败前该目录的 stat，历史存在性仍未证。

## 2. mkdir flags 与拒绝位置

当前部署 `gpkg_mapsdb.py:83–84`：

```python
self._map_lock_dir = os.path.join(self._map_root, '.maplocks')
os.makedirs(self._map_lock_dir, exist_ok=True)
```

未显式指定 mode，已取回的部署 Python `os.py:200` 默认 `mode=0o777`；未指定 dir_fd。`os.py:225` 仍先调用 `mkdir(name, mode)`，之后只捕获 `OSError`，在 `exist_ok` 且目标为目录时忽略它。v0.43 guard 的 `runtime_contract.py:228–255` 对此 audit event 先检查写入责任域；外部路径直接抛 `RuntimeError`，没有“已存在目录”特判。该异常不是 `OSError`，所以 `exist_ok=True` 不能消化它。

因此即使调用时目录存在，这套调用/guard 顺序仍可能发生相同拒绝。此次 traceback 本身不能区分“本来无须改变文件系统”与“目录确实缺失”。本轮没有执行 mkdir 来试验。

## 3. 后续锁文件生命周期：条件分支，未实际走到

- 构造函数 `gpkg_mapsdb.py:87` 在 mkdir 后调用 `_load_map_data`；97–101 遍历四城并加载 `lane_connectors`。
- `load_vector_layer:246–251` 构造实际 gpkg 路径；仅 `not os.path.exists(path_on_disk)` 时生成 `<location>_<layer_name>.lock`，调用 `_safe_save_layer`。
- `_safe_save_layer:230–236` 先 `open(lock, 'w')`（可新建或截断），再 `fcntl.flock(..., LOCK_EX)`，调用 blob store `save_to_disk(..., check_for_compressed=True)`；finally 解锁并关闭 fd。这里没有删除锁文件的操作，不能说关闭 fd 就删除锁文件。
- 若对应 gpkg 存在，这个函数的锁文件创建分支被跳过；但本轮没有 stat 四城 gpkg、没有运行地图读取，也没有审查其他 native 路径，不能宣布实际完整地图读取绝对无写入。
- v0.43 在第84行已失败，未到第87行；没有证据表明本次进入过锁文件或下载分支。源码存在远端分支不等于执行过远端分支；本轮没有读凭据、调用云接口或下载。

补充边界：同文件的 `vector_layer_names:279` / `_get_map_dataset:301` 另有 `save_to_disk` 调用。仅凭上述一个存在性分支，不能扩展成 SDK 全部地图操作无副作用的证明。本轮未继续追踪这些路径。

## 4. 证据绑定与剩余决定

当前部署源码：

- `nuplan/database/maps_db/gpkg_mapsdb.py` SHA `f8e200475596b4a4c7ba7a5ada9bf8a26d99024bf1817bb5a86d3d07d82f70e1`。
- `nuplan/common/maps/nuplan_map/map_factory.py` SHA `b8373566478cead45d780d3c0832a27b2e5f0291bf2f756a8248c4cdbbdaaa03`；`get_maps_db:48` 实例化上述类。
- 复用 v0.42 已取回的 `os.py` SHA `308a2b8820449cfdbaa625b7269e2631054bcc1d0bd8fef134e0d45acce67fe7`。
- v0.43 已运行 guard SHA `389092d59536e8c5490dd9440520f65d697afba04f865012ec4eca3dacdac122`；原完整失败日志 SHA `375330ab9ab67de8cc5fe2985b54ef449089f8af89e0216d1033f8dac5bec888`。

前两份源码哈希是此次取回时的绑定，并非失败瞬间另外记录的 SDK 文件哈希。原 traceback 路径与当前取回路径一致，但不虚构历史不可变性证明。

供根/C 路线重评的最窄分类：无条件 `exist_ok` mkdir 与写域 audit 的兼容性拒绝已定位；“实际需要新的地图写入”仍未证。是否以及如何在不改变账本/数据定义/生命周期的前提下解决，交根决定，本轮不提供可自动执行的放行或修补。

本轮没有补试、没有新生产操作、没有修改 C/D 生产代码。旧测试 HELD 与生产两笔 HELD 均未触碰；v0.43 自有进程退出证据原样保留，此次没有重新启动或发信号。
