# `exp_name` 的全部读取位置和路径重合检查

依据：用户原文第 1 点（`RULINGS_2026-11-01_r5w_fix_request.md`）。**结论：固定 `exp_name` 不会让输出路径、checkpoint 路径或任何文件位置在运行之间重合。没有发现重合，所以继续做了修订。**

## 1. 查的范围和方法

文本搜索 `exp_name` 和 `\bexp\b`，并查动态取键：`config[变量]`、`getattr(config…)`、`**config`、遍历 `config`、`.items()`、`.keys()`。

**入口：** `rev8/src` 全部 17 个文件，字节与第一次启动相同。

**unitraj：** `bound_source_sha256` 绑定的 16 个文件，优先查服务器取回的字节（`route_a\evidence\t0t1_r2\offline_judge_01\files\`，按 SHA 匹配）。

| 文件 | SHA 前缀 | 查的字节 | 结果 |
|---|---|---|---|
| `unitraj/configs/config.yaml` | d26a1f3f | 服务器 | 第 2 行定义 `exp_name: 'test'`（注释：“name that will be used in wandb”）；入口覆盖它 |
| `unitraj/configs/method/autobot.yaml` | df0d98e9 | 服务器 | 无 |
| `unitraj/datasets/__init__.py` | 0e80f321 | 服务器 | 无（路由也绕过它） |
| `unitraj/datasets/autobot_dataset.py` | 620f04d3 | 服务器 | 无 |
| `unitraj/datasets/base_dataset.py` | c190bd89 | 服务器 | 无，也没有动态取键 |
| `unitraj/datasets/common_utils.py` | f26f3866 | 服务器 | 无 |
| `unitraj/datasets/types.py` | ba698386 | 服务器 | 无 |
| `unitraj/models/__init__.py` | b9f44e55 | 服务器 | 无（路由也绕过它） |
| `unitraj/models/autobot/autobot.py` | ab3e1f1e | 服务器 | 无（`torch.exp` 不是这个名字） |
| `unitraj/models/base_model/base_model.py` | 86ff41e6 | 本机同 SHA 副本 | 无 |
| `unitraj/utils/utils.py` | a1e36373 | 服务器 | 无 |
| `unitraj/utils/visualization.py` | 55b79348 | 服务器 | 无 |
| `unitraj/models/autobot/__init__.py`、`unitraj/models/base_model/__init__.py`、`unitraj/utils/__init__.py` | e3b0c442 | 空文件 | 无 |
| `unitraj/train.py` | 0deb418f | 服务器 | **有 3 处，见第 3 节，入口不运行它** |

## 2. 入口里的全部位置

| 位置 | 内容 | 产生路径吗 |
|---|---|---|
| `entry_config.py:228` | 字段定义，只校验是字符串 | 否 |
| `entry_config.py:293` | `STAGE_S` 列表 | 否 |
| `train_entry.py:304` | `resolve_model_config` 把值写进 `cfg['exp_name']` | 否。之后全部入口代码没有读 `cfg.exp_name` 或 `cfg['exp_name']` |
| `entry_checkpoint.binding_config_sha256` | 不是按名读取：`exp_name` 不在 `BINDING_OUT` 里，所以进哈希 | 否。这正是第一次比对不一致的原因 |
| `run_record.json` 的 `values` | 记录 | 否 |

`cfg` 传给模型和数据集后，那些代码按第 1 节都不读这个键。

## 3. `unitraj/train.py` 的三处，为什么不算

| 行 | 内容 |
|---|---|
| 37 | `dirpath=f'./unitraj_ckpt/{cfg.exp_name}'` |
| 52 | `WandbLogger(project="unitraj", name=cfg.exp_name, id=cfg.exp_name)` |
| 65 | `os.path.join('./unitraj', cfg.exp_name, '**', '*.ckpt')` |

如果这段代码在运行，固定 `exp_name` 确实会让 checkpoint 路径重合。**它不运行：**

- **入口不导入 `train.py`。** `rev8/src` 里搜不到 `unitraj.train` 或 `import train`。入口只核它的 SHA。
- **路由有守卫。** 入口走固定路由，导入后查已加载模块；链外的 unitraj 模块会让运行停止。
- **入口自己建 Trainer：** `logger=False`，`default_root_dir` 是本次运行目录，checkpoint 由入口自己的发布回调写。
- **实际证据：** 两次真实运行的 `run_events` 显示 `logger: False`、`checkpoint_callbacks: ["EpochPublishCheckpoint"]`，文件树也没有 `unitraj_ckpt`（但只列了运行根内的文件）。

## 4. 文件实际写在哪

入口的路径全部从 `output_dir` 和本次的 `run_id`（`uuid4`）得出：

| 文件 | 路径 |
|---|---|
| 运行目录 | `<output_dir>/runs/<run_id>/` |
| checkpoint | `<output_dir>/checkpoints/epoch=NNN-<branch_id>.ckpt`，`branch_id` 取自 `run_id` |
| 谱系 | `<output_dir>/RUN_LINEAGE.jsonl` |
| 预占记录 | `<output_dir>/reservation.json` |
| Trainer 根目录 | `<output_dir>/runs/<run_id>/` |

`check_fresh_root` 要求 `output_dir` 事先不存在；新工具每个运行的 `output_dir` 都不同。配置和日志由作业写在 `D/configs/<运行>.json`、`D/logs/<步骤>.*`，文件名来自运行身份，都是排他新建，重合时会报错。

**真实运行的文件树（`w-t4-a`、`w-t4-b`，第 1 次状态读取取回）：** 各 14 个文件，全部在各自根下；相对路径里不含运行身份；两边没有相同的绝对路径。那两次的 `exp_name` 虽然不同，但文件名里也没有它，所以文件位置与 `exp_name` 无关。

**`base_dataset.py` 里相对路径 `tmp/`（第 74、76、112 行）和 `cache_path`（第 48 行）：** 这两处也不依赖 `exp_name`。`tmp/` 只在写缓存时走到，本流程 `use_cache=true`、`overwrite_cache=false` 只读。

## 5. 还不能断言的

- **第三方包。** 我只查了入口和绑定的 unitraj 文件。Lightning、OmegaConf 等不知道 `exp_name` 这个键的含义，第 1 次状态读取也没有看到相关文件，但没有逐行核过。
- **运行根以外。** 取回的文件树只列运行根内。写到别处的文件这里看不到。不过 `exp_name` 不进入这些路径的代码来源这一点，第 1–4 节已经覆盖。
- **`base_model.py` 只查了本机同 SHA 副本，** 服务器取回的目录里没有这个 SHA 的文件；SHA 相同，所以内容相同。
