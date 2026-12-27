# MTR WOMD 首读走查表

Tier 3 - 若有错，首读可能在标签打开之后才失败，花掉的那一颗拿不回来；首读批准之前都能改正 {{N 分级与范围说明}}。
Action: none

MTR WOMD（241），Claude Code。{{NOW}}，台北时间。照统筹 12-24 13:17 的话写 {{E records/RULING_20261224_1317.txt | 从生产入口到最后一次写盘，每步一行}}。格式照 NDPNet 那两份 {{S cl1329_keyan11/ndp_t1_prelaunch/WALK_NDP_T1_DRAFT02_20261223.md}}。**这份不是放行，首读没有批。** 写它时没有连服务器，没有打开标签、标注、账本里的数。

走的是放行草稿写的那一套：程序 80 个文件，主机 241，三颗 20261006、20261007、20261008（下面写 06、07、08），每颗 5,858 窗 {{S RELEASE_DRAFT_MTR_WOMD_20261224.json}}。起跑次序照看守说明：`check`、`prelabel`、`20261006`、看四处、`all` {{S WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md}}。

**“哪次跑过”一栏用的词**

- **真账本预跑**：12-24 02:23 到 11:39，241，三颗真账本、真输入，正式程序 `prelabel41.py` {{E records/final_numbers/dress_numbers.txt | FINISHED rc 0}}。标签源关着。真值是用预测造的替身，CV 也是替身，毫米容差收紧到十分之一。整段统计都算到底，含第二条独立通道和 C。**但记录不落盘，不验收，不交接，不合并** {{L prelabel41.py | nothing made with the stand-in truth can be mistaken for a reading}}。
- **241 的 60 窗**：241，造的数，正式入口，31 种情形全部走完 {{E records/site241/w19.txt | 60 windows: 31 cases with rc 0, none without}}。其中一套用 60 个造的场景文件和造的标注文件，从放行检查走到合并，用的就是正式标签源那个类，新旧两种标签源写出的 38 个文件逐字节一样 {{E records/site241/b07_b08_look1.txt | same rc 0 | files=38 failed=0}}。
- **只在本机**：本机的 74 个测试，造的数 {{E records/VALIDITY_DIGEST.txt | 71b0dcbc}}。
- **旧版全规模**：12-23，241，造的数，三颗各 5,858 窗，从免标签预跑走到合并，记录真的落盘、验收 {{E first_read_parent/records/trial_numbers41.txt | total 7061 s = 1 h 58 min}}。用的是**第一版**程序；第二版没有做过这一趟。
- **没跑过**。
