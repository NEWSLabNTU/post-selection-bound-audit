"""PC assembly. No connection, grant or live issue."""
import re,hashlib,json,sys
from pathlib import Path
D=Path(__file__).resolve().parent
E=D.parents[1]
T=E.parents[1]
L=D.parent/'k7_localization_pc01'
C=T/'cl1330_keyan10/mt/nuplan07_case'
R=E/'eval_4090_118_20261212'
issue='MT07NU118_20261222_A01'
def h(raw):return hashlib.sha256(raw).hexdigest()
def read(p,want):
    b=p.read_bytes()
    if h(b)!=want:raise ValueError(p.name)
    return b.decode('utf8').replace('\r\n','\n')
def record(slot,pin,rc):
    txt=read(R/'records'/('mt07_'+issue+'_'+slot+'.txt'),pin)
    assert ('SSH_EXIT '+str(rc)) in txt.splitlines()
    return json.loads(txt.splitlines()[4])
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
case=json.loads(read(C/'CASE.json','963dac90cc47953f794adb5d5e970e34bd499da5daca29e4f515ace5cfa28fd9'))
orig=case['jobs']['7']
assert orig['name']=='gpu1_originals_s07' and orig['sha']=='99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda'
j=json.loads(read(D.parent/'s07/prod_r1/jobs/checks_gpu1_s07/gpu1_originals_s07.json',orig['sha']))
hd=record('S004','bd8d963a2160b3aae7eac31cc365e72ad622963c7e03a613c255a132abeaeb43',0)
cm=record('S005','767ea1a5041dd7500ac83a8d732f0e13be0b5d6eaa53e3ab27e47c38a2454bc0',1)
dg=record('DIAG_K7_01','6f5ec7117a90db0ba6ef59151d4c05d5a542d0d5e9bd872fc0182f380c399ec0',0)
assert hd['ticket']==cm['ticket'] and hd['ticket']['number']==issue and (hd['slot'],cm['slot'])==('7','K7')
head,=[x for x in hd['evidence'] if x['kind']=='HEAD' and x['name']==j['name']]
assert cm['evidence'][0]['file_sha256']==dg['sha256'] and dg['pair']=='K7' and dg['comparable'] and not dg['strict']
assert dg['windows']==j['windows_total']==2915
assert head['file_sha256']=='684f7a48b6f7d9c6c82f12ce1a9e7dc5b82c07c2fd3253f8d5f77dc57f9fe10e'
assert dg['ledger']=='a11dae0534312760ef0865e6c1039c93419697653b3307621d289b119591463d'
pins=dict(header=head['file_sha256'],projection=head['projection_sha256'],ledger=dg['ledger'],windows=dg['windows'],comparisons=dg['comparisons'])
header=dict(job_sha256=orig['sha'],scientific_ledger=False,cache_header_sha256=j['windows_jsonl_sha256'],kind='originals',
            packing='formal',batch_size=128,order=None,strict_determinism=False)
deploy=case['deploy']
model=dict(seed=20261007,checkpoint_sha256=j['checkpoint_sha256'],checkpoint_epoch=40,run_id='15404687ffde446a8234d0bc8a30dbfa',
           weights_spec_sha256=deploy['payload/WEIGHTS_07_E40.json'],formal_config_sha256=j['formal_config_sha256'],
           a1_eval_config_sha256=deploy['payload/A1_DERIVED_FROM_06_SEED07.json'])
flags=dict(mode='real',device_name=j['gpu_name'],matmul_precision='highest',deterministic_algorithms=False,cudnn_benchmark=False)
code={'ledger_4090_s07_pc.py':head['program_sha256']}
defs=dict(ROOT=j['out'],PYTHON=case['python'],MODEL=model,HEADER=header,FLAGS=flags,CODE=code,PINS=pins)
parts=[k+'='+repr(v) for k,v in defs.items()]
src={Path(p).name:read(T/p,pin) for pin,p in (line.split('  ') for line in read(L/'PRE.sha256','923a7e566358ee236dd12aa5f7fd5e71c7ffbd6672c30e587bbe044a5164b65e').splitlines()) if Path(p).name in ('ledger.py','radii.py','s0_bounds.py')}
ledger=src['ledger.py']
grid=src['radii.py']
cmp=read(E/'eval_4090_production_20261212/tools/compare_ledgers.py',cm['evidence'][0]['program_sha256'])
def section(t,a,b):return t[t.index(a):t.index(b,t.index(a))].strip()
parts.extend([section(grid,'from fractions import','def action_radii('),
              section(ledger,'QUERIES, KEPT, FRAMES =','SCHEMA ='),section(ledger,'def validate_prediction(','class Ledger:'),
              section(cmp,'KEYS =','def rows_of('),section(cmp,'def xy_gap(','def pair('),src['s0_bounds.py'],
              read(D/'audit.py','0b9c87e5efbb42f95837d050cd3fce6293e8f6f330156e6a58497fd04d38da98')])
body='\n\n'.join(parts)
script=("nvidia-smi --help >/dev/null || exit $?\nset -eu\nulimit -c 0\n"
        "# MT07NU118_20261222_A01_LOC_K7_01, only upon separate approval\n"
        +case['python']+" -IB - <<'K7_CPU_ONLY' 2>/dev/null\n"+body+"\nK7_CPU_ONLY\n").encode()
wrapper=read(R/'tools/run118.py','93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6')
deny=re.search(r'DENY = re.compile\(r"([^"]+)"\)',wrapper)[1]
assert not re.search(deny,script.decode())
with (D/'request.sh').open('xb') as f:f.write(script)
print('PC only. Assembled',len(script),'bytes',h(script),'three comparisons',len(pins['comparisons']))
