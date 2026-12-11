# 本地合成测试失败记录

合同：`SF-OBS-BOUNDARY-20261026-v1`。

最终 PASS 封套之前发生过两类未覆盖的启动/环境失败，均未连接服务器、未读真实或
mini 数据、未读既有数组/排除文件、未用 GPU：

1. 第一次直接启动 WSL 被宿主沙箱以 `Wsl/E_ACCESSDENIED` 拒绝，shell 正文未执行；
   获得宿主批准后相同正向和故障脚本均通过。
2. 在正向 shell 新增固定 K math/select 源码执行检查后，WSL 系统 `python3` 因没有
   NumPy，在导入现有 `formal_data_boundary_v5` 链时以
   `ModuleNotFoundError: No module named 'numpy'` 退出。没有降低依赖或跳过检查；该
   单步改用项目已登记的本地解释器
   `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python`，随后通过。

最终证据以 `LOCAL_SYNTHETIC_TEST_ATTEMPT3/summary.json` 为准；较早 ATTEMPT1/2 保留，
不冒充最终代码证据。
