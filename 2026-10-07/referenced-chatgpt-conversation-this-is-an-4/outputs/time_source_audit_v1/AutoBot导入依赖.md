# AutoBot导入依赖：源码审计

UniTraj unitraj/models/__init__.py 无条件导入AutoBot、MTR、Wayformer、FMAE、EMP、SMART。因此即使只请求AutoBot，标准package导入也会触达MTR依赖。

MTR.py顶层导入ops.knn.knn_utils及transformer模块；后者触达ops.attention。knn_utils、attention_utils及attention_utils_v2会尝试导入CUDA扩展，但均有嵌套ImportError捕获，失败后print并pass。故“会尝试导入MTR扩展”成立，“不编译就一定无法导入AutoBot”不成立。真正调用MTR CUDA函数仍需要扩展，不能据pass认为MTR可运行。

标准包还会加载其他模型第三方依赖，因此缺少其他包仍可能使导入失败。本轮未安装环境、未执行AutoBot/MTR package导入、未编译扩展；结论是源码调用链，实际环境导入是否成功留到新独立环境认证。不修改现有仓库的注册表或两个旧环境。

源码完整哈希与import节点见SOURCE_SNAPSHOT.csv和IMPORT_GRAPH.json。MTR CUDA fallback及transformer进口链在对应源码快照；不把AST分析包装成实际运行认证。
