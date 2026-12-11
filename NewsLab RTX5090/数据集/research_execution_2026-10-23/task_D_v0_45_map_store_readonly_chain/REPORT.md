# D v0.45：地图 store / 向量读取链有界只读补证

## 决策结论

当前文件和已核源码支持 **A 的条件路径**：四城 gpkg 都在本地；当 `NUPLAN_DATA_STORE=local` 且这些文件保持存在时，构造函数后续向量加载跳过 lock/open/save 分支，LocalStore 的额外 `save_to_disk` 本身为空操作。没有发现本次必须下载、创建锁文件或生成 raster cache 的证据。

但这 **不是原失败进程 LocalStore 的运行证明，更不是重试批准**。原 worker 已退出，未保存实际 store 类型或选择环境值；本轮新 SSH 的 unset/default-local 不能倒证旧进程。四城文件未重算大文件 SHA，限定范围内也未找到其既有完整 SHA 登记，当前大小/可读不等于完整性验证。保持 stoprule，不改实现、不运行 SDK、不补试。

## 1. 确切输入与四城当前状态

v0.43 的 `c_dispatch_spec.json` 绑定 map root：
`/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0`。

`anchor_81_adapter.py:85–88` 将 dataset map version 固定为 `nuplan-maps-v1.0`；原清单 `map_version` 字段在此位置实际传给 NuPlanScenario 的 map name。首笔 `2021.08.25.17.55.51_veh-41` 的该值为 `us-ma-boston`，不是凭目录顺序猜城。

读取 `nuplan-maps-v1.0.json`（50,662 B，SHA `b9c0a62335dded8b25e634bc63e3f271908b6f4f803398f0250ef7769facc504`），按 GPKGMapsDB `_get_gpkg_file_path:362–370` 的 `{location}/{version}/map.gpkg` 规则解析：

| map root 下相对路径 | logical B | allocated B | 当前类型 / 可读 |
| --- | ---: | ---: | --- |
| `sg-one-north/9.17.1964/map.gpkg` | 317,575,168 | 317,579,264 | 普通文件、非 symlink、O_RDONLY 打开关闭成功 |
| `us-ma-boston/9.12.1817/map.gpkg` | 254,087,168 | 254,091,264 | 同上 |
| `us-nv-las-vegas-strip/9.15.1915/map.gpkg` | 523,767,808 | 523,771,904 | 同上 |
| `us-pa-pittsburgh-hazelwood/9.17.1937/map.gpkg` | 186,761,216 | 186,765,312 | 同上 |

服务器取样 `2026-10-25T00:28:33.119144313+08:00`；详细 mode/uid/gid/mtime/ctime 见 `CHAIN_EVIDENCE.json`。没有读取四个地图 payload，没有对它们新算 SHA。仅浅查 map root、其 `extracted` 父目录和 `maps` 父目录中 checksum/manifest/integrity/audit 文件名，没有找到候选；本机既有 anchor trial manifest 亦未找到 map.gpkg 的完整 SHA 记录。版本 JSON 各城顶层只有 `layers,version`，不能冒充 gpkg 完整性登记。不声称其他未查位置不存在登记。

## 2. 实际配置与 store 选择：明确区分已证和缺口

当前部署 `creator.py:17` 是 `os.getenv("NUPLAN_DATA_STORE", "local")`，在模块导入时求值；`create_mapsdb:41–54` 转 `create`；74–76 的 local 分支返回 LocalStore。77 行“Default to S3”注释与17行实际默认值不一致，判断依实际代码而非注释。

本轮新 SSH 仅查询两个非敏感 selector：`NUPLAN_DATA_STORE`、`NUPLAN_CACHE_FROM_S3`，均 unset；未读 URL、认证变量或环境整表，未导入 SDK。按当前进程值，代码会选择 local；该记录的 scope 明确是 `CURRENT_READONLY_SSH_NOT_DEAD_WORKER_ENVIRONMENT`。

原部署 launcher、D CLI/adapter、C lifecycle 均继承环境，并只覆盖 CPU/thread/runtime 路径等项，没有显式冻结上述 store selector，也没有留下 worker store class 回执。故原失败进程实际 selector / class 未证，不能仅凭默认值断言当时是 LocalStore。此次不尝试读取已不存在进程的环境，也不修改未来环境。

`LocalStore.__init__:16–23` 只检查目录与读/执行权限；`get:31–44` 用 `open(...,'rb')` 读到 BytesIO；`save_to_disk:46–54` 是 `pass`。LocalStore 另有 `put` 写方法，但所核这条向量加载路径不调用它。相对地，http 分支会建立 CacheStore；s3 可选缓存，CacheStore 的构造/缺失读取/保存可创建目录、下载与写文件。这些只是源码条件分支，本轮均未调用，不能据此声称曾发生远端访问。

## 3. 不只 constructor：实际 lock/open 条件与生命周期

复用 v0.44 当前 `.maplocks` 空目录证据，不重复扫描。其 logical/allocated 均4096 B、mtime/ctime均 `1792202822138692658 ns`；没有当前锁文件可列出 size/mtime/ctime。旧时间与批1–6之前已有目录的解释相容，但不是旧运行逐次无写入的证据；过去可能有过未留存条目，不能从当前为空倒证不存在历史写入、截断或删除。

