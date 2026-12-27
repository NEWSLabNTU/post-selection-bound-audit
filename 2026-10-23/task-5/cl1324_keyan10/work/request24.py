from checkdoc24 import *
x=json.loads(t(log(9697,'meta.json')))
assert x['rc']==0 and x['stdout_sha256']==h(log(9697)) and x['request_sha256']==h(d/'b5/evidence24.sh')
v=t(log(9697)).splitlines()[1].split()
assert v[0]=='B5_EVIDENCE_ONLY' and v[6:]==['13','3','activated=false']
pcs.update(FIVE=log(9697),END=log(9697,'meta.json'),OLD=rec/'cl1324_r3close',BIND=log(9689),REC=d/'b5/registry24_r2.py')
name='REQUEST_DENSE_CL1324'+('' if len(sys.argv)==1 else sys.argv[1])
build(name,'DenseTNT WOMD 三项申请，分别生效','''## 依据和范围 {F Q14}
241 于 12 月 18 日 10:24:56 完成 B5，三颗及 13 项证据通过，回执第一串为核验结果，第二串为拟用源方案，末项 activated=false。{FIVE END GR REC MP}
06 保留原成功分项及整批失败，07 绑定原前缀和补窗实收，08 绑定双盘整窗，三颗均与对应 B2 a02 同源，沿用原检查点、顺序、折和排除。{Q6 Q13 OLD BIND SUP RC LINK}
双端签收、联合补验和 B4 无标签独算均已完成，选源依据预先锁定为同源可比性，不按收益选取。{A FOUR ASS PRELOCK MTH REV}

## 请负责人分项决定 {F Q14 Q15 Q16}
1. **切源**。仅为本次 DenseTNT WOMD 读者启用上列 B5 对应的统一 B，逐颗匹配 B4 的来源、接收和锚点摘要。{FIVE FOUR LINK RC} 118 保留完整 60 帧，241 仅用已验的前 30 帧及原定分数和身份，保留 133 旧账、CL1205 及故障证据。{Q11 Q13 CL SUP} 批准并登记前仍沿用 CL1205，此项不含私表或评分。{Q14 Q16 CL}
2. **E9 私表及首个零档**。第 1 项生效、原端身份、隔离、资源、计次和受限退出均核实后，在一次在线时段由 118 按原序各提供一次 B2 a02 表，仅含 cuts、values、support 及必要身份，241 仅在受限内存使用。{Q14 Q16 C PR LINK} 沿用端到端加密和原端认证，本机只在内存中转发密文，不落载荷、不持解密能力、不走 B3、不重试直连。{C Q14 PR} 241 一个 CPU 作业以最终读者、三颗全规模输入和合成目标执行首组 (1,P0,0,0)，从绑定前至独算回执计 t 秒，含私表、缓存及两视图，协调端只收计时及资源依据。{Q15 Q16 BR RUN RUNR}
3. **预准余下 106 组的费用规则**。第 2 项首组计入最多 107 组，单作业总历时上限 48 小时，估算为向上取整的 133.5t 加 7,200 秒，即余组各按 1.25t，另留两小时检查和收尾。{Q15 BUD RUNR} 在同进程、观察非零结果前，以实耗、剩余时限及资源复核，只有估算不超限、期限覆盖且逐项绑定获准时才继续，运行中继续核验。{BUD RUN BR} 25% 和两小时为估算，理论首组上限约 1,240.45 秒，实际还需扣额外开销。{Q15 BUD} 若只批首组或任一条件不满足即保留证据关闭，不重开、不补抽、不调整阈值。{Q14 Q16 MTH BUD}

## 方法不变 {Q14 MTH KB}
按 r3 固定两次拟合的输出，分别对两个目标交叉评分并交四格，逐锚同抽同剂量报告未打断增量、残余和衰减。{MTH Q15 Q16} 19 个零档极差只作经验筛查，M 只描述，未有效改变对应关系、已恢复锚不衰减或打断后仍恢复均不认证。{MTH Q14} 保留独算、故障注入和 CV 正反分支，分列信号不足与程序错误。{MTH Q14} 不读真实结果，不含 T1、真实评分及其他模型用途，最终 K6 全规模实测通过再送 T1。{Q14 Q16}''',pcs)
gate(name)
