# 证据清单 CL1165：243 子集前向之后还要用到的东西

Tier 2 - 判错的代价：跑完才发现缺一样说明差异大小或来源的记录，要再占一次卡；恢复途径：只用开发集输入，可重做 [N01]。
Action: none

写于 2026-12-14 01:54，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

每一行的“谁写”都是我从这次要跑的脚本里读到的行 [C01][C02][C03]。

| 谁要用 | 证据 | 谁写、在什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 分担之前的无标签数值比对，见 CL1160 第 15 行所记 [C04] | 每颗、每遍对生产参照的四项统计与按窗分位数 | compare60.py 254 与 257，A、B 两遍都写；258 同时打印 [C05][C06][C07] | 运行时；文件留在 243，打印留在 PC 的连接记录 | 我，对着原文 | 由运行保留 |
| 243 自己两次是否相同 | 第二遍对第一遍的同样统计 | compare60.py 255，只在 B 遍 [C08] | 同上 | 我 | 由运行保留 |
| 差异多大，供负责人看 | 最大坐标差、最大概率差、首选改变的个数 | compare60.py 123 [C09] | 同上 | 我 | 由运行保留 |
| 差异出在哪些窗 | 第一遍 31 窗的数组文件 | compare60.py 243，只在 A 遍 [C10] | 运行时；留在 243 工作根 | 以后要定位时 | 由运行保留 |
| 跑的是哪份代码 | 远端起跑前对两个脚本求摘要的命令及其结果 | wait60.py 137 拼进远端命令 [C11] | 起跑时；留在 PC 的连接记录 | 我 | 由运行保留 |
| 配置、源码、权重是不是登记的那份 | 三颗各一行配置摘要、账本代码摘要、源码合成摘要 | compare60.py 65，在不见卡的预检子进程里打印 [C12] | 起跑前；留在连接记录 | 我 | 由运行保留 |
| 起跑时卡上有谁 | 每次读数一行：空闲显存、盘余量、卡上的计算进程 | start60.py 36 [C13] | 读数时 | 我 | 由运行保留 |
| 跨机记录要写两边是什么卡、什么驱动 | 243 与生产机的卡型号、驱动版本 | 这次运行不写 [N01] | 不会消失，随时可以只读取 | 我 | 运行不保留；批准件里要求交回时一并报 |

没有“拿不到”的行 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 0282b22ba2c60c184f46d3e81ff506406ca1a6c94b709faf68c44dad796b5997
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d
C04 | line | T5\cl1160_ruling_wf_nuplan_w2_production_file_digests_142\RULING_CL1160_WF_NUPLAN_W2_PRODUCTION_FILE_DIGESTS_142.md | 15 | contains "无标签逐位数值比对通过才分担"
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 254 | contains "out={'reference':summary(delta,ix)}"
C06 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 257 | contains "save(d/(phase+'_'+seed+'.json'),canon(out))"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 258 | contains "print(seed,phase,json.dumps(out),flush=True)"
C08 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 255 | contains "out['same_host']=summary(same,ix)"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 123 | contains "metrics=dict(zip(METRICS,agg))"
C10 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 243 | contains "np.savez(f,**dict(zip(NAMES,arr)))"
C11 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 137 | contains "test $(sha256sum"
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | 65 | contains "print('DIGESTS',conf,code,src"
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 36 | contains "print(json.dumps(s),flush=True)"
N01 | nocode | 统筹的判断、范围与未核事项
```
