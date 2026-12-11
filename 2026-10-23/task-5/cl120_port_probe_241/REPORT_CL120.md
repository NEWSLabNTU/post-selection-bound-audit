# REPORT CL120：241 移植只读检查

- PROMPT：`PROMPT_CL120_port_probe_241.md`，SHA256 `cb8bc08352d7f0198801f887419b59f9b4725ba66b79b7febc3463156610438b`（已核，一致）
- 批准：用户「批准 CL120：241 移植只读检查」；第 0 步用户确认 VPN 已连接
- 本报告只做原文摘录与描述，不做推断。

## 0. 绑定文件 SHA256（运行前核对）

| 文件 | 期望 | 实际 | 结果 |
|---|---|---|---|
| `tool\probe_241.sh` | `ec6f6c01e13664114729b643e0f48b7a7ea54ebeba41169f61a5eee3adb0b345` | 同左 | 一致 |
| `tool\run_cl120.py` | `35f3f169aee8589f5be0d43724510bc0e1ba9a64b8fd67bc4adf0272f50781dd` | 同左 | 一致 |

## 运行

- 命令：`python tool\run_cl120.py probe`，只运行一次；SSH 共 1 次（`thsxw@10.4.42.241`），无重试。
- runner 输出原文：`10.4.42.241 probe: rc=0 end_marker=True`
- `run_record.json`：`start` 2026-11-10T00:45:40+08:00，`end` 2026-11-10T00:45:53+08:00，`rc` 0，`completed_marker` true
- `stdout_sha256` `30f20ea789aa98df7f1ab86a5f9418e9b33a91606073cb3e434384acd0f600b6`
- `stderr_sha256` `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`（SSH stderr 0 字节）
- 停止条件核对：rc 0；有结束标记 `=== end`；未超时。
- 未连接 243 或 139；按工具设计，服务器上没有写入、删除或移动文件，没有发送信号，没有分配 GPU 显存。

## 1. GPU 摘要与计算进程；主机、内存

```
=== gpu (checked first)
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 8252 MiB, 32607 MiB, 99 %
1, 19 MiB, 32607 MiB, 0 %
gpu_uuid, pid, process_name, used_gpu_memory [MiB]
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 605225, /mnt/evo/waynecheng191/env/WC/bin/python, 8224 MiB

=== host
newslab-server-241
2026-11-10T00:45:41+08:00
               total        used        free      shared  buff/cache   available
Mem:             125          50          25           2          49          71
```

## 2. editable finder / site-packages 绝对路径 / pip shebang

### 2a. `__editable___metadrive_simulator_0_4_3_finder.py`

第 9 行原文（完整）：
```
9:MAPPING: dict[str, str] = {'bridges': '/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/bridges', 'metadrive': '/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive'}
```

第 10 行（`NAMESPACES`）原文很长（99 个路径值），完整原文见 `evidence\probe\stdout.txt` 第 18 行。开头原文：
```
10:NAMESPACES: dict[str, list[str]] = {'bridges': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/bridges'], 'bridges.ros_bridge': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/bridges/ros_bridge'], ...
```
整理：本地对该行逐项计数，99 个路径值全部以 `/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/` 开头。

其余匹配行原文：
```
18:        if fullname in MAPPING:
19:            pkg_path = MAPPING[fullname]
26:        if parent and parent in MAPPING:
27:            return PathFinder.find_spec(fullname, path=[MAPPING[parent]])
52:        paths = NAMESPACES[fullname]
53:        if not paths and fullname in MAPPING:
54:            paths = [MAPPING[fullname]]
63:        if fullname in NAMESPACES:
78:    if not NAMESPACES:
```

### 2b. `__editable___scenarionet_0_0_1_finder.py`

```
9:MAPPING: dict[str, str] = {'scenarionet': '/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet', 'scenarionet_training': '/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet_training', 'tutorial': '/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/tutorial'}
10:NAMESPACES: dict[str, list[str]] = {'tutorial': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/tutorial'], 'scenarionet.tests': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests'], 'scenarionet.converter.argoverse2': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/converter/argoverse2'], 'scenarionet.converter.waymo.waymo_protos': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/converter/waymo/waymo_protos'], 'scenarionet.tests.test_dataset': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/test_dataset'], 'scenarionet.tests.script': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/script'], 'scenarionet.tests.local_test': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/local_test'], 'scenarionet.tests.test_dataset.nuscenes_1': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/test_dataset/nuscenes_1'], 'scenarionet.tests.test_dataset.nuscenes_2': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/test_dataset/nuscenes_2'], 'scenarionet.tests.test_dataset.nuscenes_0': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/test_dataset/nuscenes_0'], 'scenarionet.tests.test_dataset.nuscenes_4': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/test_dataset/nuscenes_4'], 'scenarionet.tests.test_dataset.nuscenes_3': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/test_dataset/nuscenes_3'], 'scenarionet.tests.test_dataset.overpass': ['/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/tests/test_dataset/overpass']}
18:        if fullname in MAPPING:
19:            pkg_path = MAPPING[fullname]
26:        if parent and parent in MAPPING:
27:            return PathFinder.find_spec(fullname, path=[MAPPING[parent]])
52:        paths = NAMESPACES[fullname]
53:        if not paths and fullname in MAPPING:
54:            paths = [MAPPING[fullname]]
63:        if fullname in NAMESPACES:
78:    if not NAMESPACES:
```

