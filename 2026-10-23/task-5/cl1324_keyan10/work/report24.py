from paper_report24 import *
from terminal24 import *
name='SUMMARY_CL1324'+('' if len(sys.argv)==1 else sys.argv[1])
pcs.update(KREQ=P/'REQUEST_K6_CL1324.md',KREC=P/'CLAIMS_REQUEST_K6_CL1324.txt',OLD=p19/'SUMMARY_CL1319_r2.md',NEWTV=B/'rv71_24.txt',NEWTS=B/'mt67_24.txt',KCONF=P/'dense/t1_prepared/scope.diff',US=B/'wf67_24.txt')
second=second.replace('{INSTALLPLACE}',"""241 在 11:13:43 将两个调度入口及确认程序 3 件共 28,612 B 装至 KEYAN10_CL1324_coord 并回验，只存代码，未签发。{HSN HSM CST TC}
原 HP07 入口只识别 K6 成功收口，现有故障退出不满足该判断，排期必须同时核实原失败退出及新作业不重叠。{HPJ HPL ERR}""")
second=second.replace('DenseTNT T1 拟用','''T1 另分交接与读取两份凭据，首颗开件前须取得三份确认、两端正常退出及中转结束证明，入口差异仅做静态复核，监督端实际绑定仍待新号。{NEWTV NEWTS KCONF}
DenseTNT T1 拟用''')
decision="""
## 现在需要负责人决定的事项 {KREQ KREC}
仅合送 REQUEST_K6_CL1324 第 20–30 行，建议单限 E9 将 CL1319 原 12 GiB 进程检查线改为 32 GiB，以新号 a02 再做一次三颗全扫、校准私表交接和合成正控。{OLD KREQ ERR}
三颗匿名页加 32 GiB 后按现有 70 GiB 算约余 10.936 GiB，不能保证运行峰值。{KREQ BNK AUT}
新号仍按原公式控制，最多另用 48 小时 CPU 墙钟，若不批准则保留原失败和已启用统一 B，K6 不认证，T1 暂停。{KREQ O9 ACT}
本次不请批正式读取或其他已批事项。{KREQ F}
"""
headline="""**本轮新增正式模型读数为零。** {F TAB Q2 ERR WA HS}
已完成 DenseTNT 三颗转运、联合验收、B4、B5 和统一 B 切源，合成正控首组因进程内存限制中断，未发 T1。{A FOUR FIVE ACT ERR TC O9}
"""
content=tag(headline+'\n'+body+halt+diagnostics+second+'\n'+mainrows()+decision)
build(name,'五模型实收及论文表',content,pcs)
gate(name)
