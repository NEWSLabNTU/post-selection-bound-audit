"""PC only. Select administration and code pins. No protected artefact or server call."""
import csv,hashlib,json,pprint
from pathlib import Path
out=Path(__file__).resolve().parent
root=out.parent
ref=root/'cl1005_multi_object_autobot_dev/heldout_port'
base=root/'cl999_heldout_protected_build_prep'
source=ref/'ref/server/cl999_ho7b_decision/code_r3'
def take(p,h):
    data=p.read_bytes()
    if hashlib.sha256(data).hexdigest()!=h:
        raise ValueError(p.name)
    return data.decode('utf-8-sig')
def table(text):
    return list(csv.DictReader(text.splitlines(),delimiter='\t'))
cfg=json.loads(take(base/'exec_glue/supp04/config/config_ho7b_real.json','8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6'))
h1=take(ref/'records/H1_READONLY.txt','461ab5454ae5dce97a88108256c3767b4a50a973ac4f43c85def8d4a4f89a336').splitlines()
keys={(r['seed'],r['input']):r['digest_or_fingerprint'] for r in table(take(root/'cl1303_keyan10_mainlines/auto/KEYS.tsv','de5d0239ee48b3d383dc93f170c7d72ee31f5066e4e950d99846b1bed5046d65'))}
index=table(take(root/'cl1306_keyan10/INDEX_CL1306.tsv','73da21de88a98a3732174a1e6f445c57290a6eda5375935febf9381376e11ee3'))
core={r['member'][5:]:r['sha256'] for r in index if r['member'].startswith('auto/core/') and r['member'].endswith('.py')}
for f,h in core.items():
    take(root/'cl1306_keyan10/auto'/f,h)
assert len(core)==13
sources=json.loads(take(ref/'code/v1/ho_tables.json','d0c2929def2eca410e4cf0e45ab15a0e912e4f2d348095f8c236e6081da0d98d'))['CODE_R3']
tools=hashlib.sha256()
for f,h in sorted(sources.items()):
    if f.startswith('cl131/') and f.endswith('.py'):
        tools.update(Path(f).name.encode()+b'\0'+bytes.fromhex(h))
needed='cl131/__init__ cl131/cache_build cl131/common cl131/ledger cl131/model_adapter cl131/native_rows cl131/semantics cl162/__init__ cl162/features_v1 cl240_core cl243_core cl244_core cl247_core cl248_core cl253_core cl259_core load_heldout actions handoff'.split()
deps={f+'.py':sources[f+'.py'] for f in needed}
for f,h in deps.items():
    take(source/f,h)
pins={}
for i,s in enumerate(('20261006','20261007','20261008')):
    entry=cfg['systems'][s]
    spec=entry['heldout_inputs']
    assert spec['tools_sha256']==tools.hexdigest()
    for k,j in [('ledger_header_sha256','HEADER.json'),('ledger_index_sha256','LEDGER.jsonl'),('checkpoint_sha256','checkpoint_sha256')]:
        assert spec[k]==keys[s,j]
    assert entry['handoff']['sha256']==keys[s,'handoff']
    assert spec['cache_header_sha256']==keys['common','cache/HEADER.json']
    assert spec['cache_windows_sha256']==keys['common','cache/WINDOWS.jsonl']
    system=h1[33+i].split()
    assert system[1]=='system_'+s+'.npz' and system[3]==keys[s,'a1.system']
    pins[int(s)]=dict(spec,fit=keys[s,'handoff'],binding=entry['binding']['sha256'],
                      config=keys[s,'config_fingerprint'],source=keys[s,'autobot_sha256'],
                      a1=system[3],a1_size=int(system[4]))
assert h1[26].split()[3]==keys['common','a1/common.npz']
with (out/'pins.py').open('x',encoding='utf8',newline='\n') as fp:
    fp.write('"""Historical references selected by derive_pc.py. No credentials."""\n')
    for k,x in [('PINS',pins),('COMMON',keys['common','a1/common.npz']),('CORE',core),('DEPS',deps)]:
        fp.write(k+' = '+pprint.pformat(x,width=120)+'\n')
print('PC historical pins verified',len(pins),'seeds',len(core),'core sources',len(deps),'legacy sources')