### 2c. site-packages 中提到 `/mnt/disk1` 的 `.pth` / `.egg-link` / `direct_url.json`

```
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/metadrive_simulator-0.4.3.dist-info/direct_url.json
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/scenarionet-0.0.1.dist-info/direct_url.json
```
（没有 `.pth` 或 `.egg-link` 文件名出现在输出中。）

### 2d. pip shebang

```
#!/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
```

## 3. 拷过去的仓库与 UniTraj 源码目录

原文：
```
=== copied_tree
/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch:
LICENSE
README.md
docs
requirements.txt
setup.py
unitraj

/mnt/evo/thsxw/unitraj_av2_v1/repos:
MetaDrive
ScenarioNet
configs
data_analysis.py
data_samples
datasets
evaluation.py
k_means.py
models
train.py
utils
```
说明（照脚本结构描述）：该节由两条命令组成，第一条 `ls "$B/repos" "$SRC"` 会打印带目录标题的两段；第二条 `ls "$SRC/unitraj"` 只有一个参数，不打印目录标题，输出紧接在后面。仅凭输出本身无法区分 `/mnt/evo/thsxw/unitraj_av2_v1/repos:` 标题下哪些行来自第一条、哪些来自第二条（`MetaDrive`、`ScenarioNet` 之后的 `configs` … `utils` 与第二条命令的位置相符，但输出中没有分界标记）。

## 4. 根目录 0001 的 `file_list.pkl`

原文：
```
type dict len 15772
('train-s02-batch-0001_sample-0-0-0', {'kalman_difficulty': array([[ 0.38926956,  0.69956427, -1.        ],
       [ 0.29042885,  0.2643087 , -1.        ],
       [ 0.32575867,  0.38222632, -1.        ],
       [ 1.37634641,  2.11804137, -1.        ],
       [ 0.48635887,  0.29069583, -1.        ],
       [ 2.58650188,  6.06748144, -1.        ],
       [ 0.09146828,  0.08806572, -1.        ],
       [ 0.28701829,  0.23576485, -1.        ],
       [ 0.34423892,  0.61534985, -1.        ],
       [ 0.2330938 ,  0.37011699, -1.        ],
       [ 0.12933817,  0.14178554, -1.        ],
       [ 0.1
('train-s02-batch-0001_sample-0-0-1', {'kalman_difficulty': array([[ 0.38926956,  0.69956427, -1.        ],
       [ 0.29042885,  0.2643087 , -1.        ],
       [ 0.32575867,  0.38222632, -1.        ],
       [ 1.37634641,  2.11804137, -1.        ],
       [ 0.48635887,  0.29069583, -1.        ],
       [ 2.58650188,  6.06748144, -1.        ],
       [ 0.09146828,  0.08806572, -1.        ],
       [ 0.28701829,  0.23576485, -1.        ],
       [ 0.34423892,  0.61534985, -1.        ],
       [ 0.2330938 ,  0.37011699, -1.        ],
       [ 0.12933817,  0.14178554, -1.        ],
       [ 0.1
strings_starting_with_/mnt/ (first 1000 entries): 1000
```
说明：前两项在 600 字符处被截断，输出中看不到 `/mnt/` 字符串本身，也看不到是哪一个字段；只有计数 1000。

## 5. 拷过去的 `unitraj/datasets/base_dataset.py` 路径相关行（grep 原文）