- `gpkg_mapsdb.py:83–84`：无条件 `os.makedirs(..., exist_ok=True)`；这是 v0.43 实际被拒的调用，未继续至 `_load_map_data`。
- `87,97–101`：若该步可正常返回，构造函数对四城调用 `load_vector_layer(location,'lane_connectors')`，不是仅加载首笔 Boston。
- `load_vector_layer:246–251`：仅当该城 gpkg `not os.path.exists` 时，才构造 `.maplocks/<location>_<layer>.lock` 并调用 `_safe_save_layer`。当前四个已存在文件按这段条件都会跳过此锁分支；这是静态条件代入当前快照，不是失败时已执行证明。
- `_safe_save_layer:230–236`：`open(lock,'w')` 先于 `flock(LOCK_EX)`，语义是可创建、可截断（对应通常的 WRONLY/CREAT/TRUNC），不是只读 lock-open。未采到该分支的实际 syscall flags，不伪造数值。随后 `save_to_disk(..., check_for_compressed=True)`；finally unlock/close，不 unlink。若真需走到这里，不能只豁免 constructor 就认为写域问题解决。
- `_wait_for_expected_filesize:199–200` 对 LocalStore 直接返回；非 LocalStore 可能走远端元数据请求，未执行或授权。

## 4. 已核向量链与 raster 分离

已部署 ScenarioNet `utils.py` SHA 与此前实测版本一致。其地图流程为 metadata 的 `scenario.map_api`（495）→ route correction（522）→ `extract_map_features`（527）。后者179–200调用 `get_proximal_map_objects` 和 `_get_vector_map_layer(BOUNDARIES)`；交通灯位置303–306调用 `get_map_object(LANE_CONNECTOR)`。

当前 `NuPlanMap`：

- 构造函数37–80仅建立 vector/raster/object字典和层映射，没有构造时生成 raster cache。
- `get_proximal_map_objects:149–167`、`get_map_object:169–178`、nearest-map-object180–203及对应 lane/roadblock getter 都沿 vector层/对象数据框；`_get_vector_map_layer:270–273` → `_load_vector_map_layer:287–299` → `GPKGMapsDB.load_vector_layer`。
- vector载入最终 `gpd.read_file(..., layer='meta', engine='pyogrio')` 和 `pyogrio.read_dataframe`（gpkg259–263）；该路径没有调用 `vector_layer_names`、`get_gpkg_path_and_store_on_disk`、`_get_map_dataset` 或 raster `load_layer`。`drivable_area` 的 vector 特判也是从其他 vector层拼接，不转 raster。
- route_utils 的直接地图请求是 `get_proximal_map_objects`、`get_distance_to_nearest_map_object`、`get_map_object`，同属上述 vector方法；它还调用 BFS/地图对象图关系。本轮止于这条 Map API 的源级分派证据，不把未审全部 SDK/native 实现写成绝对无副作用。
- raster入口另外在 `NuPlanMap.get_raster_map_layer:103–107` / `_load_raster_layer:275–285`；可通向 GPKG `load_layer` → `_get_layer_matrix` → 缺缓存时 `_save_layer_matrix` / `np.savez_compressed`（415–449）。本次所核 converter 向量请求未进入这条入口，但不能外推任意后续运行皆不进入。
- GPKG其他方法确有额外 `save_to_disk`（279、301、346、358），但未从上述已核向量链调用；即便将来调用，只有已绑定 LocalStore 时才能援引其 no-op 语义，不能套给 CacheStore。

## 5. A/B 分类及保持停止

**A 条件路径得到静态与当前文件证据支持，但运行放行条件未完全闭合。** 不是“发现地图缺失/远端或缓存必需”的 B 事实。尚缺：旧 worker 实际 store class/selector 的历史绑定、四城完整 gpkg 登记 SHA（本轮未进行大文件重哈希）。这些缺口不通过默认值或当前文件存在来伪补。

根/C可据此重新评估是否能做严格 local/existing-vector 范围内的局部兼容修正；本轮不给出实现批准。若真实选择为 remote/cache、gpkg缺失，或必需 lock/open/truncate/raster-cache/write，则触及额外写域/认证边界，按 B 停止，不下载、不 mkdir、不移锁、不迁移地图。

原生产及全部测试 HELD 未触碰；无新运行、无 SDK 调用、无代码改动、无账本读写 API。两次只读 SSH 均已结束。停止规则继续生效。

## 完整源码绑定

`CHAIN_EVIDENCE.json`、`VECTOR_BINDING_EVIDENCE.json` 记录服务器路径、完整 SHA 和本机源码。关键值：

- creator：`5002e1ff5d234a7d73e2d7cdd80eb12b272a443998bc4e61a603e59734c547c7`
- LocalStore：`6ec6d7d97b617997dfad808fc78f75f18439b11edfaaf65da1c61128f04155a6`
- CacheStore：`206e348c64a2353eb089be844f0bec421517a400681feced50f7d65e5e281d9f`
- NuPlanMap：`d6552e031ce786ceebd41ba8bdb99244aafe5c3f75a5ec5dba7e4396c16dcb3f`
- ScenarioNet utils：`70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e`
- route_utils：`9fcd808b973c24944a96eea7df9bca6fb38f6b88566c863ab995146ac805161a`
- GPKG复用v0.44：`f8e200475596b4a4c7ba7a5ada9bf8a26d99024bf1817bb5a86d3d07d82f70e1`。

除已对照相同的既有源码外，当前取回 SHA 不声称是失败瞬间独立采集的不可变证明。
