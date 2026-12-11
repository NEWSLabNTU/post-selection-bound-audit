# 固定预算 swap 收益兑现差距的事后分解（诊断性）

冻结日期：2026-10-12。依据本聊天逐项同意的定稿；已知上一轮学习曲线结果。

只使用 SF/WF、20/40/64、三个原 seed、80 开发 recordings 的已选 outer OOF checkpoint 和自己的完整 gain 缓存。旧 A 不进入分解；不重训、不选阈值、不选 step、不读取封存数据。第3步场景分组未注册，本轮不执行。

每窗口、每 seed：G1=max(0,max D)；原 argmax 并列时采用原 action index 最小者；e=1{max score>0}；U=e D1。p=1%,5%,10%，m=max(1,ceil(p n))，Bm=max(0,max_{top-m}D)。

L_narrow=G1-Bm；L_rank=Bm-max(D1,0)；L_miss=(1-e)max(D1,0)；L_harm=e max(-D1,0)。无动作窗口均为0。恒等式误差<=1e-9、每项>=-1e-9；超过容差中止，不裁剪。

运行前确认原 G1 定义、gain/feature/checkpoint 哈希；重放原动作与执行决策。若原 a1/e 缺失，只报告可核验的层面；不夸大完全一致。原运行未保存完整 score，因此允许用原 checkpoint 在 CPU 上只读重建 score，不训练。执行动作 index/e 必须与原记录完全一致；no-op 未记录的 a1 不能认证。缓存 U 按1e-9；独立 singleton forward U 按旧注册的 batch_singleton_tolerance_m 对照。

随机 m 集合的 E[Bm] 用无放回组合概率解析计算；top-m 内 mean(max(D,0)) 是带事后完美 veto 的榜首参照；mean D（top-m/all）、总是执行原 Top1 D1、总是no-op0 为执行参照。

各 seed 独立排序/分解后平均，再 recording 内平均窗口，再 recording 等权。全窗口主口径；有swap子集另报实际 recording 数。每个量为描述性95% recording t-CI，条件于已拟合CV模型，不含完整训练随机性。比例仅为汇总分子/汇总分母点估计，分母0则NA；分子和分母独立列CI。

m=1 占比以有swap窗口为分母、同时给分子/分母及recording等权比例。动作数分层采用各 outer fold 对应规模训练窗口 n 的25/50/75%分位数，重复边界合并。层内按存在窗口的 recordings 等权并报告计数。

Top1 score–utility 五箱：各fold/size/seed自己的训练窗口Top1 score分位数20/40/60/80%；重复边界合并。OOF只诊断，不挑阈值。逐箱 mean D、P(D>0)、mean max(-D,0)、recording/window数量。无swap不入箱。全action曲线本轮省略（可选补充）。

差距均为事后 oracle 差距，不能解释为可消除错误或不可约噪声。实际U与相对随机超额一起报告；不做显著性检验、不写显著。

补充描述：WF64-20/64-40 recording 配对增量集中度，按增量降序移除top5后的敏感性；同原fold/seed结果；selected step分布；新组灾难recording重合。既有结果本身不改变。
