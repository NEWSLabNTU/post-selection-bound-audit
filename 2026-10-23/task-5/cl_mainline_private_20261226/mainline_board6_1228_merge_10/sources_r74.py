from pathlib import Path
from hashlib import sha256
import json
p=Path(__file__).resolve().parent
root=p.parents[1]
def check(name,actual,expected):
    print(name, 'observed',actual,'expected',expected)
    if actual!=expected:
        raise ValueError(name)
md=p/'MAINLINE_BOARD_6_20261228_r7_3.md'
receipt=md.with_name('CLAIMS_'+md.stem+'.txt')
known='58a1d64304b4934c7222e385307ca2eaffabeccc2fb2ae12d6f63181938155c6'
r=receipt.read_text('utf-8-sig').splitlines()
check("parent receipt",r[-1],'RESULT: PASS')
check("receipt source",r[1].split()[-1],known)
data=md.read_bytes()
check('parent text identity',sha256(data).hexdigest(),known)
lines=data.decode('utf-8').splitlines(keepends=True)
print('Parent §4.5, only two local targets',lines[419].strip(),lines[424].strip(),sep='\n')
defs=root/r'cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
report=root/r'cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json'
theory=root/r'cl_mainline_second_use_20261226\MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md'
for item in [defs,report,theory]:
    print("premise",item.name,"SHA",sha256(item.read_bytes()).hexdigest())
for item,ordinals in [(defs,[67,76,82,98,108,138]),(report,[22,23,24,93,95,103,124,126,1262]),(theory,[26,28,33])]:
    a=item.read_text('utf-8-sig').splitlines()
    for n in ordinals:print(item.name,n,a[n-1])
q=json.loads(report.read_text('utf-8-sig'),parse_float=str)['site']
print('top-1 L field site.mean.variants.top1.L',q['mean']['variants']['top1']['L'])
print('minADE6 L field site.mean.primary.L',q['mean']['primary']['L'])
print('interval fields',list(q['intervals']))
print('names within site',list(q))
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
if source.is_file():
    with source.open('rb') as f:
        for n,b in enumerate(f,1):
            if n<=33014 or b'user' not in b:continue
            evt=json.loads(b).get('payload',{})
            if evt.get('type')!='user_message':continue
            message=evt.get('message','')
            if '只需再改第 4.5 节的两句话' in message:
                print('Owner quotation provenance, current thread only, line',n)
                for line in message.splitlines():
                    if '三颗分别是' in line: print('Owner supplied per-seed display values:',line)
print('Only existing summary fields and text inspected. No raw or new scores.')
