# Assembles the planted-signal consultation packet: English body + verbatim excerpts located by a unique snippet
# in each source file + a table generated from the stored U-band output. Nothing is typed by hand from the sources.
import re,hashlib
T5='..'
PR='cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md'
PM='cl162_policy_pipeline_code/PROMPT_CL162_policy_pipeline_code.md'
RP='cl162_policy_pipeline_code/REPORT_CL162.md'
C231='cl231_policy_stage_real_run/REPORT_CL231.md'
AM='cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md'
RG='AutoBot report, G_direct table (columns: system 1, 2, 3, three-system mean)'
RS='AutoBot report, R_swap table (columns: system 1, 2, 3, three-system mean)'
RT='AutoBot report, run table (columns: run, start and end, wall clock, exit code, peak memory, GPU peak, mean CPU, fits / failures)'
EX=[ # (short name, relative path, unique snippet)
 ('Policy-stage registration (frozen)',PR,'折的规则：每个城市层按'),
 ('Policy-stage registration (frozen)',PR,'**G_direct 的输入 x(o, i)，111 维**'),
 ('Policy-stage registration (frozen)',PR,'**G_direct** [名称已登记'),
 ('Policy-stage registration (frozen)',PR,'**P_del** [定义来自 Q2 的锁定'),
 ('Policy-stage registration (frozen)',PR,'- **网络**：标准化后的输入'),
 ('Policy-stage registration (frozen)',PR,'- **优化**：AdamW'),
 ('Policy-stage registration (frozen)',PR,'**阳性对照** [已裁定 11-13 18:06]'),
 ('Pipeline-code dispatch',PM,'7. **合成标签与测试**'),
 ('Pipeline-code report',RP,'- (a) **noise**：'),
 ('Pipeline-code report',RP,'- (b) **planted**：'),
 ('Pipeline-code report',RP,'- (c) **heavy**：'),
 ('Pipeline-code dispatch',PM,'- T5 在纯噪声上'),
 ('Pipeline-code report',RP,'| noise | 嵌套 U，三系统平均（mm） |'),
 ('Pipeline-code report',RP,'| G_direct | 15.40 [13.62, 17.18] | 0.613 | 16.01 |'),
 ('Pipeline-code report',RP,'| P_del | 1.43 [0.90, 1.96] | 0.316 | 1.42 |'),
 ('Pipeline-code report',RP,'- 次要指标：pw = 0.6·top1'),
 ('Pipeline-code report',RP,'- **耗时**：3:08:17'),
 ('AutoBot policy-stage report (development set)',C231,'**阳性对照**：values S0 0.0'),
 ('Policy-stage registration (frozen)',PR,'**网格（三个策略相同，12 个点'),
 ('Policy-stage registration (frozen)',PR,'出手条件一律是 s_w > τ'),
 ('Policy-stage registration (frozen)',PR,'**选择准则**：对全部候选'),
 ('Policy-stage registration (frozen)',PR,'- **可替换窗口**：评估窗口中'),
 ('Policy-stage registration (frozen)',PR,'- 有评估窗口但没有可替换窗口的'),
 ('Policy-stage registration (frozen)',PR,'- N_w ≤ K 的窗口没有合法替换'),
 ('Policy-stage registration (frozen)',PR,'- 每个量按系统分别报'),
 ('Policy-stage registration (frozen)',PR,'**R_swap** 只报：U'),
 ('Policy-stage registration (frozen)',PR,'9. 所选动作的预测均值对实现均值'),
 ('Stage-2 registration amendment (frozen)',AM,'| Δ 的形式 | Δ（mm）= 0.01'),
 (RT,C231,'| R-own | 11-16 13:36:29'),
 (RT,C231,'| R-add | 11-16 22:19:19'),
 (RT,C231,'| R-loso | 11-17 03:34:10'),
 ('Pipeline-code report',RP,'- **对真实运行的估计**'),
 (RS,C231,'| share_D>Delta | 0.19499059511663913'),
 (RS,C231,'| share_D<-Delta | 0.19798903379607297'),
 (RS,C231,'| share_D<0 | 0.4299368868894324'),
 ('AutoBot report, row repeated verbatim in the policy tables (columns: system 1, 2, 3, three-system mean)',C231,'| 3_oracle_mean | 57.35374316482015'),
 (RG,C231,'| 5_quantiles_acted.q0.01 | -527.3497541407706'),
 (RG,C231,'| 9_pred_mean_acted | 68.84053271513459'),
 (RG,C231,'| 9_real_mean_acted | -86.71278888200601'),
 ('Pipeline-code report, planted-label table (columns: policy, nested U three-system mean, further columns)',RP,'| H_cv（调） | 0（三系统都选全弃权）'),
 ('Pipeline-code report, planted-label table',RP,'| R_swap（精确期望） | −20.34'),
 ('Pipeline-code report',RP,'- T5（全规模植入信号）：G_direct、P_del 明显为正'),
 ('Pipeline-code report, synthetic-input table',RP,'| `x_oi.npy` | 9faa8ace60be1201'),
]
LINEREF = re.compile(r"(\b[\w.-]+\.(?:py|sh|md|json|txt|yaml|yml|cfg):\d+)|(第\s*\d+\s*(?:–|-|至)?\s*\d*\s*行)")
EXPECT = re.compile(r"\b(exactly|must see|expect(?:ed)?|must print|must show)\b|(?<![-\w])only\b(?![.。)）])|恰好|必须看到|应当看到|预期|唯一|仅", re.I)
def snippet(text):
    for seg in re.split(r'[|"]',text):
        seg=seg.strip()
        if len(seg)>=6: return seg[:28].rstrip()
    raise SystemExit('no snippet: '+text[:40])
