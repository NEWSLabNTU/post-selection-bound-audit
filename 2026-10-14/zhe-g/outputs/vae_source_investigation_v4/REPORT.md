# PyCharm已关闭的WSL终端：历史与持久化记录核查

日期：2026-10-15（Asia/Shanghai）。用户确认：原SF训练通过PyCharm内置终端启动，项目为`\\wsl.localhost\Ubuntu-22.04\home\thsxw\real-Skillformer-master`；原终端很早已关闭，重新打开后看不到旧记录。本轮据此定点检查，不重做已完成的模型实验。

## 1. 结果

**找到了命令历史与该项目真实的终端状态，但没有恢复原训练输出或补齐VAE/z_stats来源链。**

- WSL保存的Bash历史有`python train_wf.py`，没有恢复VAE训练命令或z_stats生成命令；单独这一行既不证明训练成功，也不能唯一绑定某次SF或VAE训练。
- PyCharm的项目专属终端状态保存Ubuntu标签页、项目工作目录和WSL启动命令；在这些组件中未找到训练输出、滚屏或命令历史正文。
- 检索范围内没有找到`nohup.out`、`typescript`或相关VAE录制日志副本。
- 现存PyCharm日志能确认它为该项目启动过`wsl.exe -d Ubuntu-22.04`，但不是原训练的完整终端输出。

权重文件本身已经在前轮找到，SHA256与登记一致。当前缺的不是权重文件的位置，而是将该权重与实际训练输入、选模过程绑定的历史证据，以及z_stats的实际生成输入与encoder版本。

## 2. WSL命令历史

仅读取shell配置与保存的历史文件，没有执行其中命令、没有启动交互shell来重写历史。

`/home/thsxw/.bashrc`中可见：

```text
HISTCONTROL=ignoreboth
shopt -s histappend
HISTSIZE=1000
HISTFILESIZE=2000
```

实际`/home/thsxw/.bash_history`恰好2000行，没有Bash时间戳条目。本轮快照第657行有`python train_wf.py`；其余VAE相关命中主要是后续使用、配置检查、打包及诊断命令。`/home/thsxw/.python_history`143行，没有恢复所需生成记录。

这说明现存磁盘历史有容量限制，较老命令可能已被淘汰或原本没有落盘；不能据未找到就断言从未运行。也不能把2000行的事实当作某条具体命令确实被删除的证明。保存的命令历史不等于标准输出日志。

检查了当前用户及已知旧用户位置、常见历史文件变体、配置中可静态解析的HISTFILE设置，以及已知项目/用户顶层和logs/log目录中的录制文件候选。原训练命令若保存在未提供的其他备份，仍不在本次结论范围内。

原始结果：[SHELL_PROBE.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v4/SHELL_PROBE.json)。已执行的只读检查脚本（不执行所发现的历史命令）：[probe_shell_records.py](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v4/probe_shell_records.py)。

## 3. PyCharm日志与项目映射

检查的本机IDE根为当前已存在的PyCharm2025.1 Local/Roaming目录，避开索引、插件、LocalHistory二进制库、凭据文件和无关聊天。读取的三个普通候选是：

- `C:/Users/12254/AppData/Local/JetBrains/PyCharm2025.1/log/idea.log`
- `C:/Users/12254/AppData/Roaming/JetBrains/PyCharm2025.1/options/terminal.xml`
- 同options目录的`terminal-font.xml`

快照中的idea.log原文日期范围为2026-10-06至2026-10-15，找到该SF项目和WSL终端启动记录，但没有恢复VAE训练或z_stats生成命令/输出。不能将这份较晚IDE日志称为最初训练阶段的完整记录。环境变量尾部不纳入交付的匹配文本，敏感字段按规则省略。

日志明确指出该项目的专属workspace文件：

`C:/Users/12254/AppData/Roaming/JetBrains/PyCharm2025.1/workspace/3Gz9GsLIacj4rRXCBvdNEWipAV6.xml`

因此本轮不只检查项目目录内的`.idea`，也定位并检查了这个外部项目状态文件及相应project cache。原始匹配见[PYCHARM_TERMINAL_PROBE.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v4/PYCHARM_TERMINAL_PROBE.json)。

