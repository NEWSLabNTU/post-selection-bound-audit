# 全量工具 rchar v4 本地测试报告 v1

状态：`LOCAL_TESTS_PASS / PENDING_CROSS_MODEL_REVIEW`。未连接服务器，未读 DB/地图内容/
数值数组，未用 GPU，未修改真实 policy。

## 环境

- Windows：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9.13；
- WSL：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，Python 3.9.25；
- 本包测试不导入 NumPy、PyTorch 或 nuplan-devkit；真实提取器未运行。

## 最终测试

命令：

```text
Windows Python -I -B aris-handoff/tools/test_scaleout_rchar_v4_package.py
WSL sf_server_cu128 Python -I -B /mnt/d/Codex/Skillformer/aris-handoff/tools/test_scaleout_rchar_v4_package.py
```

- Windows：退出码 0，9 项通过/2 项 Linux-only 跳过；
- WSL：退出码 0，9/9 通过；
- WSL 实际包装链：`supervisor v10 -> nice -> timeout -> env -i -> choom -> prlimit -> time -> spawn`；
- 正向 builder→worker 使用已存 stat/map JSON 元数据，不打开 DB、GPKG 或数组；
- worker→receipt 测试确认 v4 spec、max_records 和 v12 worker 身份；
- validator v3 接受新公式，旧公式负例返回拒绝；
- 所有新入口的 `python -I -B` startup 无 `ModuleNotFoundError/ImportError`。

最终 WSL 输出：

```text
Ran 9 tests in 4.935s
OK
```

另运行未修改的 `test_proc_io_supervisor_v9.py` 回归套件：WSL Python 3.9.25，退出码 0，
25/25 通过。它包含历史完整包装链、残留/清理和最终计量回归；v9 代码未改。

GPU 只读请求本地测试：Windows Python `-I -B`，退出码 0，3/3 通过；覆盖 policy 副本
init→open→runner 本地门禁→close-without-execution、目标外条目不变、无进程明细查询、
isolated startup。`gpu_status_readonly_v1.sh` 在本机 WSL `bash -n` 退出 0；脚本未执行。

首批 plan 生成器在 Windows Python `-I -B` 退出 0，plan v3 验证 PASS；只读冻结 CSV、
stat/map 报告、ledger 和已存工程估算元数据。

## 保留的测试夹具失败历史

1. WSL 初次包装链测试因嵌套 `-c` 字符串引号错误，在被测 supervisor 启动前触发
   `SyntaxError`；修正为独立 `spawn_code` 向量。
2. 扩展 builder 正向测试初次误把 `server_copy` 当作 `Bundle` 方法，触发
   `AttributeError`；改为调用既有 fixture helper。
3. GPU gate 初次 Windows 测试把临时目录放在沙箱系统 Temp，`os.replace` 被拒；改为
   workspace 内临时目录。实现文件和真实 policy 未因此改变。

以上失败均为本地测试夹具/沙箱路径问题，原始事实在 tracker 中披露；没有用失败后
放宽门槛、真实服务器试跑或改旧工具来获得 PASS。
