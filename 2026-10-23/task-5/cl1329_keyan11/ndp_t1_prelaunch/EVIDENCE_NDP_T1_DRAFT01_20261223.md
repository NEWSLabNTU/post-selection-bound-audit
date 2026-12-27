# NDPNet T1 首读证据清单（草稿 01）

Tier 3 - 若有错，T1 读完才发现登记或论文要的某一项没有留下，而真值读取不能再来；首读批准之前都能改正 [N01]。
Action: none

科研（11），Claude Code。2026-12-23 02:32，台北时间。照负责人 12 月 23 日第三条转话第 2 项写 [C01]。**这是草稿，不是放行。** 与同目录的走查表（WALK_NDP_T1_DRAFT01_20261223.md）配套。行号取本机的 p01 包 nl04 和入口第 3 版 [C02][C03]。

**范围和没做的。** 本清单按以下几份要求逐项列：首读字段补充件的甲、丙两节 [C04]；主线总表关于出手标志的答复 [C05]；S5 放行件第五节 [C06]；读本自己写出的主表和补充表。登记文件（dev35 下 governing 目录的冻结记录、实现说明、读取修订）**我还没有逐词过一遍** “核”“确认”“相同”“记录” 这类词；放行前要补这一遍。

**状态三种：** 本次运行会留下；须在启动时由原端记下；拿不到。“只在何时存在”一栏写过了那一刻就拿不到。

