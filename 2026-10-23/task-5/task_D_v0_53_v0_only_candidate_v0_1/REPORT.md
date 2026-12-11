# 本机 V0-only 候选交付

状态：LOCAL_PREPARATION_COMPLETE_SERVER_EXECUTION_NOT_AUTHORIZED。
目录新建于 D:\Codex\2026-10-23\task-5\task_D_v0_53_v0_only_candidate_v0_1，未覆盖原 CL50、CL52、D48 或 E 文件。

## 实际完成

1. 新修订草案包含四处既定修订，并把 V0、V1–V8、真实比较明确拆为分别待批。V1–V8 只写文档，没有实现。
2. v0_collect.py / prepare_stdin.py / V0_STDIN.py 是固定标准库 V0 候选：元数据、Landlock VERSION、一次有限scope和空namespace、精确scope后查；不包含SSH执行器、数据处理、tmpfs或压力实验。
3. 本机只执行 `python -B test_local.py` 与 `python -B v0_collect.py --request ...`，以及纯本机stdin序列化。没有执行V0_STDIN.py。最终10项语法/参数/解析夹具通过，退出0；最终四个Python文件测试前后hash相同。所有真实Linux属性、scope/namespace、计时和收尾仍未测。
4. STATIC_CONTRACT_EXCERPTS.md 和 SOURCE_EXCERPTS.json 保存精确源码行、路径及完整hash。来源仅D48、CL50及E v0.10已知目录，未取上游新版本。

## 原始测试记录

LOCAL_TEST_01_RAW.json：首轮10项通过。之后仅候选collector将预检耗时计量改为monotonic、测试增加保存payload的语法/字节一致检查，生成固定V0_STDIN.py；并未执行服务器试验。
LOCAL_TEST_FINAL_RAW.json：同一最终Python实现10项通过、exit0、code_before==code_after；不会把首轮结果替代最终结果。
LOCAL_REQUEST_RAW.json：纯参数输出exit0。V0_REQUEST.json明确server_execution_approved=false、next_phase=null。

| 用例 | 实际执行范围 |
|---|---|
| syntax / in_memory_payload_syntax_no_execution | AST/compile，不exec；包含固定stdin、scope body、namespace body |
| unit / exact_scope_parameters | 纯字符串参数验证，scope/lifetime/资源值固定 |
| properties / cgroup / exact_limits | 合成systemctl/cgroup文本解析；UNKNOWN/错误/超值拒绝 |
| output_frames | 合成JSON帧，缺失/重复/损坏拒绝 |
| read_status_distinguishes_unknown_absent | mock open的PermissionError/FileNotFoundError；不是权限探测 |
| no_next_phase_or_mount_command | 静态字符串限定，无科研导入/后续执行命令 |

无SDK、实际HDF5、数据比较、Linux命令、SSH、服务或namespace测试。Popen执行/信号/系统时限未实测。

## 静态发现及准确缺项

- 已核本机原生dataset/BaseModel/两模型源码SHA与CL50计划登记一致。
- BaseDataset.load_data:51取config['starting_frame'][cnt]；preprocess:163使用self.starting_frame。CL50原生内存适配器:59取config['starting_frame'][0]，但两冻结read_config均是整数0。原文完整保存，本轮不改该契约。
- BaseDataset.collate_fn:472–493执行np.stack→torch.from_numpy及center_objects_type转numpy；getitem:502–513按HDF5键读取并解码bytes。
- BaseModel.training_step:51–54、validation_step:56–60、predict:62–64将收到的batch直接交forward。本机这些类未定义test_step或batch-transfer hook；不能外推Lightning无设备/类型/精度处理。
- 缺：精确部署版本的Trainer/DataLoader顶层调用、pytorch_lightning batch-transfer/precision/strategy实现及实际test路径。本轮限定目录未找到，未全盘搜索或从网络取最新版替代。
- 缺：服务器当前Landlock ABI、LSM可读性、namespace政策、systemd属性支持、cgroup有效值、60秒内自身结束实际证据。候选仅提出检查，不假报这些已成立；未知或拒绝将停止，不请求改机器设置。
- V1–V8及真实比较均未实现/未批准/未执行；本交付不作执行或生产放行判断。

## V0 请求摘要

唯一scope：cl52-v0-56d29a04f7c54c9a88e7cf611e49b603.scope；已存在即停。
8 GiB / swap0 / Tasks64含线程 / CPU100%；scope运行30s+停止5s，内部15s/3s，最外55s闹钟，总预算60s。
仅本次Popen直接子句柄超时回收和该新scope的声明时限；不发历史/他人信号，不改变配置，不retry。
标准库输出仅stdout到本机，固定payload及SHA详FILES.json；确切待批动作/命令/停止项详REQUEST.md。

技术文档只用于本机核候选参数语义，不是服务器探测：systemd官方scope/run/kill文档及kernel Landlock文档链接已列入修订稿。没有依据文档声称现场支持。
