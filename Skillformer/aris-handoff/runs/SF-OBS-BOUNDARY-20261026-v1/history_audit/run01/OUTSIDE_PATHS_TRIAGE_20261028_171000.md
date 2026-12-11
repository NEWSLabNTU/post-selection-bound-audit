# H1 发现的项目树以外路径：分类与建议（方案第 9 节第 6 条）

来源：`run01/scan/uncovered_paths.json`，共 51 条。这些路径都只是代码或配置里写到的字面路径，H1 没有读取其中任何一条。按方案要求，这里只列出并提出建议，由你决定。

## A. 第三方库的默认路径和测试路径（约 40 条）：不处理
- 内容：`nuplan-devkit/` 里的 `/data/sets/nuplan…`、`/data/exp/…`、`/data/root/nuplan`、`/mnt/data…`、`/tmp/abcdef`、`/tmp/cache`、`/tmp/mock_dir`、`/tmp/test…`、`/tmp/submission…`、`/tmp/scenario_visualization/`、`~/nuplan/…`、`~/.aws/config`。
- 还有一条：本线自身测试 `s1_interface_protocol/test_interface_protocol.py` 中的 `/data/2021.05.13.17.53.42_veh-35_00005_00645.db`，是合成测试路径，归“自身”一类。
- 这些不是本项目使用数据的证据，报告中归为“第三方默认路径”。

## B. 其他机器上的路径（7 条）：本机无法读取，作为旧资产来源的证据
- `/home/test/real-Skillformer-master`（`/config`、`/config/wayformer.1.json`、`/processed_data`），出现在 `train_VAE.py`、`Wayformer/wayformer_config.py` 和 `output/*/hparams.yaml` 中。
- `/home/test/pluto_epi/nuPlan_mini/nuplan-v1.1/splits`，出现在 `Wayformer/wayformer_config.py` 中。
- `/home/ethanyu/VectorNet_NuPlan/trained_params`，出现在 `utils/config.py` 中。
- 旁证：未能检查的 TensorBoard 事件文件，文件名中的主机名是 `test-B760M-DS3H` 和 `LAPTOP-70AEVA30`。
- H3 会把这些写成旧资产训练数据来源的“推断”证据（E2-推断的依据之一），不读取，也无法读取。

## C. 本机的数据根目录（2 条）
- `/home/thsxw/Wayformer-Nuplan-dataset/nuplan-v1.1/mini`：正是 H2 的读取对象，由 H2 覆盖。
- `/home/thsxw/Wayformer-Nuplan-dataset/maps`：地图数据，不含场景结果，不处理。

## D. 本机可能存放结果的同级目录（2 条）：建议先做只看元数据的存在性检查
- `/home/thsxw/Wayformer-NuPlan-master`，出现在 `mini_training_assets_v1/audit.py` 中。
- `/home/thsxw/real-Skillformer`，出现在 `mini_training_assets_v1/audit.py` 中。
- 这两个目录如果存在，可能有早期训练或评测的产出，属于“项目树以外的历史接触”，正是审计要回答的问题。

## E. 本线自身运行留下的临时目录（3 条）：一并检查
- `/tmp/skillformer_s2_native` 和其中的 `/cache`，来自 `s2_observations/native_wayformer_smoke.py`，属于本线工程 smoke，涉及的场景应已在 pilot 账本中。
- `/tmp/skillformer-matplotlib`：matplotlib 配置缓存。

## 建议（第 D、E 类）
先运行下面这条只看元数据的命令（O-0）：
- 只对这 4 个已知路径判断是否存在；
- 存在时统计总字节数和文件数；
- 不输出文件名，也不读文件内容。

```text
MSYS_NO_PATHCONV=1 wsl.exe -e bash -c 'O=/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/history_audit/run01; cd "$O" || exit 9; [ -e outside_census.txt ] && exit 9; for d in /home/thsxw/Wayformer-NuPlan-master /home/thsxw/real-Skillformer /tmp/skillformer_s2_native /tmp/skillformer-matplotlib; do if [ -e "$d" ]; then printf "%s exists bytes %s files %s\n" "$d" "$(timeout 120s nice -n 19 ionice -c3 du -sbx "$d" | cut -f1)" "$(timeout 120s nice -n 19 ionice -c3 find "$d" -xdev -type f | wc -l)"; else printf "%s absent\n" "$d"; fi; done > outside_census.txt 2> outside_census.stderr.txt'
```

- **全部不存在：** 在报告中写明，第 D、E 类就此了结。
- **有目录存在：** 不会自动读取其内容。我会起草方案修订，提出用同一工具、同样的限界去扫描这些目录，再交你审批。
