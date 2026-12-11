# 批准附言 CL v0.92 P1 fix4（用户 2026-10-31 11:53 原文，逐字）

被修版本绑定：`cl92_server_env_read\tool_fix3\run_env_read.py` 51cc2f84dc129804a2f918d4a33cb8294327331574c99e8d3c7a0c91f5c0ebea；A stdin `tool_fix3\stdin_metadata_only.py` b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b；fix3 交付清单 `DELIVERY_MANIFEST_fix3.sha256` c76f7c079cf15d222a581c7af236c58e5d4902dadf5217e90ca7a341740a27bc。本附言优先；未修改部分继续遵守已绑定附言（`APPROVAL_NOTE_CL_v0_92_P1_fix3.md` 28263fe740d865be81a2111215eff205325c457a6234c79a3f76866e41081a9f 及更早附言）与提示。

---

批准 CL v0.92 P1：runner 启动行为收窄的本地修正（fix4）。
fix3 的 83 项清单、代码和现有启动观测已核，脚本阶段的统一拒绝链接可以收下。启动观测保存的是筛选后的证据，不是完整原始 trace；因此不宣称已完整审过所有启动调用。
另外更正一个定性：旧读取清单确实披露过 site／.pth 启动副作用，不能把所有初始化追认成“原来从未允许”。本次明确采用 -S 收窄变体 A 的行为。
被修版本绑定：

* tool_fix3\run_env_read.py：51cc2f84dc129804a2f918d4a33cb8294327331574c99e8d3c7a0c91f5c0ebea
* A stdin：b3c2912b4b62863201d8bb75b9794f2f883c7d174f50f7faead9301f4764a30b
* fix3 清单：c76f7c079cf15d222a581c7af236c58e5d4902dadf5217e90ca7a341740a27bc

1. 代码范围。
新版本另存 tool_fix4，只把 runner 的远端启动参数从 -B -I - 改为 -B -I -S -。解释器路径不变，remote body、READ_PLAN 和两个 stdin 字节不变。更新必要的夹具、读取说明、diff、清单和 runner SHA；旧版全部保留。
这取代提示中“不用 -S”的要求。stdin 中旧的启动行为注释由 fix4 说明明确更正，不据此声称 site 仍开启。
2. 测试分阶段，不禁止已授权的文本读取。

* 启动阶段：不自动处理 .pth、不执行其 import 行，不自动导入 sitecustomize／usercustomize。
* 脚本阶段：普通非链接启动文件仍可按已批准上限读取文本和 SHA，但不执行内容。
* 链接形式：只允许检查链接自身及 readlink 文本，不得打开链接或其目标。

保存整进程原始 trace，并明确启动／脚本阶段的分界；结合无害执行哨兵核查代码没有执行。不能只按外部路径字符串过滤。删除 -S 的变异必须被抓到。
3. 环境含义与失败处理。
本地夹具核 no_site=1，比较并记录加 -S 前后的 sys.path、purelib。sys.path 标为“本次 -S 解释器路径”，不是训练运行时路径；本地结果不替代真实 conda 环境的观测。
服务器 purelib 若与计划不符，现有代码是把相关读取记 unchecked，其他独立章节可能继续，并非整个脚本必然退出。因此 P3 必须逐项汇总，不能凭 rc 0 或 done:ok 宣称环境读取齐全；不得现场放宽或补查。
4. B 不处理。
A、B 共用 REMOTE，改参数也会影响 B。B stdin 字节虽不变，在新 runner 下是否可用仍未验证，本轮不修它、不测试 torch 导入，也不授权它。
仅本地修改和测试，交新 runner 完整 SHA、说明及证据后停。不连接服务器、不登记 SSH 尝试，P2 仍另批。
