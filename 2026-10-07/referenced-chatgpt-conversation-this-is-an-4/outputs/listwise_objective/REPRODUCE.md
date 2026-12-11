# 本轮结果复核与复现

完整结果包包含360条inner训练的五个checkpoint、分数、loss/训练诊断、90次外层refit、1800条OOF决策、指标表、30个选步曲线、源代码与SHA256清单。冻结输入采用单独的compact_inputs.zip保存，约17.5MiB；无需原始nuPlan数据库或重新运行SF/WF checkpoint。

将完整结果包解压到一个专用目录，把compact_inputs.zip放在同一目录。使用Linux Python3.10、Torch2.7.1+cpu、NumPy2.0.2、SciPy1.15.3；依赖的准确版本和官方wheel SHA见download_plan.json。运行hydrate.py恢复inputs/；4200份X会逐字节校验，NPZ容器重新压缩可以改变文件SHA，但不改变数组数值、dtype、shape或ordering。

复核：preflight.py核验输入、原baseline loss/梯度一致性、deterministic重复、no-op与list排序；audit.py核验完成artifact hashes、scene partitions、选步依据、same-K和outer-test隔离。已经训练完成的结果可以直接读results/tables/summary.json、per_scene.csv及实验结果.md，不必重训。

重新训练应使用新的results目录。orchestrate.py执行三seeds并行：360条inner trajectories → choose.py锁定30步数 → 90个scratch refits → report/audit/write_report。CPU环境在所有组间保持一致；图模型、features、loss参数和decision rule由plan.json固定。若改变运行环境，不能把旧40/360个已完成模型与不同环境的新模型混为同一主结果。

本轮训练全部在新服务器48329的CPU完成。GPU仅用于实例资源配置，没有参与训练；旧服务器与本机没有进行本轮模型训练。暂停后复用的40条轨迹与续跑同一环境、同一代码合同，完整验证通过。

报告中的B/C结论仅针对固定T=0.05m、lambda=20/m、c=0.1m这一配置。所有100scenes保留；bootstrap先平均3seeds，CI条件于训练模型。SF非劣界限在执行前定为2mm；WF预定义极端scene敏感性不能作为删场景或调参依据。当前Val100已经反复用于开发，需要新数据确认才能形成更强的推广结论。
