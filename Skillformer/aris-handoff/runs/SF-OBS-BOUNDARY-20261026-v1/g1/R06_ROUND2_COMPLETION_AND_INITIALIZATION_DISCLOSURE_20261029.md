# R06 第2轮修复及训练继承范围说明

复审050第1轮BLOCK，唯一P1为完成凭证链。全部九个v1保留，不改R03已审v3。本稿与v2只处理该阻断及所需测试，不改训练算法。

v2中子进程只能写 `PENDING_PARENT_ACCEPTANCE` provenance，并返回候选产物摘要。父监督的 `bounded_call` 已实际确认成功响应与子exit0之后，才调用 `accept_candidate`：检查余下时限/授权与包含凭证的存储预算，写待提交凭证，再检查截止，最后将其改名为 `completion.json`。改名是最终提交动作，其后不再安排可使候选任务转为失败的训练/预算检查。

完成凭证绑定生产attempt、生产请求SHA、checkpoint SHA、provenance SHA、合同和角色冻结SHA；后续获批资产条目必须给出同一attempt/request及凭证路径和SHA。加载器先验证这些关系，再反序列化。待提交文件名不能作为完成凭证。凭证表示父监督已观察到子进程成功，不声称它是某个尚未结束的外层shell退出状态；外层命令日志及非零退出仍须保留，生产队列仍关闭。

新增合成回归覆盖：正常监督后加载；候选写完后的子检查失败；父监督失败；凭证缺失、失败、attempt/request/两种产物SHA或凭证SHA错误；未提交凭证、完成凭证超时/超存储预算，均在torch.load前拒绝。迟到失败测试是显式注入，真实子进程提前超时终止由原入口测试保留覆盖。

Windows默认隔离临时目录的改名操作被WinError5拒绝，两项正向完成测试因此失败；独立最小合成改名检查复现。项目目录内同样检查通过，因此只将这次测试进程的TEMP/TMP改到已授权项目输出父目录，仍用tempfile创建/销毁合成数据。没有改代码绕过提交检查、没有安装依赖、没有提高执行权限；原失败日志/记录保留。后续真实Windows执行前应使用允许同目录改名的获批输出位置。

## 复审050的非阻断披露（不改算法，不据此扩大训练授权）

- 继承的是模型层结构、注册损失及指定参数，并非完全复现旧训练行为。已存 `current-wayformer-wayformer.py:101–123` 的WayformerPL会额外应用Xavier-normal（gain=sqrt(2)）等初始化，并恢复旧VAE；新SceneModel没有调用该初始化，使用构造函数原有初始化及明确的query normal(std=.01)。codec本身仍按其原训练类初始化。
- 旧OneCycleLR显式pct_start=.1、div_factor=25、final_div_factor=100，且max_lr=learning_rate×2；登记已要求max_lr=所选learning_rate。新实现传max_lr/total_steps，其他项采用当前PyTorch默认：pct_start=.3、anneal_strategy=cos、cycle_momentum=True、base_momentum=.85、max_momentum=.95、div_factor=25、final_div_factor=10000、three_phase=False。Windows当前运行库签名已核实，WSL签名随最终证据记录。
- 这些剩余项未在现有预注册明确冻结；复审未将其判为第二阻断。现在只记录，不擅自切换算法。后续具体训练审批须展示并冻结有效配置，不能用“原生模型”措辞掩盖差异。

原R06说明中的数据、环境、覆盖和未测限制继续有效；R05和K仍待R06通过后推进，没有真实数据/mini/GPU/服务器/B或队列操作。
