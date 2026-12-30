from pathlib import Path
import sys,json,re,hashlib
D=Path(__file__).resolve().parent
R=D/'records'
T=D.parents[3]
P=T/'cl1329_keyan11/primary_29a'
I=P/'p12_29h/link_h/29i'
O=T/'cl_mainline_coord_resume_20261226/takeover'
owner=O/'P12_NDP_DENSE_ADAPTERS_29M.md'
receipt=O/'CLAIMS_P12_NDP_DENSE_ADAPTERS_29M.txt'
src=T/'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
hits=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|>>?')
def check(tag,x,y):
    print(tag,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(tag)
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def inspect(tag,cmd):
    print(tag,'matches',hits.findall(cmd),'paths/tokens',re.findall(r'(?i)[\w.$/\\-]+\.(?:ps1|py|jsonl|md|txt|json|tsv)\b|\$pins\[[^\]]+\]',cmd))
check('audit_m.py',digest(D/'audit_m.py'),sys.argv[1])
seq=0
inputs=[('commands1.jsonl','94dc62fbcf2df8757ca3045d96d19dc6922ff0b8a896ec86065744f3f86cca8c'),
        ('commands14.jsonl','d45d0fd504d9055a8cd2c6244e32b2c2eaabdc882a4f7189c28dcedf96e31856'),
        ('commands23.jsonl','2229c8160060d5a910500c2137abc3f6d0633dbaf93f7222f38dc956fd7f7f63')]
for name,h in inputs:
    check(name,digest(R/name),h)
    for row in (R/name).read_text(encoding='utf8').splitlines():
        item=json.loads(row)
        seq+=1
        check('command',(item['ordinal'],item['exit']),(seq,0))
        inspect(seq,item['cmd'])
check('coverage',seq,27)
for name in ['step0.ps1','run.ps1','ndp_m.py','verify_m.py']:
    inspect(name,(D/name).read_text(encoding='utf8'))
print('Not covered: aliases, module loads and packaging after command 27. See register.')
check('audit_m.py after',digest(D/'audit_m.py'),sys.argv[1])
paths=[owner,receipt,D/'step0.ps1',R/'step0.txt',D/'ndp_m.py',D/'DESIGN.md',D/'PLAN.md',D/'verify_m.py',
       D/'run.ps1',R/'run.txt',R/'first.txt',D/'audit_m.py',*[R/name for name,h in inputs],
       src/'main.py',src/'primitives.py',src/'r9_input.py',T/'cl1329_keyan11/deep_1225/deep_02.py',
       P/'p12_bridge.py',P/'p12_29h/intake_h.py',I/'worlds_i.py',I.parent/'common_link.py',I/'29j/packet_j.py',
       P/'p12_29h/r4/entry_h.py',P/'shared/shared_target.py']
for i,path in enumerate(paths,101):
    print('C%d | sha | T5\\%s | %s'%(i,path.relative_to(T),digest(path)))
for line in owner.read_text(encoding='utf-8-sig').splitlines():
    if re.match(r'^C(13|27|1800|3840|3867|3869|3875|4038|4463|4513|4576|5012|5360) \|',line):
        print(line)