| 号 | 谁要 | 证据 | 由哪一行写出 | 只在何时存在 | 谁来核、何时 | 状态 |
|---|---|---|---|---|---|---|
| 1 | 论文主表（8 项：B、W3、W4、N6_S0、W2、W1、S_S0、B_minus_W3；各通过颗和合并）[C07][C08] | 主表行 | paper1309.build 组表，PaperSummary 收下 [C09][C10]；经 Receipt.first 交原端写盘 [C11] | 原端写盘之前只在内存。所用的私有分解从 j 中取出，不进 joint.json [C12] | accept30.primary 核加和与合并均值 [C13]，收件时 | 本次运行会留下（原端的主表文件）。若原端没写成，可由盘上三颗文件重算，**未演示** |
| 2 | 论文补充表（33 列）[C14] | 补充表文本 | tables29.t1 [C15]，经 paper29 交 Receipt.extra [C16][C17] | 原端写盘之前只在内存 | accept30.supplemental 核 33 列 [C18] | 本次运行会留下。内层算不出时该栏写 absent 及原因 [C19]；外层出错只把类型留在内存 [C20]，**拿不到** |
| 3 | 合并投影与符号（增补 v0.10 的登记措辞）[C21] | joint.json 的 extension.projection：状态、措辞、读法档位 | main.joint 第 309 行 [C22]，写盘在第 416 行 [C23] | 写盘后一直在 | t1_judge_r2.judge，收货时 [C24] | 本次运行会留下 |
| 4 | 门槛与通过颗数、逐颗与合并的各臂 | joint.json 的 gates、passing、per_seed、views、delta_mm、mean_of_ratios、receipts | main.joint 与第 415–416 行 [C23][C25] | 同上 | 导出程序（NDPNet 版还没写，见第 18 号） | 本次运行会留下 |
| 5 | 外发最小汇总 | restricted_summary.json | 第 417 行，经 disclosure 的隐私核对 [C26][C27] | 同上 | 导出与核收 | 本次运行会留下 |
| 6 | 首读字段丙节的 19 项（alignment 两组各 7 项，R2 等 5 项），每颗 [C28][C29] | seed.json 的 summary | scoring 第 214 行算，第 239 行放入，private 第 338 行写盘 [C30][C31][C32]；窗数不超过 4 的格只留窗数 [C33] | 写盘后一直在 | NDPNet 导出程序（未写） | 本次运行会留下 |
| 7 | sumx2 清单的其余各组（权重 6 视图各行、E 与 H 各项、策略、K2、K7、投影）[C34][C35] | joint.json 与三份 seed.json | 同第 3、4、6 号 | 同上 | NDPNet 导出程序（未写） | 本次运行会留下 |
| 8 | 出手分解要的逐窗 J(C)、J(S)、J(N6)（X=W1，Y=W4）[C05][C36] | 每颗 actions.jsonl 每行两个视图的 C_eval、S、N6、W1、W4 | scoring 第 234 行 [C37]；private 第 331–334 行写盘 [C38] | 写盘后一直在 | 受限端，凭负责人的导出令事后算 [C39] | 本次运行会留下。**241 受限目录里的这三份文件在事后算完之前不能删** |
| 9 | 逐窗出手标志：S 用 S_abstain，N6 用 N6_abstain | 同上各行 | S：第 235 行 [C40]；N6：flags31 第 67 行 [C41] | 同上 | t1_judge_r2 报逐颗逐视图缺标志窗数 [C24] | 本次运行会留下。出错时该视图全记 null [C42] |
| 10 | 资格（有无可换对象） | 同上各行的 S_eligible，以及 outside 与动作菜单 | flags31 第 67 行；outside 是场景原有字段 [C41][C43] | 同上 | 同上 | 本次运行会留下 |
| 11 | 登记权重 | 无单列：每窗等权，由行数决定 | reader_r2 每窗自成一日一录制 [C44]；汇总取均值 [C45] | — | 事后计算时按行数 | 本次运行会留下（隐含） |
| 12 | 支持与普查：哪些窗有完整结果、行数核对、折号、顺序、自助矩阵 | seed.json 的 census、checked、fold_sha、ordered_ids_sha256、bootstrap | scoring 第 199、240–243 行 [C46][C47] | 写盘后一直在 | main.accepted 与 joint 的对齐核对 [C48] | 本次运行会留下 |
| 13 | 策略对照（K1、K2、K7、first）与其训练配置（含线程数） | seed.json 的 controls，含 controls.training | policies 第 299–300 行 [C49] | 写盘后一直在 | 导出程序 | 本次运行会留下；**线程数与 S5 不同**，见走查表第二节 |
| 14 | S5 正控为 T1 作证：同一读本、同一 K6 回执 | cfg 中的 code、positive_control；入口核读本身份 | entry30 第 26 行 [C50]；adapter_r3 第 24 行 [C51] | cfg 只在原端手里 | 统筹核收 | **须在启动时由原端记下**（保存 cfg 与 pin） |
| 15 | 数值环境（解释器、numpy 和 torch 版本、线程、绑核、环境变量）——负责人裁定它是科学条件 | 无 | 读本和入口都不写 | 进程活着时 | 统筹核收 | **须在启动时由原端记下**。S5 的外层记录可作先例 [C52] |
| 16 | 用时、CPU、内存峰值 | 无 | 读本和入口都不写 | 进程活着时 | 负责人要的估时核对 | **须在启动时由原端记下**，可照 S5 外层的写法 [C52] |
| 17 | 标志缺失的原因 | flags31.LOG | 只在内存 [C53] | 进程活着时 | — | **拿不到**，除非原端在 once 返回后把 LOG 写进自己的记录；入口不改 |
| 18 | 首读一次交回的字段（sumx2 清单、加丙节 19 项）[C06][C04] | 导出文件 | NDPNet 版的导出程序**还没写**；sumx2 钉的是 DenseTNT 的尝试号和目录 [C54] | — | — | 首读前要写好并在自造数据上验收 |
| 19 | 逐窗 N6 门控分数与阈值 | 无 | 只在内存，只写出是否出手 [C55] | 进程活着时 | — | **拿不到**；现有要求只要标志 [C05] |
| 20 | 逐窗的真值轨迹 | 无 | 按设计从不写盘；行里只留各动作的 ADE [C56] | 进程活着时 | — | **拿不到**（设计如此）。若登记或论文要用 FDE 等其他误差，读完就补不回来；登记里有没有，要在逐词那一遍里查 |
| 21 | 策略对照的逐窗决策 | 无 | 只写汇总 [C49] | 进程活着时 | — | **拿不到**；现有要求只用汇总 |
| 22 | 三颗回执与原端确认 | joint.json 的 receipts；原端的确认记录 | 第 415 行 [C25]；原端 accept | 写盘后 | 原端 | 本次运行会留下；原端那份**未核** |