## 4. 项目专属终端状态

在上面的workspace文件中，实际有：

- `TerminalArrangementManager`：Ubuntu-22.04标签与原项目目录。
- `TerminalTabsStorage`：持久化标签、工作目录及shellCommand配置。

两个终端组件各只有数百字节的XML元数据。逐节点检查的是实际内容与结构，并非只看组件名；未发现训练输出文本、滚屏缓冲、历史正文或指向旧输出文件的字段。相应项目cache只列出cache-state、indexingStamp与project-model-cache等文件，没有恢复终端录制文件。

这证明**所检查的状态保存了如何重建该终端标签，并未提供所需旧训练输出**；不将其扩大成所有版本的PyCharm都不保存输出，也不声称未提供的系统备份中绝无副本。重新打开同一目录不等于恢复了已关闭终端的完整内容。

见[PYCHARM_PROJECT_STATE.json](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v4/PYCHARM_PROJECT_STATE.json)、`TERMINAL_STATE_SCHEMA.json`及`TERMINAL_STATE_FINAL_CHECK.json`。当前IDE可能继续更新日志与workspace，本轮保留了两次读取的SHA256差异；这不是执行方修改这些源文件的证据，也不能声称活跃IDE元数据全程不变。

## 5. 与前轮VAE线索的关系

前轮已在内层`.idea/workspace.xml`找到`train_VAE`的Run配置及覆盖率文件引用，仍未恢复对应覆盖率文件。**IDE Run配置与内置Terminal是不同的启动入口**；不能用“SF从Terminal启动”推断VAE或z_stats也一定通过同一入口生成。

SF启动命令、VAE训练命令、z_stats生成步骤应分别追溯。即使找到SF完整训练日志，其中只记VAE路径，也不能自动证明该VAE如何训练或z_stats如何生成。

恢复源码没有独立VAE验证集、best按训练重建loss选取的事实保持不变；现存mini输入、作者mini-only声明和名单隔离仍为条件性证据。本轮没有补出当前best权重—具体历史输入运行绑定，也没有找到统计生成链，因此不关闭Q2原锁定文件的来源事项。

## 6. 操作问题、验证和边界

- 初次枚举IDE根目录遇到特殊`.port`文件的WinError1920，未继续读取该特殊文件或修改权限；后续改为只检查相关普通日志/配置，完成核查。
- 两份活跃IDE源文件在核查快照与后续读取间发生哈希变化，分别记录在`LIVE_IDE_SOURCE_RECHECK.json`；本次比对不确定变化原因，不能仅据变化认定执行方修改。报告使用各次实际快照，不把它们冒充冻结原件。
- 没有执行历史命令、改写历史、终止或重启已有终端进程；WSL直接运行stdlib只读脚本，不导入研究工程。
- 没有重连服务器、安装软件、训练、目标或辅助模型前向，没有修改Q1/Q2结果或锁定文件。未读取封存/质量数据；不扫描任意私人终端/聊天内容。
- 本轮不做删除文件或内存取证。已关闭进程的未保存内容不能从新开的终端进程中直接读回；磁盘副本是否在未提供备份中存在，仍保留可能性。

另见[Windows终端文件检查脚本](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v4/probe_pycharm_terminal.py)和[项目专属状态检查脚本](C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/vae_source_investigation_v4/probe_pycharm_project_state.py)。本目录校验清单只用于交付，不是Q2协议冻结。

## 7. 下一步建议

本轮终端线索已完成可用材料的定点核查，暂时不需要连接或操作PyCharm界面。没有具体新日志/备份入口时，不建议继续重复搜索同一批文件或为补历史自动重训。

后续仍应先完成Q2来源限制的版本化处置，再决定正式训练。保留旧资产时，明确是条件于固定旧前端的开发比较，不声称来源已完整认证；不把缺记录等同于发现泄漏或现有数值错误。未来训练应保存命令、输入/权重哈希、选模规则和完整stdout/stderr，形成新的可审计记录，而不是倒填旧历史。
