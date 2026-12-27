# CL1151 诊断验收计划

目录 T5\wayformer_posttraining_ports\policy31\cl1134_xhost，以下路径均相对于此。判据来自 CL1151 §1、§2。先替身，后仅 243 一次禁卡 CPU 前向。PC 生产参照为 CL788 生产绑定和能与之绑定的原记录，无参照记 unknown，停报。整表同摘要时可校验该表的非空行摘要。没有生产原表时仅列 243 侧待核行。

采集 probe51.sh f204186227379b57acd3bc4f44a03c89cf26125663a5d6f3b8e5e16afe8da5aa
核验 check51.py 801f37d0e18683d9a8c56daa6500d3b13cbc7ae1aa1e6e409b3bcd4f8371b386

|性质|脚本|预期及正例|单字段反例|
|---|---|---|---|
|W-1|probe51.sh + check51.py|按路径全外连接，六类。相同共享库记录差异为空|改一位共享库摘要出现 changed|
|W-2|probe51.sh + check51.py|装一颗模型，取首窗一个动作，1 次 CPU 前向后取模块及进程文件映射并集，15 包内逐文件 SHA 全同方可交新门。相同散列 same|改生产一位得 different。缺项 unknown，禁止放行|
|W-3|probe51.sh + check51.py|报告 CUDA 相关包版本和 RECORD，生产未录明示。相同摘要 same|派发未要求，自测改单个字符 different|

只用进程自己的映射信息，不打开授权外映射对象。PC 审计补查可用生产存档。显存总量与 28,668 MiB 对照，仅做可达性判断。