**读完就拿不到的（单列）：** 第 2 号的外层错误类型，第 15、16 号（若原端不在启动时记），第 17、19、20、21 号。其中第 15、16 号有先例可照做；第 17 号要原端多写一行；第 19、21 号现有要求不用；第 20 号要在登记逐词那一遍里确认没有用到。

**这一版还没做的：** 登记文件的逐词过一遍；原端代码；NDPNet 导出程序。

```claims
C01 | sha | T5\cl1329_keyan11\ORDER_OWNER_T1_DRAFTS_20261223.md | 7f3b52b559bf3e1d69ec271163b0828fe8b26ca3606ff8fa3b68150b36e2ef69
C02 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 353 | contains "def execute(cfg,pin,runtime,out,short=False,fixture=None):"
C03 | sha | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 4d10f33d7ad141ca026b531ac2265bfb3e1313aef631479f17df70ed1dec15ad
C04 | sha | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | fe12932dfbcbf85d7dd1c8c685c4baa8836d54d8b7e610845542b27593e522ac
C05 | sha | T5\cl1336_answer_keyan11_acted_flags\ANSWER_KEYAN11_ACTED_FLAGS_20261222.md | c2d3279ffddaa78a23b1c0f1ed9c1651bdbb7e86cdd980dd330fb058f4a25b4e
C06 | sha | T5\cl1333_ndp_s5_release\RELEASE_NDP_S5_P01_20261222.md | 3b9c7a551a009b82ece95b23027cdcdaef1802bf9a917d7f4ac2d48bcab12058
C07 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\paper1309.py | 9 | contains "COLUMNS=(('B','C_eval'),('W3','W3'),('W4','W4'),('N6_S0','N6'),"
C08 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\accept30.py | 6 | contains "FIELDS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 414 | contains "paper=paper1309.build(j,private_decomp)"
C10 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 419 | contains "need(receive(pin,paper) is True,"
C11 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\accept30.py | 80 | contains "need(self.take_primary(scope,pin,model,passing,rows) is True)"
C12 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 411 | contains "private_decomp=j.pop("_private_decomp")"
C13 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\accept30.py | 48 | contains "for k,v in values.items():close(math.fsum(points[str(s)][k] for s in members)/len(members),v)"
C14 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\accept30.py | 54 | contains "need(len(header)==len(set(header))==33 and tuple(next(rows))==header)"
C15 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 423 | contains "receive.side21=tables29.t1(products,j,1e-9)"
C16 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\paper29.py | 107 | contains "consume(t1(receiver, getattr(sink, 'side21', None)))"
C17 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\accept30.py | 91 | contains "ack=self.take_supplement(text)"
C18 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\accept30.py | 86 | contains "try:status=supplemental(text,self.points,self.header)"
C19 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\tables29.py | 66 | contains "side['executed_status'] = 'absent:' + (str(x) or type(x).__name__)"
C20 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 426 | contains "receive.side21_error=type(error).__name__"
C21 | line | T5\cl1329_keyan11\ndp_t1\precheck_t1_r2.py | 24 | contains "ADDENDUM_SHA = '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'"
C22 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 309 | contains "out["extension"]=projected.joint(name,products,matrix=M)"
C23 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 416 | contains "(out/"joint.json").write_bytes(encode(j))"
C24 | sha | T5\cl1329_keyan11\ndp_t1\r3\t1_judge_r2.py | 14dc5f634e53f464cdd05e38d68cbe7e2ecf16f62f01afe5d9780a0f0d639484
C25 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 415 | contains "j["receipts"]=receipts"
C26 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 417 | contains "(out/"restricted_summary.json").write_bytes(encode(disclosure(j)))"
C27 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 322 | contains "need(len(x)<=3,"vector")"
C28 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 81 | contains "`alignment_raw_` 和 `alignment_abstain_` 两组，各七项"
C29 | line | T5\cl1334_first_read_fields\SUPP_FIRST_READ_FIELDS_WOMD_20261222.md | 82 | contains "`R2`、`R2_above_09`、`holdout_R2`、`interaction_rms`、`W`。"
C30 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 214 | contains "stats=r.items18.cl197_bootstrap(bases,M[:common.PREFIX_ROWS])"
C31 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 239 | contains "summary=stats"
C32 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 338 | contains "meta.write_bytes(encode(dict(p,rows=l.digest(rows),components=l.digest(path))))"
C33 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 217 | contains "stats={k:v if v.get("n",5)>4 else {"n":v["n"]} for k,v in stats.items()}"
C34 | line | T5\cl1329_keyan11\dense_t1_sum\sumx2.py | 27 | contains "STATS = ('E','H','Hdel','Hdelall','Hcomb','H_nat','model_minus_CV')"
C35 | line | T5\cl1329_keyan11\dense_t1_sum\sumx2.py | 23 | contains "VIEW = 'F0-36-weight6'"
C36 | line | T5\cl_mainline_transfer_20261222\CHOICE_20261222.md | 20 | contains "令 $X=J(C)-J(S)$、$Y=J(C)-J(N6)$"
C37 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 234 | contains "row[key]=dict(C_eval=c,N6=n,S=s,W4=n-c,W2=s-n,W1=s-c"
C38 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 334 | contains "f.write(encode(s)+b"\n")"
C39 | line | T5\cl1336_answer_keyan11_acted_flags\ANSWER_KEYAN11_ACTED_FLAGS_20261222.md | 28 | contains "汇总以后凭负责人的导出令在受限端算"
C40 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 235 | contains "S_action=swaps[j] if j>=0 else None,S_abstain=j<0,"
C41 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\flags31.py | 67 | contains "d['N6_abstain'], d['S_eligible'] = vals[i]"
C42 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\flags31.py | 65 | contains "d['N6_abstain'] = d['S_eligible'] = None"
C43 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 333 | contains "id index fold slots outside winner U32"
C44 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 218 | contains "day=idx,rec=idx"
C45 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 270 | contains "point=float(x.mean())"
C46 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 199 | contains "census.append([w,bool(valid.all())])"
C47 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 242 | contains "fold_sha=identity([[s["id"],s["fold"]] for s in scenes]),bootstrap=dict(seed=common.MATRIX_SEED,"
C48 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 249 | contains "("census","fold_sha","ordered_ids_sha256","bootstrap","binding")"
C49 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 299 | contains "training=cfg.as_dict()"
C50 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 26 | contains "need(len(code)==65 and sha(raw)==READER"
C51 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\adapter_r3.py | 24 | contains "need(digest(e['k6_receipt'])==config['positive_control'])"
C52 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\outer5.py | 22 | contains "elapsed_ns=time.monotonic_ns() - t0, maxrss_kib=ru.ru_maxrss, user_s=ru.ru_utime, system_s=ru.ru_stime)"
C53 | line | T5\cl1329_keyan11\ndp_t1\r3\entry30\flags31.py | 19 | contains "LOG = []"
C54 | line | T5\cl1329_keyan11\dense_t1_sum\sumx2.py | 15 | contains "ATTEMPT = 'DenseTNT-CL1330-T1-a01'"
C55 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl248_core.py | 50 | contains "act = np.isfinite(score) & (np.asarray(score) > tau)"
C56 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 333 | contains "mode_ade minADE6 action_ade"
N01 | nocode | 分级说明，不断言代码
```
