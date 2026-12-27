A, B, E = 'walk_body_1.md', 'walk_body_2.md', 'evi_body_2.md'
R = {A: [
 ('格式照 NDPNet 那两份 {{S cl1329_keyan11/ndp_t1_prelaunch/WALK_NDP_T1_DRAFT02_20261223.md}}', '格式照 NDPNet 那两份 {{S cl1329_keyan11/ndp_t1_prelaunch/WALK_NDP_T1_FINAL01_20261224.md}}'),
 ], B: [
 ('真标签源一直关着；241 上用的是造的 60 个文件 {{L labels41.py | def scan(self ## 2}} | 花掉 |',
  '真标签源一直关着；241 上用的是造的 60 个文件 {{L labels41.py | def scan(self ## 2}}。**旁证很强：DenseTNT 首读在 241 上用同一份绑定文件** {{E cl1329_keyan11/dense_t1_sum/join_supp/code241/provider24.py | RELEASE = \'6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588\'}}**、同一个文件夹，把这批文件逐份核摘要、解包，三颗都读到了底** {{E cl1329_keyan11/ndp_t1_prelaunch/WALK_NDP_T1_FINAL01_20261224.md | DenseTNT 首读在 241 上用同一解释器读过同一批场景，跑完}} | 花掉 |'),
 ('以前读过这些文件的程序，路径里都带着 MetaDrive {{N 三位读者核过的是本机上 MTR 输入构建、CL436 正式读取、Wayformer 首读三处的程序}} | **花掉，而且 5,858 窗一起拒** | **能查。**',
  '较早读过这些文件的程序，路径里都带着 MetaDrive {{N 三位读者核过的是本机上 MTR 输入构建、CL436 正式读取、Wayformer 首读三处的程序}}。**DenseTNT 首读不同：它用平常的办法解包** {{E cl1329_keyan11/dense_t1_sum/join_supp/code241/provider24.py | scene = pickle.loads(bound_bytes(p,h))}}**，而且要求进程是隔离启动，外面加的路径不算** {{E cl1329_keyan11/dense_t1_sum/join_supp/code241/provider24.py | need(sys.flags.isolated and sys.dont_write_bytecode and __debug__)}}，照样读完。所以这一条的可能性已经很小；还没核的是它那次用的解释器和程序自己加的路径 | **花掉，而且 5,858 窗一起拒** | **能查，一次只读就够。**'),
 ('那以后没有人再核 {{N', '后来 DenseTNT 首读三颗又各核过一遍（同第 1 条）；那以后没有人再核 {{N'),
 ], E: [
 ('格式照 NDPNet 那一份 {{S cl1329_keyan11/ndp_t1_prelaunch/EVIDENCE_NDP_T1_DRAFT02_20261223.md}}', '格式照 NDPNet 那一份 {{S cl1329_keyan11/ndp_t1_prelaunch/EVIDENCE_NDP_T1_FINAL01_20261224.md}}'),
 ]}
