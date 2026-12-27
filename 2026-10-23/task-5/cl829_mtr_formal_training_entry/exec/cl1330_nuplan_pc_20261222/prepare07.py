"""PC-only derivation from original signed-off 06 check inputs and 07 administrative receipts. No invocation of generated files."""
from pathlib import Path
import hashlib, json, re
D = Path(__file__).resolve().parent
E = D.parent
T = E.parents[1]
P = E/'eval_4090_production_20261212'
S = D/'s07'
base = '/home/thsxw/mtr_eval_118_20261212'
h = lambda data: hashlib.sha256(data).hexdigest()
pins = {}
def read(p, expected=None):
    raw = p.read_bytes()
    if expected and h(raw) != expected:
        raise ValueError(p)
    pins[str(p.relative_to(T))] = h(raw)
    return raw.decode('utf-8-sig')
def put(name, body):
    dest = S/name
    dest.parent.mkdir(exist_ok=True,parents=True)
    data = (body.rstrip('\n')+'\n').encode('utf8')
    with dest.open('xb') as f:
        f.write(data)
    return h(data)
def dump(path,obj):
    return put(path,json.dumps(obj,indent=1,sort_keys=True,ensure_ascii=False))
lines = read(T/'cl471_wayformer_training/remote/ssh142_log/3258_10.2.15.142/stdout.txt',
             'd2e74cd8c992cc1d49114da0e5a76d51d301d1fc49dfee137326f7e30fe78b04').splitlines()
armed = read(E/'mtr08_gpu1_restart_20261219/records/READ_after_arm_02.txt',
             '501a0d455e4737fbddee39ad2781d55e9e906e15b1fb9a42d6f02b6eaf9d5b4b').splitlines()
run = re.search(r'cl829-mtr-nuplan-s20261007-a0001/runs/([a-f0-9]{32})/run_end_record.json',armed[36])[1]
path = lines[110].split(' replica=')[1]
ck, receipt = re.fullmatch(r'epoch=40 step=110320 recorded_sha=([0-9a-f]{64}) receipt_sha=([0-9a-f]{64}) pair=1',lines[111]).groups()
assert run in armed[8] and path.endswith('/20261007/epoch=040-b'+run[:16]+'.ckpt.replica')
assert lines[112].strip() == 'unique_epochs=40 missing='
w = json.loads(read(E/'eval_4090_118_20261212/payload/WEIGHTS_06_E40.json'))
w.update(weights_sha256=ck,weights=path,run_id=run)
dump('payload/WEIGHTS_07_E40.json',w)
cfg = read(P/'payload/EVAL_FORMAL_118_GPU1.json','d0373c3cc703d9b4bb5bb94881fe95c037cbc3a283035169a791b483ef2745a0')
doc = json.loads(cfg)
fields = doc['fields']
for key in ('seed','data_order_seed'):
    fields[key]['value'] = 20261007
fields['required_process_env']['value']['PYTHONHASHSEED'] = '20261007'
# Retain the original formatting and seed policy. Only three identity fields differ.
cfg07 = cfg.replace('"value": 20261006','"value": 20261007').replace('"PYTHONHASHSEED": "20261006"','"PYTHONHASHSEED": "20261007"')
assert json.loads(cfg07) == doc
config_sha = put('prod_r1/payload/EVAL_07_118_GPU1.json',cfg07)
selected = ['future128','formal_off','cert_off','formal_perm','formal_batch64','future1','originals']
keep = {'gpu1_'+n+'_s06' for n in selected}
def derive(src,dst,checks):
    jobs = P/'jobs'/src
    order = []
    for line in read(jobs/'ORDER.txt').splitlines():
        orig,pin,*rest = line.split()
        if checks and orig not in keep:
            continue
        j = json.loads(read(jobs/(orig+'.json'),pin))
        for k in ('name','ctl','spool','out','release'):
            if k in j:
                j[k] = j[k].replace('_s06','_s07')
        j.update(seed=20261007,checkpoint_sha256=ck,lineage=base+'/payload/WEIGHTS_07_E40.json',
                 formal_config=base+'/prod_r1/payload/EVAL_07_118_GPU1.json',formal_config_sha256=config_sha)
        name = j['name']
        pin07 = dump(dst+'/'+name+'.json',j)
        row = name+' '+pin07
        if not checks:
            row += ' '+h(json.dumps({k:v for k,v in j.items() if k!='release'},sort_keys=True,separators=(',',':')).encode())
        order.append(row)
    assert len(order)==(7 if checks else 2)
    put(dst+'/ORDER.txt','\n'.join(order))
    if checks:
        rows = read(jobs/'PAIRS.txt').splitlines()
        put(dst+'/PAIRS.txt','\n'.join(r.replace('_s06','_s07') for r in rows if r.split()[0] in ('K5','K6a','K6b','K7')))
derive('checks_gpu1','prod_r1/jobs/checks_gpu1_s07',True)
derive('prod_s06_gpu1','unreleased/prod_s07_gpu1',False)
# Preserve exact numerical comparisons and readback parser. Exclude the earlier
# 06-only K2/K3/K4 decisions and their self-test mode, never report them as 07.
source = read(P/'tools/judge_checks.py','bfc27e866bf227bbb7048c4e1f5fb9d2d74f104de356b5ade69af2aa191ef231').splitlines()
def take(i,j):
    return '\n'.join(source[i-1:j])+'\n'
judge = '"""07 identity and K5 to K8 only. Review all >0.1 mm excursions before disposition."""\n'
judge += take(4,7)+'CK = '+repr(ck)+'\n'+take(9,10)
judge += 'NEED = '+repr(sorted(n.replace('_s06','_s07') for n in keep))+'\nNEED = set(NEED)\n'
judge += take(19,28)+take(33,37).replace('_s06','_s07')+'    return out, {}\n\n'
judge += take(43,75)+'    return 0 if ok else 1\n\nif __name__ == "__main__":\n    sys.exit(main())\n'
put('prod_r1/tools/judge07.py',judge)
for name in ['ledger_4090_r2.py','compare_ledgers.py']:
    read(P/'tools'/name)
read(E/'eval_4090_118_20261212/tools/formal_model_118.py')
read(E/'entry_r3/entry_config.py',fields['entry_code_sha256']['value']['entry_config.py'])
dump('basis.json',dict(scope='PC proposed only, no grant, no actual checkpoint hash recomputation',run=run,
     checkpoint=ck,replica_receipt=receipt,source_pins=pins))
put('SHA256SUMS','\n'.join(h(f.read_bytes())+'  '+f.relative_to(S).as_posix() for f in sorted(S.rglob('*')) if f.is_file()))
print(run,ck,receipt,config_sha,h((S/'SHA256SUMS').read_bytes()))
