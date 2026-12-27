# Wayformer nuPlan 上游校准交接专项先定计划

管辖文本为 WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2 两项，以下沿用该文的引证号。只在本机 pc_join_fault_1226 运行一次 fault_case.py。预先核过来源和清单，见 records/sources.txt。旧版计算及核收保留。C92 仅提取已钉手例构造和模块装载等函数定义，旧 load、exercise 与命令入口均不进入。本轮同一程序内独立生成正常与故障两份同规格玩具批，分别进各自的一次性入口。每批三颗、每颗 62 窗。除指定错位反例外，正常输入和故障输入只差 06 首次校准是否注入 SyntheticCalibrationError。提交核实、权限、预测检查和保管仅作内存替身。

|性质|本目录脚本与 SHA-256|必须通过的例与预期依据|仅改一个字段的反例与预期|
|---|---|---|---|
|1 旧错当窗释放、依赖隔离|fault_case.py d07331fbf5edfd9ec11cc32f09e4910e3c1892efefc76861f0ac42a3fcca3698|据 C16 末段、C17 第五节、C35 make_sources、C36 与 C86、C84 的 daily3、C89、C90。C92 手例首窗强制值 −125 毫米，含不动为 0。正常 3 颗及共同强制均值取 C93 第 64、67、70、73 行原手例须恢复的金额，原绝对限差 1e-9 毫米。两批原抽号均须保持 C93 第 40 行字节和每颗 60 次、每次 20 抽。首个有池窗登记后盒空时注入，立即释放，06 后续 59 个有池窗仍供原生两菜单，不再登记失效校准。06 原错保留类名与位置，校准值缺、原因 6，保管口 failure，06 及合并依赖记缺。主件、两原生菜单、另两颗校准及强制量、原照搬、双向拆分两批逐项比同，原输出在本批增补前后相同。|仅把释放后应空的引用换成在挂引用，检测器报 retained draw。仅抹去独立双向结果，检测器报 independent branch changed。|
|2 故障仍守身份和权限|fault_case.py d07331fbf5edfd9ec11cc32f09e4910e3c1892efefc76861f0ac42a3fcca3698|据 C16、C17、C35、C86、C90 及 C84 的原确认与身份接口。两批均先主件、私存、认证、预判，再走供体、旧收尾、补充。交接有效时数组身份、序和摘要相符。出错当窗核号，后续健康颗的交接及故障颗独立赢家行仍受控，结束只留 spent。|当窗或后继应交窗各仅改一个供体序号拒 donor order。独立赢家下一窗只改行键拒 selected order。局部观察器仅换故障类型，PermissionError 和 IdentityError 各自上抛并锁错。授权只改为假拒 primary or scope。失败批二进拒 already consumed。|

两项的输入均即造即用。正常与故障的原生菜单及健康输出比较以同一玩具定义为准，不对比实读结果或重新执行原验收。输出独占保存 records/fault_first.txt。意外停报，不对真实件或运行环境作推断。

新候选均在本目录。three_join.py 089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea，join_pc.py 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38，final_join.py f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e。repair.diff bac221e0fa5611b7fc3d5ab756ad73a6a062c0c10f5e8f32fddd1556f4f5df2d 对照 C86、C89、C90。