shas={}
for _n,rel,_s in EX: shas[rel]=hashlib.sha256(open(T5+'/'+rel,'rb').read()).hexdigest()
DG={dg:'C%02d'%(60+j) for j,(rel,dg) in enumerate(sorted(shas.items()),1)}
ex_lines=[];claims=[]
for i,(name,rel,snip) in enumerate(EX,1):
    L=open(T5+'/'+rel,'rb').read().decode('utf-8').replace('\r','').split('\n')
    hits=[k for k,l in enumerate(L,1) if snip in l]
    assert len(hits)>=1 and len({L[k-1] for k in hits})==1,(snip,hits)  # a row repeated verbatim in several tables is taken at its first line
    n=hits[0]; text=L[n-1].strip(); tag='C%02d'%i
    assert not re.search(r'\b[0-9a-f]{64}\b',text) or all(h in DG for h in re.findall(r'\b[0-9a-f]{64}\b',text)),text[:60]
    shown=[]
    for seg in re.split(r'(?<=[.。;；!?！？])(\s+)',text):
        if seg.strip() and shown and (EXPECT.search(seg) or LINEREF.search(seg)) and tag not in seg:
            seg='['+tag+'] '+seg
        for h in re.findall(r'\b[0-9a-f]{64}\b',seg): seg='['+DG[h]+'] '+seg
        shown.append(seg)
    ex_lines.append('- [%s] %s: %s'%(tag,name,''.join(shown)))
    claims.append('%s | line | T5\\%s | %d | contains "%s"'%(tag,rel.replace('/','\\'),n,snippet(text)))
for j,(rel,dg) in enumerate(sorted(shas.items()),1):
    claims.append('C%02d | sha | T5\\%s | %s'%(60+j,rel.replace('/','\\'),dg))
src='\n'.join('- [C%02d] %s'%(60+j,rel) for j,(rel,dg) in enumerate(sorted(shas.items()),1))
num=r'(-?[0-9.]+(?:e-?[0-9]+)?)'
LR=open(T5+'/'+C231,encoding='utf-8').read().replace('\r','').split('\n')
D=float(re.search(r'Δ = ([0-9.]+) mm',LR[101]).group(1))
rows=[];sec=None;reach=0;reach_mean=0
for i,l in enumerate(LR,1):
    m=re.match(r'#### (\S+)',l)
    if m: sec=m.group(1)
    if l.startswith('| 1_U 带 |') and sec in ('G_direct','H_cv','P_del','R_swap'):
        b=[tuple(map(float,x)) for x in re.findall(r'\['+num+', '+num+r'\]',l)]
        assert len(b)==4
        assert LR[i-2].startswith('| 1_U |')
        pts=[float(x) for x in LR[i-2].split('|')[2:6]]
        for k,lab in enumerate(('system 1','system 2','system 3','three-system mean')):
            hit=b[k][1]>=D
            if k<3: reach+=hit
            else: reach_mean+=hit
            rows.append('| %s | %s | %.3f | %.3f to %.3f | %.3f | %s |'%(sec,lab,pts[k],b[k][0],b[k][1],(b[k][1]-b[k][0])/2,'yes' if hit else 'no'))
assert len(rows)==16
table='| policy | system | U (mm) | nominal band (mm) | half-width (mm) | upper end at or above Delta |\n|---|---|---|---|---|---|\n'+'\n'.join(rows)
summary='Delta read from the report: %.3f mm. Per-system bands with upper end at or above Delta: %d of 12. Three-system-mean bands with upper end at or above Delta: %d of 4.'%(D,reach,reach_mean)
body=open('body_packet_cl703_r3.md',encoding='utf-8').read().replace('[P','[C')
for key,val in (('@@UTABLE@@',table),('@@USUMMARY@@',summary),('@@SOURCES@@',src),('@@EXCERPTS@@','\n'.join(ex_lines))):
    assert body.count(key)==1,key
    body=body.replace(key,val)
out=body.rstrip('\n')+'\n\n```claims\n'+'\n'.join(claims)+'\n```\n'
open('PACKET_PLANTED_SIGNAL_r3.md','w',encoding='utf-8',newline='\n').write(out)
print('PACKET',hashlib.sha256(out.encode('utf-8')).hexdigest(),len(out.encode('utf-8')),'excerpts',len(EX))
