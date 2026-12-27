from pathlib import Path
import csv,hashlib,io,json,re,zipfile
def sha(b):return hashlib.sha256(b).hexdigest()
def read(name,expected=None):
    b=Path(name).read_bytes()
    print(sha(b),name,expected or 'local reference',flush=True)
    if expected is not None and sha(b)!=expected:raise ValueError(name)
    return b
def refs(b):
    return {i:(p,h) for i,p,h in re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([a-f0-9]{64})\r?$',b.decode('utf-8-sig'),re.M)}
def require(ok):
    if not ok:raise ValueError('static mismatch')
d='cl_mainline_next_after1320_20261217/'
doc=refs(read(d+'NEXT_KEYAN10_AFTER_CL1320.md','28662f469929ba47fc1938f5de26fb1745323492c7fb5f93879f24895b894d67'))
read(d+'CLAIMS_NEXT_KEYAN10_AFTER_CL1320.txt','dbb1bf93f1779019380db66dd0e0e777f8f1fa282263c2dfbb4ec4089396690d')
req=refs(read(*doc['C13']))
for k in ['C14','C17','C18']:read(*doc[k])
for k in ['C006','C009','C017','C018','C020']:read(*req[k])
read('cl1307_keyan10/H0_CLOSED.tsv')
binding=json.loads(read('cl1319_hp_origin/binding/HOLDER_BINDING.json','b3ed5084601a5903b5169af75b07da6b3de15548efba6ca92c9f1115fb2117b5'))
for k in ('holder_call','inputs','phase','limits18','pc','observer','o'):
    x=binding['modules'][k]
    read(x['path'],x['sha256'])
plan=list(csv.DictReader(io.StringIO(read('cl1307_keyan10/hp/PLAN.tsv',binding['plan_reference']).decode('utf-8-sig')),delimiter='\t'))
seeds=['20261006','20261007','20261008']
items=[('attributes',1),('cache',9636),('common',1)]
for s in seeds:items.extend((k+'_'+s,n) for k,n in [('ledger',4819),('a1',1),('fit',1),('combo',1)])
items.extend(('weight_'+s,1) for s in seeds)
require([(r['item'],int(r['members'])) for r in plan]==items)
require([r['phase'] for r in plan]==15*['H']+3*['pair'])
require(sum(n for k,n in items[:15])==24104)
print('Template counts only, no live state',items)
g=binding['guest']
manifest=read('cl1312_hp_origin/files.json',g['MANIFEST'])
archive=read('cl1312_hp_origin/code_only.zip',g['BUNDLE'])
names=['cl1306_keyan10/auto/core/'+k+'.py' for k in ('interface','resident','runner','bounds')]
names+=['cl1307_hp_heldout/'+k+'.py' for k in ('sources','parent_r2','weights','pins')]
names+=['cl1307_hp_combo/combo.py','cl1307_hp_combo/origin_r5.py','hp07_fd.py']
names+=['cl1307_keyan10/hp/'+k+'.py' for k in ('controller','workers','ledger','receipt')]
loc={'hp07_fd.py':'cl1307_hp_fd_r2/patches/','cl1307_keyan10/hp/workers.py':'cl1307_hp_fd/patches/',
     'cl1307_hp_heldout/sources.py':'cl1312_hp_origin/changes/','cl1307_keyan10/hp/controller.py':'cl1312_hp_origin/changes/'}
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    require(z.read('files.json')==manifest)
    for n in names:
        raw=read(loc.get(n,'')+n,json.loads(manifest)[n])
        require(z.namelist().count(n)==1 and z.read(n)==raw)
        for i,l in enumerate(raw.decode().splitlines(),1):
            if re.search('writers_excluded|readonly_exclusion|checked_view|resident[.]reserve|all_writers_excluded',l):
                print('guard',n,i,l.strip())
print('MATCH selected guest sources',len(names),'operator modules',7)
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        z=json.loads(line)
        if z.get('ordinal',0)<4517 or z.get('type')!='response_item' or z['payload'].get('type')!='custom_tool_call':continue
        q=z['payload'].get('input','')
        print('tool',z['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
