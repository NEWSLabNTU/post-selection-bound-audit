# 补充一：NDPNet T1 的线程、241 演练和三个逐窗的量

Tier 1 - 若有错，T1 首读要多占两天，或读完才发现缺一项；首读之前都能改正 [N01]。
Action: run

写于 2026-12-23 20:16，统筹（Claude 会话）。收件：科研（11）。补的是 10:18 的派发 [C01]。

## 一　我错在哪里

上午我建议 T1 的策略训练照 S5 用 1 个线程，也收了“约 1.2 到 1.5 小时”的估时。两条都错。

- **S5 不训练策略。** 它在策略那一步走的是精简版 [C02]，只算匀速预测那两种对照 [C03][C04]。你第 7 版写“一组包含全预算策略训练”，与代码不符。
- **T1 要训练三种策略** [C05]，每颗合计七十五次拟合，每次最多一万步 [C06][N02]。
- DenseTNT 的 T1 实测历时 14.2 小时，CPU 合计约 62.7 小时 [C07][C08]。照这个量，1 个线程要两天半以上。这是推算。

所以“S5 的数值环境为 T1 作证”这个理由，对策略训练不成立：S5 没有这一步可以作证。

## 二　要做的

**前两条要负责人转发时写明“同意”才生效。没有写，就只做第 3 条，而且照现在的 1 个线程做。**

1. **策略训练改回代码默认的 8 个线程** [C09]，与 DenseTNT 的 T1 相同；主表两次拟合的设置照旧不变。原端里写死 1 个线程和单核的几处一起改 [C10][C11]。绑的核避开 S5 的三个，也避开别人正在用的。
2. **停掉 r01，r02 不再起。** 它们走完要好几天，而要证的事第 3 条今晚就能证。停之前把日志和目录原样留下，写明是谁、什么时候、为什么停。只停你自己起的这两个。
3. **改用短步数走整链，两份并行。** 仍由正式入口和真实启动方起，读真实的无标签输入，真值自造；只把策略训练的步数换成本机快版用过的 1、2、3。一份带增补，一份拿掉增补。新的一次性目录和假尝试号。
   - 前两条生效的话，先改完再起这两份，免得走的不是最终设置。
   - 起之前空余内存要够两份同时跑，不够就先后跑。
   - 要报：三颗各自的时长和内存峰值、写盘大小、每颗停在哪一步都有进度行。
   - 顺手量三种策略在 8 个线程下每一步要多久，各量两百步，据此估正式首读的时长。

**内存上限先不定。** DenseTNT 的 T1 峰值是 21.3 GiB [C07]，而现在写的是 20 GiB，超了就在花费之后停下。等这两份走完三颗，你报峰值，我来定。

## 三　三个逐窗的量

**只有负责人转发时写明“要”，这一节才做。** 主线总表要在首读时多留几个量，读完就没有了 [C12]。我查了读本写进私有行的字段，里面没有它们 [C13][N03]。

- N6 的带符号投影，取过门槛之前的值，连同该折的门槛。
- N6 所选、S 所选两次拟合各自的预测残差，逐帧长度的平均，毫米。
- S 替换的位移不必存，选了哪一个已经在行里，读完用账本就能算。

做法照你写出手标志的那个模块 [C14]：读本不改，出错只记缺，不停。只取主先验视图。只进每颗的私有记录，合并件和导出里不许出现。加上前后，其余各份逐字节相同。做完再起第二节第 3 条的两份。

## 四　你第 8 版草稿里问的

我看了你目录里还没核对的第 8 版草稿，先答三处，不用等：

- **签字记录：** `T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md` [C15]。
- **定位文件：** DenseTNT 正式读取用的，和你原端写的是同一份，路径和摘要都相同 [C16][C17][C18][C19]。
- **共用访问日志：** WOMD 那一本 `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md` 里只记了输入构建和摘要计算，没有已做的几次首读 [N04]。请查清它们各自的访问记录在哪里，补一段指向它们的说明，写明是补记。不急，不开标签。

第 8 版照常交，把本件的结果并进去。

```access
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl1340_signatures_womd_pages
READ | pc | T5\cl_mainline_mechanism_20261223
WRITE | pc | T5\cl1329_keyan11
WRITE | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
```

```claims
C01 | sha | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | fac015c031ce7d783d1a0f76c1c7dbdfde7067b36fa42f1cf59dc929e797d4c1
C02 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\retained107\scoring5.py | 84 | contains "extra=retained(policies"
C03 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\retained107\s5_controls_pc.py | 24 | contains "H_cv_zero"
C04 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\retained107\s5_controls_pc.py | 26 | contains "'H_cv'"
C05 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 154 | contains "G_direct"
C06 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 19 | contains "10000"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "51143879438474"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "197282.799292"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 336 | contains "threads=8"
C10 | line | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\t1_run.py | 136 | contains "s['threads'] == 1"
C11 | line | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\t1_run.py | 237 | contains "threads=1"
C12 | sha | T5\cl_mainline_mechanism_20261223\NOTE_TO_COORDINATOR_DECISION_SCALARS_AND_SPEED_TABLE_20261223.md | ded9e634ae559906ded7c325e7feb012a31da8460d1355a085631550f5315c3b
C13 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 234 | contains "row[key]=dict(C_eval=c,N6=n,S=s,W4=n-c"
C14 | sha | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\flags31.py | 4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc
C15 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C16 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 22 | contains "/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json"
C17 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 25 | contains "6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588"
C18 | line | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\t1_site.py | 37 | contains "/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json"
C19 | line | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\t1_site.py | 38 | contains "6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588"
C20 | exec | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\entry32.py | e2bb3e33ab671281c00ba5be8f159483acf40ab950e7a862f56c6ccd018244da
N01 | nocode | 分级说明
N02 | nocode | 统筹读 core.py 的 nested 数的：每种策略五个外折，每折四次内层拟合加一次外层拟合，三种策略合计七十五次；外层那次只训练到选中的步数
N03 | nocode | 统筹读 main.py 第 185 到 245 行得出；没有运行
N04 | nocode | 统筹读过这份日志的全部标题和条目首行
```
