from status24 import *
import csv,math
ts=T/'cl1324_dense_t1_source24'
pcs.update(DPROV=ts/'PROVENANCE_CL1324.txt',DPS=ts/'SOURCE_SCOPE.txt',DPR=ts/'provider24.py',DPV=B/'mt65_24.txt',EN=T/'cl1280_environment_evidence/REVIEW_CL1280_PROCESSES.md',ENV=T/'cl1278_cross_environment_review/ENV_CL1278_r2.tsv',ENV2=T/'cl1278_cross_environment_review/GATE_CL1278_ENVIRONMENT.md',GRA='figure24.py',DET=q(30).with_name('DETAIL.tsv'),WFL=B/'rv60_24.txt',HPL=B/'rv63_24.txt',HPJ=B/'cl60_24.txt',CST=B/'rv66_24.txt')
body=body.replace('**为什么 WOMD 净值这么小**','### 正负贡献如何抵消').replace('** {TAB Q30 AP}','** {TAB Q30 AP}\n')
body=body.replace('同一支持上，','WOMD 三颗均过门，共 5,858 个场景，场景内合颗再等权，nuPlan 原留出各 4,817 窗，按日、记录、窗分层等权。{HIST DET}\nWOMD 同一支持上，')
body=body.replace('AUTOBOT_SWINGS.tsv 保留','附图 AutoBot_WOMD_CL1324 按同一行汇总作图，菱形标出净改善，图右为事后对照。{SW GRA}\nAUTOBOT_SWINGS.tsv 保留')
body=body.replace('## DenseTNT WOMD',"""### 原实验环境和复现范围 {ENV EN}
- AutoBot WOMD 在 241 的两张 RTX 5090 上运行，三颗 F 卡位依次 0、0、1，highest，每窗连续至多 128，尾批按实际长。{EN ENV}
- 三颗沿同一 F 账比较两臂，V 复原原批，每颗 5,858 窗共 2,427,836 个动作相等。{EN ENV HIST}
- R 卡位依次 1、0、0，六模态最大单坐标差依次 0.293970、0.114441、0.129700 毫米，首选变化均为零，不能用该峰值代替平均收益的不确定性。{EN ENV}
- R 与 V 的 Torch 2.11.0+cu128、CUDA 12.8、cuDNN 91900 有记录，历史 F 的确切 Torch 和完整构建未从原头核实。{EN ENV}
- nuPlan 沿用历史同窗汇总，查 CL1278、CL1280 未查到足以逐颗绑定留出前向的完整主机、构建、Torch、精度、批位及两臂复现证据，未把开发记录外推到留出。{EN ENV ENV2 HIST}
  
## DenseTNT WOMD""")
def mainrows():
 rows=list(csv.DictReader(t(P/'AUTOBOT_MAIN.tsv').splitlines(),delimiter='\t'))
 assert len(rows)==64
 def pt(x):return f"{float(x):.3f}" if x else '—'
 out=['## 附表 · 逐颗和合并，毫米 {TAB HIST}','B 为冻结校准相对原生，W3 为训练校准相对原生，W4 为 N6 相对冻结校准，W1 为 S 相对冻结校准，W2 为 S 相对 N6，正值均指误差降低。{TAB Q31 HIST}',
 'AF 沿用原表，日带和聚类带均保留，空缺原因逐行见原件栏及 AUTOBOT_MAIN.tsv。{TAB HIST Q30}']
 for site in ('WOMD','nuPlan held-out'):
  out+=['','### '+site+' {TAB HIST}','','| 颗或合并 | 对照 | 点值 | 原带一 | 原带二 | 判读或限制 | 依据 |','|---|---|---:|---|---|---|---|']
  for r in rows:
   if r['域']!=site:continue
   def band(n):
    a=r['带'+n]
    return a+' ['+pt(r['下'+n])+', '+pt(r['上'+n])+']' if a else '—'
   out.append('| '+' | '.join([r['种子'],r['对照'],pt(r['点值_mm']),band('1'),band('2'),r['判读或限制'] or '—','{TAB HIST CP}'])+' |')
 return '\n'.join(out)+'\n'
second=second.replace('**交接次序**。','### 交接次序 {F OP}\n').replace('## 同流制表与证据保留','''WF 的调度确认与 HP07 的独立受理均已做代码差异复核，仍要核实实际承诺和作业退出。{WFL HPL HPJ}
{INSTALLPLACE}

## 同流制表与证据保留''')
second=second.replace('本轮没有新增跨环境论文比较','''DenseTNT T1 拟用 CL250 转换场景，历史名单对应 5,858 窗，按统一 B 的缓存顺序和折，仍需逐窗检查 SDC 原第 20 帧和第 21–50 帧有效性。{DPROV DPS DPR DPV}
原始世界坐标米为双精度，固定版本转换器存单精度，拟在原坐标系提升至双精度计算，不声称恢复原始精度。{DPROV DPS DPV}
原转换环境有版本及后续回读佐证，未见转换当时逐字节测量，实际使用还须独立绑定来源。{DPROV}
只有 K6 实测获验后，才合送三颗 T1 各一次定位与受限读取、完整转换场景临时反序列化后只取获准 SDC 字段，以及另一次逐颗私表用途，E9 授权至此为止。{O9 REQ DPS R3}
本轮没有新增跨环境论文比较''')
def tag(text):
 out=[]
 for line in text.splitlines():
  parts=line.split('|')
  for j,part in enumerate(parts):
   refs=re.findall(r'\{[A-Z0-9 ]+\}',part)
   if refs and '。' in part:
    fr=part.split('。')
    for i,s in enumerate(fr[:-1]):
     if s.strip() and not re.search(r'\{[A-Z0-9 ]+\}',s) and (i<len(fr)-2 or not fr[-1].strip().startswith('{')):
      fr[i]=s+refs[-1]
    parts[j]='。'.join(fr)
  out.append('|'.join(parts))
 return '\n'.join(out)
