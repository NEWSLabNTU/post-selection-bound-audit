上游来源追查：门槛仍关闭

本机优先复核补充：用户确认原始SF/WF均在同一台本机GPU/CPU训练，后来改名或迁移WSL。两组hostname不再解释为两台电脑。原始训练来源以本机为一手证据，服务器仅是后续副本；本实验当前使用的受控重训SF另有训练合同，不能混写原始模型与受控模型两条谱系。

已只读核验本机Windows/WSL的shell/Python/IPython历史、conda位置、编辑器历史/终端状态、研究备份和WSL注册/迁移元数据。当前注册Ubuntu-22.04位于D:/WSL/Ubuntu-22.04，原/home/test未在现用WSL中找到；只有现用ext4.vhdx，已查位置没有发现旧WSL完整备份，不挂载或恢复磁盘。找到了本机train_wf.py调用及后续模型使用记录；四份旧研究备份确认了WF/VAE/z指纹，但保存的是后续评估来源，而非最初训练输入记录。未恢复VAE训练调用及z生成过程；这不是“服务器找不到所以本机没有”，而是本机相关已查范围内也未恢复。

已查本机原项目、两台服务器相关历史资料、两个GitHub仓库的10次提交记录。SF全部6个版本树及WF当前源码/提交记录已核对；62个去重文本blob内容通过Git SHA校验。没有执行任何项目代码、forward或训练。20个sealed recording的原始文件没有打开、查询、重新hash或改权限；80/20名单保持不变。

|项目|本轮新增事实|尚缺什么|
|---|---|---|
|WF|原checkpoint SHA一致；5395条历史事件记录CRC32C验证通过，日志70 epochs、每epoch 74 updates，与1195训练样本及batch16一致；现存缓存时间早于训练|训练时实际cache版本/内容与checkpoint的绑定；文件时间与更新数不能证明期间未被替换|
|VAE|现存ego_trajs.npy全部1460条、包括重复次数，与原SF train+val缓存完全一致；映射43 recordings，与新100无交集；训练代码与公开GitHub版本一致|这份NPY是否就是生成当前best.pth时的输入，缺训练命令/运行日志中的输入SHA或来源清单；400行loss CSV不包含这些信息|
|z统计|各项目/服务器文件SHA一致；文件只存mean/std两个向量；公开仓库能找到加载代码|生成脚本、运行命令、输入数据和编码模型来源；已查范围内没有恢复|

VAE当前NPY并非与WF当前缓存一一等同：与SF缓存multiset完全相同，与WF缓存有742条对应差异。不能混写两套历史来源。匹配到了当前输入文件，不等于恢复了历史训练事实。

来源链接：[SF训练代码](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py)、[SF忽略清单](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/.gitignore)、[WF训练代码](https://github.com/YatmingLuk/Wayformer-NuPlan-Reproduction/blob/e23d8d9a2dfe99f73c923e250e34c6e903093f0c/train_wf.py)。公开源码支持训练流程复核；源码/README不是特定权重的历史输入证明。仓库未包含的旧缓存、权重、轨迹文件及训练输出不能靠GitHub恢复。

当前执行状态：三项均未达到完整认证；无gain、headroom、forward、selector/risk训练。最新PROVENANCE_GATE.json已取消以“接受不确定性、仅开发使用”绕过门槛的选项，按本轮用户要求，必须先查清三项。更新后的100行使用表每一行均保持未认证、禁止模型操作。

若原始记录已丢失，不能事后补写一份“历史manifest”当作证明。剩余路径只有继续找原训练机器/备份中的原始记录，或另行制定可审计的上游重建方案；本轮不启动重建、不重新计算z、不运行任何模型。也不能因此宣称已有权重必然见过新100，只能报告unknown。

本轮状态区分：资料搜索与现存输入溯源已完成；完整历史来源认证尚未完成。原数据准备ZIP保留为上一阶段快照；新门槛/使用表以本次补充包为准。搜查仅覆盖可访问项目与明确排除原始/封存数据的服务器目录，不宣称找遍所有原训练机器或备份。
