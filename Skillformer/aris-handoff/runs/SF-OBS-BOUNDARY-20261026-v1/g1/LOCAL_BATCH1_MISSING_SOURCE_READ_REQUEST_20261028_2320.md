# 本地缺失源码的最小只读请求

状态：待批准。仅为第一批本地工程补齐模型/提取实现所需源代码；不授权任何真实数据读取或运行。

目录：/home/thsxw/real-Skillformer-master/real-Skillformer-master。
确切文件：
- Wayformer/wayformer_config.py
- Wayformer/fourier_embedding.py
- Wayformer/state_attention_encoder.py
- config/wayformer.1.json
- utils/common_utils.py

只按这五个确切路径读取UTF-8文本和SHA-256，单文件≤256 KiB、总量≤1 MiB；禁止遍历其他路径，禁止导入或执行源模块，缺失/超限即停止。只在 D:/Codex/Skillformer/aris-handoff/audit/source-text/batch1_approved_source/ 留存副本和哈希记录；不会写入WSL源树、打开数据集/cache/权重、访问服务器或安装依赖。

依据：本地已捕获的 current-wayformer-utils.py 明确导入前三个缺失模块；wf_dataset.py导入common_utils。完整模型JSON只存在skeleton，不能据此猜超参数。现有代码本身不自动授权外部路径读取。交接文件第2节规定“服务器动作和项目树以外的读取，都要逐项问用户”。

本请求不包含这些文件后来发现的其他依赖；若仍缺代码，只报告，不自动扩读。