```
30:            self.data_path = config['val_data_path']
32:            self.data_path = config['train_data_path']
46:        for cnt, data_path in enumerate(self.data_path):
47:            phase, dataset_name = data_path.split('/')[-2],data_path.split('/')[-1]
48:            self.cache_path = os.path.join(self.config['cache_path'], dataset_name, phase)
53:                file_list = self.get_data_list(data_usage_this_dataset)
55:                if os.path.exists(self.cache_path) and self.config.get('overwrite_cache', False) is False:
56:                    print('Warning: cache path {} already exists, skip '.format(self.cache_path))
57:                    file_list = self.get_data_list(data_usage_this_dataset)
60:                    _, summary_list, mapping = read_dataset_summary(data_path)
62:                    if os.path.exists(self.cache_path):
63:                        shutil.rmtree(self.cache_path)
64:                    os.makedirs(self.cache_path, exist_ok=True)
72:                    data_splits = [(data_path, mapping, list(data_splits[i]), dataset_name) for i in range(process_num)]
76:                        with open(os.path.join('tmp', '{}.pkl'.format(i)), 'wb') as f:
84:                    file_list = {}
86:                        file_list.update(result)
88:                    with open(os.path.join(self.cache_path, 'file_list.pkl'), 'wb') as f:
89:                        pickle.dump(file_list, f)
91:                    data_list = list(file_list.items())
95:                        file_list = dict(data_list[:data_usage_this_dataset])
97:            print('Loaded {} samples from {}'.format(len(file_list), data_path))
98:            self.data_loaded.update(file_list)
102:                for data_path in file_list.keys():
103:                    with open(data_path, 'rb') as f:
112:        with open(os.path.join('tmp', '{}.pkl'.format(worker_index)), 'rb') as f:
114:        file_list = {}
115:        data_path, mapping, data_list, dataset_name = data_chunk
116:        hdf5_path = os.path.join(self.cache_path, f'{worker_index}.h5')
118:        with h5py.File(hdf5_path, 'w') as f:
122:                scenario = read_scenario(data_path, mapping, file_name)
147:                    file_info['h5_path'] = hdf5_path
148:                    file_list[grp_name] = file_info
152:        return file_list
499:    def _get_file(self, file_path):
500:        return h5py.File(file_path, 'r')
505:        file_path = file_info['h5_path']
508:            self.file_cache[file_path] = self._get_file(file_path)
521:        file_list_path = os.path.join(self.cache_path, 'file_list.pkl')
522:        if os.path.exists(file_list_path):
523:            data_loaded = pickle.load(open(file_list_path, 'rb'))
525:            raise ValueError('Error: file_list.pkl not found')
```
（共 42 行，未达 60 行上限。）

## 6. CL107 部署目录（拷过去的）

文件列表原文：
```
configs
control
entry_budget.py
entry_checkpoint.py
entry_config.py
entry_determinism.py
entry_env.py
entry_launcher.py
entry_ledger.py
entry_lr_adapter.py
entry_samples.py
entry_stop.py
entry_verification.py
frozen
job
job_formal.py
job_payload.json
lineage_check.py
logs
train_entry.py
```
`job_payload.json` 中 `/mnt/disk1` 出现次数（`grep -c`，按行计数）原文：
```
158
```
含 `/mnt/disk1` 的 `.py` 文件名：输出为空（`158` 之后直接是下一节标题）。

## 7. 导入测试（原文）

```
=== import test 1: torch (no GPU memory allocated)
torch 2.11.0+cu128 cuda 12.8
cuda_available True
device_count 2

=== import test 2: metadrive / scenarionet with default site (editable finders)
metadrive FAIL ModuleNotFoundError("No module named 'metadrive'")
scenarionet FAIL ModuleNotFoundError("No module named 'scenarionet'")

=== import test 3: same with PYTHONPATH pointing at the copied repos and UniTraj source
metadrive OK /mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py
scenarionet OK /mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py
unitraj OK None
Cannot import knn_cuda for MTR. Please check the cuda compilation.
Cannot import attention_cuda for MTR. Please check the cuda compilation.
Cannot import attention_cuda for MTR. Please check the cuda compilation.
unitraj.datasets.base_dataset FAIL ModuleNotFoundError("No module named 'natten'")
unitraj.models FAIL ModuleNotFoundError("No module named 'natten'")
```

整理表：

| 测试 | 模块 | 结果 |
|---|---|---|
| 1 | torch | 2.11.0+cu128，CUDA 12.8，`cuda_available True`，`device_count 2` |
| 2（默认 site） | metadrive | FAIL `ModuleNotFoundError` |
| 2（默认 site） | scenarionet | FAIL `ModuleNotFoundError` |
| 3（PYTHONPATH） | metadrive | OK，`/mnt/evo/.../repos/MetaDrive/metadrive/__init__.py` |
| 3（PYTHONPATH） | scenarionet | OK，`/mnt/evo/.../repos/ScenarioNet/scenarionet/__init__.py` |
| 3（PYTHONPATH） | unitraj | OK，`__file__` 为 `None` |
| 3（PYTHONPATH） | unitraj.datasets.base_dataset | FAIL `No module named 'natten'` |
| 3（PYTHONPATH） | unitraj.models | FAIL `No module named 'natten'` |

注：测试 3 中 MTR 的三行 `Cannot import ...` 为导入过程中打印的原文。按脚本，测试 3 用 `-B -s` 并设置 `PYTHONPATH`，没有用 `-I`。

## 8. `/mnt/evo` df

```
Filesystem         1B-blocks          Used    Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1429803397120 518021918720  74% /mnt/evo
```

## 证据文件

`evidence\probe\stdout.txt`、`evidence\probe\stderr.txt`、`evidence\probe\run_record.json`；SHA256 见 `SHA256SUMS_CL120.txt`。
