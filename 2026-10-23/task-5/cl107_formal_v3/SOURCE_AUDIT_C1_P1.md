# SOURCE_AUDIT_C1_P1（CL107 r5，2026-11-08，只做静态审计，未改代码）

本文件回应跨家族复审 v6（`cl108_cross_review/cross_review_06/response.md`，`1360a2c7…`）的 C1 和 P1(1)。依据是 `PROMPT_CL107r5_review_fixes_local.md`（`5e0de902…`）第 3 条。

**结论先行：第 (i) 项触发了 PROMPT 的停止条件——模型构建早于数据集打乱。** 第一次交回时在这里停下。用户已于 2026-11-08 放行，放行推理写在 (i) 的末尾；随后第 4–6 条已完成。第 (ii)、(iii) 项照常完成。

## 核对的文件

本地副本的 SHA 都与 application v2 的 `bound_source_sha256` / `entry_code_sha256` 逐一相同。

| 文件 | 本地副本 | SHA-256 |
|---|---|---|
| `train_entry.py`（rev10） | `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py` | `4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329` |
| `entry_samples.py`（rev10） | 同目录 | `24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452` |
| `entry_determinism.py`（rev10） | 同目录 | `62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e` |
| `unitraj/datasets/base_dataset.py` | `readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` |
| `unitraj/datasets/autobot_dataset.py` | 同上目录 | `620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41` |
| `unitraj/datasets/common_utils.py` | 同上目录 | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a` |
| `unitraj/models/autobot/autobot.py` | `…/unitraj/models/autobot/autobot.py` | `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431` |
| `unitraj/models/base_model/base_model.py` | `…/unitraj/models/base_model/base_model.py` | `86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65` |

## (i) `seed_all`、`build_dataset`（含 base_dataset 第 528 行打乱）与模型构建的先后顺序 —— **停止条件**

`train_entry.py`（`4cb72ba6…`）的训练流程按下面的顺序执行：

| 顺序 | 行号 | 代码 |
|---|---|---|
| 1 | 663 | `entry_determinism.enable_strict_determinism(rt.torch)` |
| 2 | 665 | `seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)` |
| 3 | 669 | `cfg = resolve_model_config(rt, values)` |
| 4 | **673** | **`model = rt.build_model(cfg)`**：模型构建 |
| 5 | 674 | `dataset, rows = build_data(rt, values, cfg, events)` |
| 5a | 532–534 | `build_data` 内部：先记 `numpy_state_sha`（532），再在 `ShuffleTrace` 中调用 `rt.build_dataset(cfg, val=False)`（533–534） |
| 5b | base_dataset 39–53、528 | `build_dataset` → `AutoBotDataset.__init__` → `BaseDataset.load_data`；`use_cache` 为真时走第 53 行的 `get_data_list`，在第 **528** 行执行 `np.random.shuffle(data_list)` |

`rt.build_model` 就是 `train_entry.py:186–188` 的 `model_class(config=config)`，即 `AutoBotEgo(config=config)`。

**模型构建（第 673 行）早于数据集打乱（第 528 行，在第 674 行的调用之内）。** 所以不能写「模型构建不可能影响数据顺序」。按 PROMPT 第 3 条 (i) 和文末的规定，在此停下报告。

供裁定参考的静态事实如下。它们只是对源码的阅读，不改变上面的结论。

1. **`AutoBotEgo.__init__` 和 `BaseModel.__init__` 里没有找到调用 NumPy 随机数的地方。**
   - `autobot.py` 中 NumPy 只出现在 `np.sqrt(2)`（第 24、62、142、174 行），用作初始化增益，不是随机调用。
   - 参数初始化用的是 `nn.init.xavier_normal_` / `xavier_uniform_`（第 24、62、142、174、213、230 行），它们消耗 torch 的随机数。
   - `base_model.py` 的 `__init__`（第 14–21 行）只在 `config['eval_nuscenes']` 为真时加载 NuScenes。`configs/config.yaml:29` 中它是 `False`。
   - `base_model.py:341–363` 的 `torch.rand` 在 `convert_to_fmae_format` 里，不在构造路径上，而且是 torch 随机数。
2. **无法判断：** `pytorch_lightning.LightningModule` 和 `torch.nn.Module` 构造器内部是否会触碰 NumPy 的全局随机数状态。这两部分本地没有绑定 SHA 的副本，没有审计。
3. **方向：** 预跑不构建模型。如果模型构建实际上消耗了 NumPy 随机数，预跑在第 528 行的打乱结果可能和旧运行（构建了模型）不同，身份比较就会得到 `identity_mismatch`，不会出现误判通过。消耗了随机数并不在逻辑上保证排列一定不同；排列相同也不证明随机数状态没被触碰（复审 v7 R3）。反过来，正式 v3 运行和旧运行一样会构建模型，所以不受预跑这一省略的影响。
4. **可用的旁证：**
   - 入口在打乱之前记录 `numpy_state_before_build`（`train_entry.py:532`、`537`），写进旧运行的 `run_events.jsonl`；
   - 预跑的 `identity.json` 也会记录同一个值（`job_prerun.py` 的 `build_manifest`）；
   - 两者的比较结果只说明打乱前那一刻的状态是否相同，需要进一步诊断，不能单独据此认定由哪一步造成。前序路径上除模型构建（第 673 行）外，还有 `apply_gpu_allocator_limit`（`train_entry.py:667`，预跑没有调用；按第 370–372 行，`gpu_allocator_limit_mib` 为 `null` 时直接返回，v2 和 v3 都是 `null`）。
   - 旧运行的事件文件在服务器上，本地没有，本轮没有读取。

可能的处理方向（由用户裁定，本轮未做）：
- 接受上面的静态阅读和预跑结果（不一致时会失败）；
- 或者让预跑比对 `numpy_state_before_build` 与旧运行事件；
- 或者让预跑在打乱之前构建模型、但不使用它。

后两种都要改 `job_prerun.py`，不涉及 rev10。

**用户裁定（2026-11-08，放行停止条件 3(i)）及推理：**

1. **对预跑：** 模型构建早于打乱，最多只会让预跑出现 `identity_mismatch`，也就是误判失败，不会误判通过。原因是预跑不构建模型，它比较的是自己实际构建出的序列。如果模型构建影响了 NumPy 状态，预跑在 `base_dataset.py:528` 的打乱可能与旧运行不同，身份比较因此失败。不存在模型构建让一个错误序列看起来正确的路径。限定（复审 v7 R3）：预跑通过只说明它实际构建的序列与已绑定的旧 manifest 相同，并不独立证明「加上模型构建之后」的序列。
2. **对正式 v3：** 正式 v3 与旧运行（`formal-s20261006-main`）走的是同一条 rev10 路径：同一个 `train_entry.py`（`4cb72ba6…`）、同一个 `autobot.py`（`ab3e1f1e…`），并且都按第 673 → 674 行的顺序先构建模型、再装配数据。所以模型构建对 NumPy 状态的影响在两边完全相同，不会造成正式 v3 与旧运行之间的序列差异。
3. **出现 mismatch 时的对照：** 预跑在打乱之前已记录 `numpy_state_before_build`，见 `job_prerun.py` 的 `build_manifest`，写在 `identity.json` 的 `build.numpy_state_before_build` 中，与 `train_entry.py:532、537` 是同一个函数。若预跑出现 `identity_mismatch`，就先把这个值与旧运行 `run_events.jsonl` 中 `shuffle_trace` 事件的同名值 `numpy_state_before_build` 对比：
   - 两者不同，只说明打乱前的状态不同，需要进一步诊断，不能断定唯一原因。前序路径上除模型构建（第 673 行）外，还有 `apply_gpu_allocator_limit`（`train_entry.py:667`，预跑没有调用；按第 370–372 行，`gpu_allocator_limit_mib` 为 `null` 时直接返回，v2 和 v3 都是 `null`）；
   - 两者相同，差异另有来源，须另查。

   旧运行事件文件在服务器上（`…/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/`），读取它需要另批一次状态读取。

## (ii) 实际 dataset 类与 collate 路径中的随机调用

实际路径：
- dataset 是 `AutoBotDataset`（`autobot_dataset.py:4–7`，只调用 `super().__init__`），父类是 `BaseDataset`（`base_dataset.py:26`）；
- 外层包装是 `IdentityTrackingDataset`（`entry_samples.py:137–152`）；
- 读取走 `BaseDataset.__getitem__`（`base_dataset.py:502–513`）；
- collate 走 `IdentityTrackingDataset.collate`（`entry_samples.py:149–152`），它再调用 `BaseDataset.collate_fn`（`base_dataset.py:472–493`）；
- DataLoader 由 `train_entry.py:332–337` 的 `build_loader` 构建，没有传 `worker_init_fn`。

在上述文件中搜索 `random`、`np.random`、`torch.rand*`、`torch.randperm`、`shuffle`、`seed`、`worker_init`，命中如下：

| 位置 | 调用 | 是否在训练读取路径上 |
|---|---|---|
| `base_dataset.py:528` | `np.random.shuffle(data_list)`（`get_data_list`） | **在**。属于数据集装配阶段（`__init__` → `load_data`，第 53 行），不在 `__getitem__` 或 collate 中，就是第 (i) 项里的那次打乱 |
| `base_dataset.py:92` | `np.random.shuffle(data_list)`（`load_data` 的建缓存分支） | 不在。只有 `use_cache` 为假且没有缓存时才走这一分支；v3 的 `use_cache` 为 `true`，走第 53 行 |
| `base_dataset.py:979` | `np.random.choice`（`sample_from_distribution`，第 951 行） | 不在。`datasets/` 下找不到调用方 |
| `base_dataset.py:1043、1048、1090、1102` | `set_seed`、`DataLoader(shuffle=True)`（模块级函数 `draw_figures`、`split_data`） | 不在。这是调试或拆分用的独立函数，训练路径不调用 |
| `common_utils.py:250–253` | `set_random_seed`（`random.seed`、`np.random.seed`、`torch.manual_seed`） | 不在。`datasets/` 下找不到调用方 |
| `common_utils.py:528` | `np.random.choice`（`DynamicSampler`，第 494 行起） | 不在。`build_loader` 没有传 sampler，`DynamicSampler` 没有被使用 |
| `entry_samples.py:211–217` | `torch.randperm`（`distributed_order`） | 不在。这是曝光记录核对用的重放函数，不在 dataset 或 collate 中 |
| `BaseDataset.__getitem__`（502–513） | 无 | 只按键读取 H5 记录 |
| `BaseDataset.collate_fn`（472–493） | 无 | 只做 `np.stack` / `torch.from_numpy` |
| `IdentityTrackingDataset`（137–152） | 无 | 只附带索引 |
| worker_init | 无 | `build_loader` 不传 `worker_init_fn` |

结论：在 dataset 的 `__getitem__` 和 collate 路径上，没有找到任何随机调用。唯一处于训练读取流程中的随机调用是装配阶段第 528 行的打乱，即第 (i) 项。

还有两项无法静态判断，它们会由预跑新增的记录（`loader_record`）实际记下：
- torch DataLoader 的 worker 会用 generator 生成的 base seed 给每个 worker 设置 torch 和 Python 的 `random` 种子（torch 的内部行为）。上面的数据路径不调用这些随机数，所以按源码不影响读出的值；但服务器上 torch 2.11 的内部实现没有绑定副本，无法静态确认。
- 实际 dataset 的类继承链以及 collate 的限定名。

## (iii) 申请 v3 中 `train_shuffle` 的值及其对 sampler 类型的决定

- **取值：** application v2 a2 表（`FORMAL_RUN_APPLICATION_v2.md:132`）中 `train_shuffle` 为 `false`；v3 没有改这个字段（`CONFIG_DIFF_v2_TO_v3.json` 中它属于相同字段）。`FORMAL_CONFIG_v3_DRAFT.json` 中的值也是 `false`。
- **传递：** `train_entry.py:335–336` 的 `build_loader` 把它作为 `shuffle=values['train_shuffle']` 传给 `rt.DataLoader`，训练流程中 `sample_indices` 为 `None`（`train_entry.py:684`，传入的是完整数据集），同时传 `generator` 和 `persistent_workers=False`，不传 `sampler`、`batch_sampler`、`worker_init_fn` 和 `in_order`。
- **对 sampler 的决定：** torch DataLoader 的规则是 `shuffle` 为假时用 `SequentialSampler(dataset)`，再包一层 `BatchSampler(sampler, batch_size, drop_last)`。在本地 torch 2.8.0（`dataloader.py`，`6161c128…`）中是第 388、390、394 行；`in_order` 默认是 `True`（第 261 行）。
- **局限：** 服务器上的 torch 是 2.11.0，它的 `dataloader.py` 没有绑定副本，`bound_import_sha256` 只绑定了 `torch/utils/data/sampler.py`（`817f818a…`）。所以服务器上的实际类名和 `in_order` 的值，由预跑的 `loader_record` 记录，不在这里推定。
