# NDPNet P12 单格运行申请草案　未签未发
行政核对已完成，原号 12825 不得复用。REQUEST_ADMIN.md 的 1500 秒旧稿作废。唯一实际请求采用 90 秒。以下仅为新的单格演练请求。

## 向原保管与监督岗申请的一次执行
保留 T5 相对源码布局。独立且只装本岗 R9 的原域环境，锁当前 single_r3.py、29n2/load_n2.py 源表、link_n.py 及 r3/fit_n_r3.py 源表和实际入口字节。父、子各自新解释器，从核准绝对目录导入 single_r3，禁止复用旧入口、同名异版或绕开监督。父进程调用 single_r3.supervise(entry, entry_digest)，entry 是同树内已审定的绝对 .py 路径，entry_digest 来自独立部署凭据。子进程唯一参数为 -IB -X utf8 加该脚本、--p12-meter-worker、NDPNet，无标准输入。受保护脚本在核准环境中调用 raise SystemExit(single_r3.worker(acquire, budget))。不把任何身份、材料或摘要拼入命令行。无授权时不运行。

## 必须由原岗提供
1. 首读保管人从实际 T1 运行的独立引用或同等已核出具记录确认 first，锁 model、scope、view、refs_sha 及 roster、cache_sha、features_sha、order_sha、folds。无需另补全套历史部署。原 CL1268 引用与 CL1169 落地字节在域内按独立锁再核，含每颗清单、载荷与检查点。PC 行政对照及本次站内相互比对无法独立证明当年采用。
2. 同版三表、三清单和三流的保管岗逐件证实原来源、当前版本与独立无标签隔离。proof.members 每项绑定许可摘要与 isolated_no_label，未知项不试开。独立给终窗轴及锚对应的 support_sha、F0-29 的 expected_view、与拟合批次相符的 train_sha。不得由读取结果回填。
3. 原域入口岗以独立凭证核审 acquire(budget) 上下文。提供 enforced_budget、reference_bytes、landing_bytes、first、proof、expected_view、train_sha、open_member(role,pin)、counts() 和 retain_in_domain(result)。接口只核相等，不核签发权。要求开件前就在原域强制限制，只按角色交只读流。九件各一次、全部关闭。另计 unlisted、label_calls、reservations、usage_delta 全为零。结果留域。

## 请求预算及收口
仅一格一次，单 CPU 工作进程加监督父进程，数学库一线程，无 GPU。外部调度将经批准的正整数时限秒和进程树 RSS 字节上限绑定为 single_r3.Budget('NDPNet', deadline_seconds, tree_rss_bytes)。由原域作业控制器在父进程启动之前施加整树硬限并保留命中与真实退出记录。子进程检查同一预算。supervise 自身没有强制时限。实际可用秒数、内存和强制执行回执尚无依据，不用行政超时或手例峰值替代。需核定原域拟合权限、运行时及预算并单独发令。
一次 read 返回投影和外给视图。四世界依次 AB、none、A、B，各三颗五折共六十个包，各用同一两千位抽取安排。W3、fine_W 双键。十九段为总段、读取、投影与抽取及每世界生成、拟合合并、固定、剖面。仅回 terminal、worker_exit、stages、sample_misses、failed_stages、unmeasured。缺测或出错保留首证，无自动补发。无在途依赖，无真实计量或用量申请已生效。
