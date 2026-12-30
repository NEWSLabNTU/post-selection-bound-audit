from pathlib import Path
import sys,json,re,hashlib
D=Path(__file__).resolve().parent
R=D/'records'
T=D.parents[4]
P=T/'cl1329_keyan11/primary_29a'
I=P/'p12_29h/link_h/29i'
O=T/'cl_mainline_coord_resume_20261226/takeover'
owner=O/'DISPATCH_PRIMARY_29N.md'
receipt=O/'CLAIMS_DISPATCH_PRIMARY_29N.txt'
src=T/'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
hits=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|remove-item|clear-content|del|erase|move|move-item|mv|kill|taskkill|stop-process|ssh|scp|rsync|sudo|chown|chmod|unlink|rmtree|truncate|set-content|add-content|out-file|new-item|start-process|copy-item|push|tee-object)(?![\w.-])|writealltext|>>?')
def check(tag,x,y):
    print(tag,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(tag)
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def inspect(tag,cmd):
    print(tag,'matches',hits.findall(cmd),'paths/tokens',re.findall(r'(?i)[\w.$/\\-]+\.(?:ps1|py|jsonl|md|txt|json|tsv)\b|\$pins\[[^\]]+\]',cmd))
check('audit_n.py',digest(D/'audit_n.py'),sys.argv[1])
seq=0
inputs=[('commands1.jsonl','ab0d4f65d70794e12013a6a6320c27da5941097630f4cfff28a6ba320bfee71e'),
 ('commands12.jsonl','936e72d043230503344f3244952421a736b73e0549d2121eee36fdb649b352d4'),
 ('commands18.jsonl','2dbf96612f7da804f05698f4bf8e93ad511e8c65d10135c0c932746a7cc2e14d')]
for name,h in inputs:
    check(name,digest(R/name),h)
    for row in (R/name).read_text(encoding='utf8').splitlines():
        item=json.loads(row)
        seq+=1
        check('command',(item['ordinal'],item['exit']),(seq,0))
        inspect(seq,item['cmd'])
check('coverage',seq,22)
for name in ['zero.ps1','run.ps1','build_n.py','reader_n.py','preflight_n.py','admin_only.py','verify_n.py','reference_n.py']:
    inspect(name,(D/name).read_text(encoding='utf8'))
print('Not covered: aliases, module loads and packaging after command 22. See register.')
check('audit_n.py after',digest(D/'audit_n.py'),sys.argv[1])
paths=[owner,receipt,D/'zero.ps1',R/'zero.txt',D/'REQUEST_NDP_29N.md',D/'PORT_N.md',
       D/'build_n.py',R/'build.txt',D/'reference_n.py',D/'preflight_n.py',D/'admin_only.py',D/'reader_n.py',
       D/'NOTES_N.md',D/'PLAN.md',D/'verify_n.py',D/'run.ps1',R/'first.txt',R/'run.txt',D/'audit_n.py',
       *[R/name for name,h in inputs],src/'parent30.py',src/'receipt_args.py']
for i,path in enumerate(paths,201):
    print('C%d | sha | T5\\%s | %s'%(i,path.relative_to(T),digest(path)))
for file,ids in [(owner,'13|27|1800|3875|4038|5556|5650|5651|5756|5800'),
                 (D.parent/'HANDOFF_NDP_P12_29M.md','105|116|117|118|119|121|122')]:
    for line in file.read_text(encoding='utf-8-sig').splitlines():
        if re.match(r'^C('+ids+r') \|',line):print(line)
