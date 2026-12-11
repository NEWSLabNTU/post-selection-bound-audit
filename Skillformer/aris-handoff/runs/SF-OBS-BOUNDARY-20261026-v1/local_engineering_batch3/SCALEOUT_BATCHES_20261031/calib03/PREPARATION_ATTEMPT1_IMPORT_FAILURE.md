# calib03 本地准备第 1 次启动失败记录

- 时间：2026-11-01 10:49（北京时间）。
- 命令范围：仅本机运行 `prepare_scaleout_batch_v1.py`；没有服务器连接、真实数据读取、mini、GPU 或安装。
- 结果：exit 1，在模块导入阶段因 `python -I` 不把工具目录加入 `sys.path`，报 `ModuleNotFoundError: formal_extraction_ledger_v2`。
- 影响：失败发生在创建批次目录和修改 policy 之前；当时 `calib03` 不存在，policy SHA 仍为 `b3651a45be010b48ad6548f4eafd960a2af0e28b9193f963eddbb886e8d2a76c`。
- 后续：第 2 次使用相同 Python 3.9 `-I -B`，仅在 `-c` 封套内显式把已锁定的 `aris-handoff/tools` 目录加入 `sys.path`，再调用同一构建器的 `main()`；构建器源码和参数未改。第 2 次 exit 0。
