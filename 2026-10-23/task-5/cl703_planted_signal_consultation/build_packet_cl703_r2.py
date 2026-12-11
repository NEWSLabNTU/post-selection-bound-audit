# Assembles the planted-signal consultation packet: English body + verbatim excerpts located by a unique snippet
# in each source file + a table generated from the stored U-band output. Nothing is typed by hand from the sources.
import re,hashlib
T5='..'
PR='cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md'
PM='cl162_policy_pipeline_code/PROMPT_CL162_policy_pipeline_code.md'
RP='cl162_policy_pipeline_code/REPORT_CL162.md'
C231='cl231_policy_stage_real_run/REPORT_CL231.md'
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
UB='cl693_wayformer_amendment_02_draft/u_bands_cl693_run1.txt'
shas[UB]=hashlib.sha256(open(T5+'/'+UB,'rb').read()).hexdigest()
DG={dg:'C%02d'%(60+j) for j,(rel,dg) in enumerate(sorted(shas.items()),1)}
ex_lines=[];claims=[]
for i,(name,rel,snip) in enumerate(EX,1):
    L=open(T5+'/'+rel,'rb').read().decode('utf-8').replace('\r','').split('\n')
    hits=[k for k,l in enumerate(L,1) if snip in l]
    assert len(hits)==1,(snip,hits)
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
rows=[]
for l in open(T5+'/'+UB,encoding='utf-8').read().split('\n'):
    m=re.match(r'(\S+) line=\d+ mean3_point=(\S+) mean3_band=\[(\S+),(\S+)\]',l)
    if m:
        lo,hi=float(m.group(3)),float(m.group(4))
        rows.append('| %s | %s | %s to %s | %.3f |'%(m.group(1),m.group(2),m.group(3),m.group(4),(hi-lo)/2))
assert len(rows)==4
table='| policy | three-system mean U (mm) | nominal band (mm) | half-width (mm) |\n|---|---|---|---|\n'+'\n'.join(rows)
body=open('body_packet_cl703_r2.md',encoding='utf-8').read().replace('[P','[C')
for key,val in (('@@UTABLE@@',table),('@@SOURCES@@',src),('@@EXCERPTS@@','\n'.join(ex_lines))):
    assert body.count(key)==1,key
    body=body.replace(key,val)
out=body.rstrip('\n')+'\n\n```claims\n'+'\n'.join(claims)+'\n```\n'
open('PACKET_PLANTED_SIGNAL_r2.md','w',encoding='utf-8',newline='\n').write(out)
print('PACKET',hashlib.sha256(out.encode('utf-8')).hexdigest(),len(out.encode('utf-8')),'excerpts',len(EX))
