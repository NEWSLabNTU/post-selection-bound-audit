# 终审记录 CL883：WOMD 读取器修订 02 r3（Claude 一侧）

VERDICT: SIGNABLE AFTER MUST-FIX

级别 1 - 读取前条文修订的文档终审；判断写错的代价是定稿多改一版，或在演练 A 里才暴露。本件不签署条文、不放行任何运行。
Action: none
写于 2026-12-04 16:43，统筹会话「科研（2）」。负责人 2026-12-04 16:40 指明本会话就是 Claude 一侧的审查会话；修订稿由 GPT 一侧起草 [C01]。收件：会话「AutoBot WOMD读真值审查」，由它转执行方出定稿。[N01]

发送条件：负责人把本件转给你，即表示他同意第 3 节的两处改动。[N01]

独立性说明：本会话写了这份修订所依据的三份裁定，也提出了第 3 节第 2 条的改法；对自己那条改法的核对不是独立审查。CL882 的送审件不再发出，问题清单照它的七条。[N01]

## 1 读了什么

全文读：修订稿 r3 相对 r2 的全部差异与 r2 正文五节 [C01]；dev34 里 arms.py 第 100 至 155 行 [C02]；cl298_core.py 第 1 至 30、100 至 140、160 至 176、286 至 302、345 至 376、434 至 443 行 [C03]；cl259_core.py 的 window_realized [C04]；cl244_core.py 的 corr_gain；cl245_core.py 的 total_with_action 与 model_key；规格 v0.3 的第 12、41、43、49、441、445、460、503 行 [C05]；environment.py 中与转储、交换有关的行。[N01]
没有读：seed_main.py、items18.py、writers.py、joint_main.py、readings.py 的其余部分；launch_history.py、provider.py、控制器；补充说明 04 全文。存在检查与 D 两节因此是对照规格八行核的，没有沿代码走。[N01]

## 2 七个问题的结论

1. 定义。W4 与 W2 的终点量与现有 ADE 臂用的是同一条轨迹：C-eval 的逐帧残差是外层折的 Rout [C06]；N6 的实现残差是 Rout 减去过闸的修正 [C07]；S(F0) 的实现残差是 Rout 加上所选替换的 Top-1 轨迹相对 S0 的位移，这与 window_realized 的算法一致 [C04]，未出手时回落到 C-eval [C08]。符号方向与现有 W4、W2 的序列相同 [C09]。成立。[N01]
2. 披露。落盘的是每个聚合的均值、标准误、场景数；小格抑制。统筹没有找到由它们还原标签坐标的路径。读取进程不可转储、拒绝活动的交换设备、单进程，内存中的终点量没有落盘通道。成立，限于读过的行。[N01]
3. 现有输出。见第 3 节第 1 条，这是必改项。[N01]
4. 存在检查与 D。两节与规格这八行没有矛盾 [C05]。访问登记之后的失败都按“即停、占用该次尝试”处理，没有留空。限于条文对照。[N01]
5. 验收行。每行的反例都只改一个字段，性质不成立时会失败。成立。[N01]
6. W 的标准误。见第 3 节第 2 条。[N01]
7. 缺的事实。观察点怎样拿到 Rout 与过闸修正，修订稿没有说，见第 3 节第 1 条。[N01]

## 3 定稿前要改的两处（负责人转发即同意）

1. 必改项：写明冻结核的字节不变，并写明观察点怎样取数。[N01]
   - 事实：arms.py 把 cl298_core 称为冻结核并写了它的摘要 [C10]；score_ext 的返回值里有 S 的所选动作，没有 Rout 与过闸修正 [C11]。这两个量现在只经由一个注明用于合成测试的调试参数带出 [C12]，而且带出时会跳过对一块缓存的释放，随后才做末尾的内存检查 [C13][C14]。[N01]
   - 修订稿第 2 节把 cl298_core.py 与 cl259_core.py 列为“绑定观察点”的位置，没有说改不改这两个文件 [C01]。改了，冻结核的摘要就变，现有登记输出由哪份代码算出也跟着变；不改而走调试参数，正式读取时的内存峰值与演练过的路径不同，末尾内存检查若越线，读取在访问登记之后停下。[N01]
   - 要求的性质：cl298_core.py 与 cl259_core.py 的摘要保持为 [C03][C04] 所记的值；观察点的取数方式在定稿里写明；演练 A 用正式读取将用的同一取数方式跑，并报告末尾内存检查的读数。实现方式由执行方定。做不到字节不变时停下来说明，不要自行改核。[N01]
   - 必须失败的情形：定稿候选里这两个文件任一个的摘要与 dev34 不同。[N01]
2. W4_FDE 与 W2_FDE 的标准误（取代 r3 里“整项省略”的处置）。[N01]
   - 每颗过闸种子的 W4_FDE、W2_FDE 对象各带本种子的场景间配对标准误，公式与 r3 给 E_FDE 的相同，在该种子的进程里由本种子的逐场景配对差算出。arms.py 在同一进程里已持有逐场景的序列 [C09]，不需要跨种子传递。[N01]
   - 合并行保持点值、单位、支持数。条文写明：在同一场景集上，合并标准误不大于各过闸种子标准误的平均；不报告合并标准误。[N01]
   - 这条上界是统筹自己推的（中心化向量的三角不等式），并用两万组随机数据核过没有反例；它没有经过另一方独立核对。[N01]
   - 必须失败的情形：种子的标准误用了未配对的两臂离散度；合并行出现标准误字段。[N01]

## 4 备注（不退回，一行一条）

- 现有的 W 序列在每颗种子里是带重抽样区间的 [C09]；终点量按裁定只作描述，不沿用。[N01]
- 内存检查在核内的位置使观察点的内存代价值得在演练 A 的报告里单列一行。[N01]

## 5 次序

执行方按第 3 节出定稿，过文档检查后交回；统筹核两处改动是否落实，不再开新的审查项。然后负责人签字，候选在 dev34 上重建一次，交 241 的演练 A 放行材料。翻模态分组的登记文本由会话「模态翻转做强」另写，不动读取器。[N01]

```access
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate
READ   | pc | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | 241 | *
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r3_CL881.md | 978d5537a5879755d5fd7547287a19a699224fd8b8fcedf8c87af474f5825008
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C03 | sha | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C04 | sha | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C05 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 172 | contains "Rout = np.stack([R_of[frozenset({int(fold[k])})][k] for k in range(n)])"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 374 | contains "c6_out[te] = np.where(ga[:, None, None], c, 0.0)"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 299 | contains "Z.total_with_action(Gc, actS, incS)"
C09 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\womdr\arms.py | 142 | contains "series['W2:S-N6'] = gains['S|F0'] - gains['N6|F0']"
C10 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\womdr\arms.py | 1 | contains "frozen CL298 v3 core"
C11 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 443 | contains "s_choice=jS"
C12 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 438 | contains "c6_out=c6_out, n6=n6, Rout=Rout"
C13 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 440 | contains "del fcache"
C14 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\cl298\cl298_core.py | 441 | contains "rss_check('end', chk)"
N01 | nocode | 统筹会话的终审结论、阅读范围与要保持的性质；对代码的断言都另有 C 类引用
```
