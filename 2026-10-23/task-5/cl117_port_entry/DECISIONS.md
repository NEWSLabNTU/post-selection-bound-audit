# CL117 DECISIONS（自动执行期间的选择记录）

格式：时间（本地 +08:00）｜问题｜可选做法｜选择｜理由｜证据

## D01 2026-11-10 01:13 ｜ 输入核对
- 问题：开始沙盒执行前核对绑定文件。
- 实测：`PROMPT_CL117_port_entry_local.md` 1c9f61f1…（一致）；`PROMPT_CL117_sandbox_addendum.md` 947f11e0…（一致）；`RULINGS_2026-11-10_0100_port_choices.md` 05e5df10…（一致）；`RULINGS_2026-11-10_0109_sandbox.md` 231f6f80d4a67d61d459450a1df79d6250bd58e7b8a4a8fb62476780cce58573（补充文件要求交付时实测，即此值）；`sandbox_tool\sandbox_ssh.py` f4b5c649…（一致）；权威 `PAYLOAD.json` e2220753…（一致）；CL120/CL121 报告 1cc430b6… / 6cd951c4…（一致）。
- 选择：继续。

## D02 2026-11-10 01:15 ｜ rev10 测试在哪里跑
- 问题：rev10 测试用相对路径引用 `../../tpack_t7r1`、`../../tpack_r3`、`../../../cl89_training_entrypoint`、`../../../task_D_v0_49_…`；原 PROMPT 禁止写已有目录。
- 可选：(a) 在 rev10 原目录就地跑；(b) 在 scratchpad 复制一份并按原相对布局建目录联接（junction）指向只读原件。
- 选择：(b)。理由：不在 rev10 原目录产生任何文件；联接只被读。rev11 的测试同样放进 scratchpad 镜像 `task-5\cl98_server_test_d0_tools\cl99_formal\rev11` 位置运行，交付件本身在 `cl117_port_entry\rev11\`。
- 结果：改动前 rev10 原套件在镜像中 643 项 OK、跳过 12（`test_results\baseline_rev10.txt`），停止条件"改动前就不能全部通过"未触发。

## D03 2026-11-10 01:50 ｜ 沙盒目录名含 `dev` 与入口的验证路径禁令冲突
- 问题：rev10 `entry_config._path_problem` 拒绝 `output_dir`、`write_domain`、`cache_path` 中出现 `dev`/`val`/`validation` 路径段（非 test 模式按整条路径切分）。补充文件指定的沙盒根 `/mnt/evo/thsxw/cl117_dev` 切分后含 `dev`，写成绝对路径必被拒（退出码 2）。
- 可选：(a) 改入口放宽该检查（超出约束 1–5，不允许）；(b) 在沙盒外建符号链接（违反"只在沙盒目录写入"）；(c) `output_dir`、`write_domain` 写成相对路径，启动时 cwd 设为 `/mnt/evo/thsxw/cl117_dev`；入口其余处都用 `abspath`，因此实际写入仍在沙盒内。
- 选择：(c)。理由：不改入口、不出沙盒、可逆；该检查的用意（拒绝验证集路径）不受影响，`cache_path` 与数据根仍是绝对路径并照常检查。登记为 241 分段运行配置的偏离（不进 formal 模板：formal 目标目录不在 cl117_dev 下）。

## D04 2026-11-10 01:30–01:40（服务器时钟）｜ 241 分段运行 a01 与比对结果
- 事实：a01 部署（sandbox_log #5）、冻结输入（#6，0001 根 manifest 与 CL107 冻结 manifest 的 0001 行逐字节相同）、环境检查（#7：5/5 例外条目匹配，0 未匹配，0 SHA 问题）、运行（#8，GPU1 `00000000:04:00.0`，PID 3095228）。入口退出码 0，`status: finished`，123 行步记录，本地预算结算 `LOCAL_SETTLED`。
- 比对（`COMPARE_SEG_a01.md`）：第 1 步起不一致，字段只有 `loss_hex`；123 步的 `loss_dtype`、`lr_hex`、样本下标、样本身份全部一致；曝光文件 123 行与 seed 1 逐字节相同（6e80e99d…）；manifest 前 15,744 行与 seed 1 相同（60a5a8a6…）。
- 选择：按补充文件第一节第 4 条不改任何数值设置，转只读诊断（D06 起）。

## D05 2026-11-10 01:45 ｜ rev10 原套件在 rev11 上的 4 项失败
- 事实：rev11 全套 666 项，4 项失败，全是"与旧版本代码/取值逐项相同"的钉子测试：`test_static_checks...cuda_outside_device_guard`（新函数 `check_gpu_bus` 不在白名单）、`test_gpu_allocator...differs_from_rev7_only_in_these_places`（新函数与 `build_data` 改动不在名单）、`test_formal_stop` 两项（values 多出 4 个新字段；rev9 形状的配置在 rev11 被拒）。
- 可选：(a) 不改，报告 4 项失败；(b) 只把 CL117 的改动加进这些测试的期望名单，并把"rev9 形状配置照样解析"改成"rev11 拒绝且只因 4 个新字段缺失"（这正是第 5 条"字段缺失→拒绝"），其余断言不动。
- 选择：(b)，逐处写进 `REV11_CHANGES_FROM_REV10.md` 的测试改动表。理由：这些测试的用意是"除登记的改动外不变"，登记新改动后仍然守住这一点；不放宽任何别的断言。另注：`binding_config_sha256` 覆盖全部 values，因此同一配置在 rev11 的绑定 SHA 与 rev10 不同（去掉 4 个新字段后相同，测试已断言）——跨入口恢复本来就需另批。

## D06 2026-11-10 01:32（服务器时钟）｜ 只读诊断：初始权重
- 问题：第 1 步 loss 已不同（第 1 步前没有任何参数更新），所以差别在前向之前或前向本身。
- 已排除（本地证据，零服务器操作）：三个 RNG 的 seeded 哈希、shuffle 前后 numpy 状态哈希与 seed 1 的 run_events 完全相同；样本下标与身份 123 步全同；cuDNN 91900、torch CUDA 12.8 相同；trainer/optimizer/sampler 记录相同。
- 发现：243 上此前所有 segment 运行（T7、T8、r5w、wk_r2，本地证据中的 budget_log）保存的 `initial_model_state.pt` 都是 `85e6b420…`；241 a01 为 `d19ee90c…`。
- 诊断运行（`sandbox\scripts_diag\diag_init.sh`，sandbox_log #21，只算初始权重、不训练、不改任何运行的设置）：241 CPU 为 Intel Core Ultra 7 270K Plus，torch CPU 分派 AVX2；按入口顺序重建模型：有 CUDA 初始化 / 无 CUDA / 强制 `ATEN_CPU_CAPABILITY=avx2` 三种都是 `d19ee90c…`（参数字节哈希 82d5f5db…）；强制 `default` 得 `8ee995c7…`（参数字节哈希 020ee22c…）。即初始权重随 CPU 指令集分派而变，与 CUDA 初始化（rev11 的 check_gpu_bus）无关。
- 未做：读取 243 的 CPU 型号（补充文件把 243 限定为读 seed 1 步记录与样本身份，不扩大）。CL114 记录 139 为 AMD Ryzen 9 9950X。
- 选择：不改任何数值设置；结论只写事实与诊断（REPORT 第 5 节）。

## D07 2026-11-10 01:35–01:37（服务器时钟）｜ 241 同机重复运行 a02
- 目的：区分"241 自身不确定"与"跨机器不同"。
- 做法：同一 rev11 代码、同一 payload 规则（只改 attempt 标签与目录），GPU1。
- 结果：a02 步记录整文件与 a01 相同（99554fc0…），初始权重同为 d19ee90c…；`COMPARE_SEG_a01_vs_a02`：前 123 步逐字节一致。

## D08 2026-11-10 01:37（服务器时钟）｜ 收尾：241 沙盒内容保留、139 只读一次
- 241：沙盒内 87,447,346 B（79 个文件），远低于 20 GB；补充文件允许删除自己创建的内容但不要求。选择保留全部（部署、冻结输入、两次运行、诊断），便于事后审计；没有删除任何东西。两个入口进程已自行结束（status 读到 `finished`），没有残留的本账号 GPU 进程（#32 时 GPU1 19 MiB）。
- 139：按补充文件第三节读一次 CL118 状态（#33），只用 date/cat/tail/df。
- 243 CPU 型号：不读（D06）。
