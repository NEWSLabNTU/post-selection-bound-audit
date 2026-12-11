# CL965 停止记录：241 现有部署未通过 v5 冻结清单核对

Tier 1 - 第一阶段脚本和替身演练待执行，明确部署绑定后可继续。
Action: none

## R3 状态

1. 未生成本轮替身交接物，未进行读回或形状验收，交接物是否满足套用入口尚未判定。静态生产者可确认第一轮参照按规格 §6.7 由套用入口另行绑定，不能从 CL449 数值交接物代取。[C01][C02][C03][N01]

## 第 0 步与第 1 步

2. 派发 SHA-256 与负责人提供值相同，旁置回执记录相同摘要、末行为 PASS。本机 C01–C27 的摘要及定位已核对，冻结 tar 与清单均符合派发。[C01][C04][C05][C06][C07][N01]
3. 241 的 `nvidia-smi`、`free -g`、`df -h /mnt/evo /home` 及 v5 全清单查询经 SSH #5819 返回。读数时刻为台北 2026-12-05 15:38:25。SSH 返回 0，两次 `sha256sum -c` 分别返回 1。预期为 48/48 匹配，观察见表。[C07][C08][C09][C10][N01]

| 241 现有目录 | 观察 / 期望匹配 | 未匹配路径 |
| --- | --- | --- |
| `/home/thsxw/cl131/cl449_blindfit/v5` | 43/48 与 48/48 | `cl449/seal.py`、`cl449/supervisor.py`、`cl449/worker.py`、`tests/obs_driver.py`、`tests/strace_classify.py` |
| `/home/thsxw/cl131/cl449_blindfit/v5r2` | 46/48 与 48/48 | `tests/obs_driver.py`、`tests/strace_classify.py` |

CL449 报告第 00 节已记载，取证 `v5r2` 与最终包之间的两个差异在测试工具。当前观测与该记载一致。冻结记录区分 48 文件全清单与 38 文件可执行子清单，派发 C16 字节绑定的是前者。现有部署的全清单核对在本轮留下失败回执。[C06][C07][C08][C11][N01]

| 资源 | SSH #5819 观察 |
| --- | --- |
| `/mnt/evo` | 51G 可用，98% 已用 |
| `/home` | 2.3T 可用，69% 已用 |
| 内存 | 125 GiB 总量，82 GiB 可用，无交换空间 |
| GPU 0 | 16,466 / 32,607 MiB，利用率 100% |
| GPU 1 | 20,936 / 32,607 MiB，利用率 33% |

4. 依核对纪律 v4 的清单校验失败条款停止。请明确是否以已核对的冻结 tar 在 CL965 专用新目录展开并对完整清单复核，再作为 R1 的部署绑定。A1–A3、R1–R3 和 P1–P8 均未执行；用时仅有前置查询记录。未运行任何拟合，也未访问真值或留出数据。[C01][C06][C08][C12][N01]

## 前提清单与命令范围

| 角色 | 文件或范围 | 支撑陈述 |
| --- | --- | --- |
| 前提 | CL965 派发、相邻 CLAIMS、v4 核对纪律、CL964 裁定与原话 | 2、4。范围、明确权限和停止条款 |
| 前提 | 盲终拟合 v0.2 第 3、6、7 节及待写清单、v1.0 所引条款、v1.1 所引条款 | 1、2。入口、演练边界、四项绑定、参照独立绑定 |
| 前提 | CL449 报告和冻结记录、`worker.py`、`seal.py`、`tests/make_binding.py` 的相关段，v5 tar 与 48 项清单 | 1–4。交接生产者、考据出处、已知部署及冻结身份 |
| 前提 | CL952 交付与 CL952/CL953 把关、位移接口的派发绑定行 | 2。派发绑定核对 |
| 前提 | SSH #5819 的 `request.txt`、`meta.json`、`stdout.txt`、`stderr.txt` | 3、4。实际唯读命令与原始读数 |
| 工具 | research-core、`exec/preflight.sh`、SSH 包装器、提交检查 v5 | 前置查询与停止留档 |
| 待取得 | 经裁定的 R1 部署、替身交接物字段与形状回执、入口及两路演练 | 前置停止 |

Codex 手工扫描本轮本机命令、补丁与 SSH #5819 完整请求。本机写入为任务 exec 与包装器日志。远端动作限于资源、目录存在与代码摘要的唯读核对。未用子代理。[C08][C13][N01]

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | aec31af47f2812f91c8d6f2cfe824dcc905ebbd056a5b7e0a84b81af24c93257
C02 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 328 | contains "bound separately by the label-free apply entry"
C03 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C04 | output | T5\cl965_heldout7b_apply_entry\CLAIMS_DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.txt | regex ^RESULT: PASS$ | exactly 1
C05 | output | T5\cl965_heldout7b_apply_entry\CLAIMS_DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.txt | regex ^draft sha256 after fill: aec31af47f2812f91c8d6f2cfe824dcc905ebbd056a5b7e0a84b81af24c93257$ | exactly 1
C06 | sha | T5\cl449_heldout_blind_fit_entry\deploy\deploy_cl449_v5.tar | 52553eaa91a64e4eb1689e73c222f79c93073ec626e86b4ae7c00e9927d1630b
C07 | sha | T5\cl449_heldout_blind_fit_entry\deploy\SHA256SUMS_deploy_v5.txt | 31888eb570594bf376841b730183bf4846e6bf98f2c1b1770fcd5a822e9e6565
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5819_10.4.42.241\stdout.txt | de4a296dedd732557fadbe6e472123c40fede68860eecc68bd096427903fc9de
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5819_10.4.42.241\stderr.txt | 9eea49cf3ef060de781999ba80eec62ce56441c6ae39af0d0440ccc980a03382
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5819_10.4.42.241\stdout.txt | regex ^manifest_rc=1 revision=v5(?:r2)?$ | exactly 2
C11 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 14 | contains "最终包与 `v5r2` 只差两个测试工具文件"
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | sha | T5\cl965_heldout7b_apply_entry\exec\preflight.sh | 1cc534782ae292162e3a72686eebafdd78eae814c3a0562b5df75d55abd8bf99
N01 | nocode | 开工核对、观察范围及未执行阶段
```
