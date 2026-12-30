import hashlib,re,sys,json
from pathlib import Path
here=Path(__file__).resolve().parent
base=here.parent
t=here.parents[3]
d=t/'cl_mainline_coord_resume_20261226/takeover'
def eq(tag,obs,exp):
    print(tag,'observed',obs,'expected',exp,flush=True)
    if obs!=exp:raise SystemExit(1)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
prep=d/'PREP_CARDS_AND_NONLABEL_ID_20261227.md'
receipt=d/('CLAIMS_'+prep.stem+'.txt')
rows=receipt.read_text('utf-8-sig').splitlines()
items=[line.split(' | ') for line in prep.read_text('utf-8-sig').splitlines() if ' | sha | ' in line]
eq('PREP bound count',len(items),19)
for key,typ,name,h in items:
    path=t/name[3:]
    eq(key+' bound PASS receipt',rows.count(f'{key} sha {path} expected {h} | observed {h} | MATCH'),1)
    if path.parent in (d,d/'records') or key in ('C27','C1800','C1925'):
        eq(key+' admin',sha(path),h)
for path,h in [
    ('cl1118_dispatch_womd_label_free_inputs_three_lines/DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md','b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a'),
    ('cl1169_dispatch_ndpnet_derived_export_243_and_transfer_241/DISPATCH_CL1169_NDPNET_DERIVED_EXPORT_243_AND_TRANSFER_241.md','e76ee0ef34319a2151859083b39ed13c2a7d52ba3522d8c399a4290d711949d2'),
    (base/'cl1118_inputs/space.sh','68542a72d6fea3a20551516d237126c3f6ad379fc5408afeebf61679f6fa9501')]:
    eq(Path(path).name,sha(t/path),h)
session=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-02-30-01a26fb6-563a-7ef3-ba9b-254c24511ea7.jsonl'
role=json.loads((d/'records/role243_scope27.json').read_bytes())
eq('original thread',session.stem[-36:],role['previous']['thread'])
for n,line in enumerate(session.open(encoding='utf8'),1):
    if n>2871:break
    obj=json.loads(line)
    if obj['type']!='response_item':continue
    p=obj['payload']
    if p.get('name')=='send_message_to_thread' and p['type']=='function_call_output':
        text=p['output'].split('<input>')[-1].split('</input>')[0]
    elif p.get('role')=='user' and p['type']=='message':
        text=p['content'][0].get('text','')
    else:continue
    if n in (14,955,1287,2778,2841,2871) or re.search('撤回|撤销|接管|保管人|CARD27|BYTE27',text):
        print('own instruction',n,text[:240].replace('\n',' '))
# Inventory only: classify a local draft against script names in formal shells.
writer=base/'predict_ledger_243_ndpnet_next_progress_DRAFT.py'
raw=writer.read_bytes()
lf=raw.replace(b'\r\n',b'\n')
for n,f,row in [('06','RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh',10),('07','RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh',20),('08','RUN_NDP08_243_FORMAL_CL1017.sh',20)]:
    expected=re.search('[a-f0-9]{64}',(base/f).read_text().splitlines()[row-1]).group()
    print('seed',n,'launch L',row,'expected writer',expected,'local draft raw',hashlib.sha256(raw).hexdigest(),'raw evidence',sha(writer)==expected,'LF rendering',hashlib.sha256(lf).hexdigest(),'LF correspondence only',hashlib.sha256(lf).hexdigest()==expected)
print('Administrative checks complete. No claim of site or object eligibility.')
