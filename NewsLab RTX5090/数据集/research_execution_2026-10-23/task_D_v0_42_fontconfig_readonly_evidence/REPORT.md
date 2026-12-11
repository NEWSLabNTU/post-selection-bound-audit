# C 所需字体发现调用证据（只读）

本轮只读实际安装源码与可执行文件元数据，没有运行 fc-list、导入 Matplotlib、
启动测试、写服务器文件或调用账本。旧隔离失败现场原样保留。

## 实际失败链

原始完整 traceback 另存 `ORIGINAL_WORKER_TRACEBACK.txt`，来源文件哈希见 FINDINGS.json。

`recording_worker.run:62 load_sdk` → `load_sdk:24` 导入 NuPlanScenario →
`nuplan_scenario.py:33 AbstractScenario` → `abstract_scenario.py:11 observation_type` →
`observation_type.py:8 LidarPointCloud` → `lidar.py:8 matplotlib axes,cm` →
`axes/_base.py:14 offsetbox` → `offsetbox.py:33 text` → `text.py:16 font_manager` →
`font_manager.py:1588 _load_fontmanager` → `1582 FontManager` →
`1046 findSystemFonts` → `293 _get_fontconfig_fonts` → `256 check_output` →
`subprocess.py:1709 audit('subprocess.Popen', ...)` →
`runtime_contract.py:204 RuntimeError`。

NuPlanScenario、scenario_utils 和 ScenarioNet 的完整源码哈希仍引用 v0.41，
本轮补取了上述缺失的 NuPlan 导入桥接文件、font_manager.py、subprocess.py、os.py。
这些是实际部署环境文件，未使用新版或本机替代品。

## 命令与等待语义

`font_manager.py:253–261 _get_fontconfig_fonts` 的静态 argv 已由 AST 提取到 FINDINGS.json：

1. `['fc-list', '--help']`（256 行）：验证帮助文本包含 `--format`。
2. `['fc-list', '--format=%{file}\\n']`（260 行）：第二个参数实际含反斜线 n，
   由 fontconfig 解释输出格式；JSON 中保存精确字符串，不依赖这里的显示转义。

旧运行只尝试第一条，在 Popen 的 audit 事件中被拒；该事件位于创建子进程和
PATH 搜索候选构造之前。没有 fc-list 子进程已启动的证据，第二条未到达。

正常实现为 check_output → run(stdout=PIPE, check=True) → Popen 上下文 →
communicate → 返回码检查。Matplotlib 没传 timeout，默认 None；没有 shell=True，
也没有指定 env/cwd/executable。正常同步等待可由源码证明，但本次并未成功执行该等待。
Matplotlib 只捕获 OSError/CalledProcessError，C 抛出的 RuntimeError 会继续传播。
Python run 自身在超时/异常分支包含 kill/wait；本次不触发，不能未经评审把这种
行为当作新兼容方案已获准。

## 可执行文件绑定边界

POSIX Popen 默认 executable=args[0]；裸 `fc-list` 在 audit 之后，经
`os.get_exec_path(env)` 构造 PATH 候选，再交 `_fork_exec`。因此旧失败尚未
产生最终执行路径证据。D/C 的环境传递没有主动改 PATH，但未保存旧 worker
的完整 PATH；不把当前值倒填为历史事实。

本次只读会话 `shutil.which('fc-list')` 解析到 `/usr/bin/fc-list`，realpath 相同，
root:root、0755、14,568 B，SHA256：
`30ced2d92eb30d217b509070e5b38c5d061294f0e7da93cc2f2a8f4583799422`。
仅读取并哈希，没有执行。当前解析可供 C 后续明确部署绑定，不能充当旧运行证明。

核心源码完整 SHA256：

- font_manager.py：`e630f2e5a443227d06af60d9c3f3869cd815ab0c4958742f711e95095f31a868`
- subprocess.py：`1d966866e1a2ea259d152b501be8ea69149eb00aca0ad32750488434c62018ef`
- os.py：`308a2b8820449cfdbaa625b7269e2631054bcc1d0bd8fef134e0d45acce67fe7`

## 保留与待办

失败隔离 publish ACTIVE/actual 0，runtime HELD/actual 20,480 B 均未处理；
未新增例外或关闭调用。下一修正版只可在根明确发令后使用全新命名空间/账本，
旧测试占用继续保留，不能删除或在旧 controller 上恢复。
v1.10.1 的两个 Linux PASS 不自动适用于新版本；实际 151＋1、旧 SHA、完整生命周期、
历史绑定与 index-only 验收仍未完成。这里只提供 C 最小兼容实现所需证据，不指定或执行修复。
