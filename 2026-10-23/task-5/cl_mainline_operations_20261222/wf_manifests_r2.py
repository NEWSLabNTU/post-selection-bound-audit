"""Compare only named source lists and the local static archive. Do not install it."""
from pathlib import Path
import hashlib,csv,zipfile,collections
T=Path(__file__).resolve().parents[1]
Q=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'
A=Q/'split/pc22/sources/site241/first22_r2'
B=Q/'mig142_pc_r1/site142_r3/INDEX142.sha256'
C=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/r2/PINS.tsv'
D=T/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22/REF22.tsv'
E=Q/'wf_k31_day_mt/audit22/BINDINGS.tsv'
def H(b):return hashlib.sha256(b).hexdigest()
def check(v):
    if not v:raise ValueError('binding mismatch')
def content(p):
    p=(T/p).resolve(strict=True)
    old=Path(r'D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code')
    check((T in p.parents or p in (old/'stat_inference.py',old/'synthetic_validation.py')) and p.is_file())
    return H(p.read_bytes())
def lines(p):
    print(p.name,content(p))
    return p.read_text(encoding='utf-8-sig').splitlines()
src={}
for x in lines(A/'SOURCES.tsv')[1:]:
    k,h,p=x.split('\t')
    check(content(p)==h and k not in src)
    src[k]=h
with zipfile.ZipFile(A/'COLD.zip') as z:
    pinned={k:h for h,k in (x.split('\t') for x in lines(A/'COLD.tsv'))}
    check(len(pinned)==64==len(z.namelist()) and set(z.namelist())==set(pinned))
    for k,h in pinned.items():
        check(H(z.read(k))==h)
    for k,h in src.items():check(pinned['code/'+k]==h)
    print('zip',content(A/'COLD.zip'),'members',len(pinned),'code',len(src),'writer',sum(k.startswith('writer/') for k in pinned))
    print('caller', [x.strip() for x in z.read('code/build142.py').decode().splitlines() if 'port241.' in x][:2])
sets={}
for path in [B,C,D,E]:
    ls=lines(path)
    if path==B: vals=[('142',*x.split(None,1)) for x in ls]
    else:vals=[x.split('\t') for x in ls[1:]]
    for role,h,p in vals:
        check(content(p)==h)
    report=collections.defaultdict(set)
    for role,h,p in vals:report[Path(p).name].add(h)
    sets[path]=report
    print('pinned',len(vals),dict(collections.Counter(row[0] for row in vals)))
for k in ['actions.py','bridge.py','phase.py','forward142.py','split.py','port241.py','return_bridge.py','receive.py']:
    print(k,src.get(k,'NA')[:9],*[','.join(sorted(v[:9] for v in sets[path].get(k,()))) or '-' for path in (B,C,D,E)])
print('PC manifest matches tested lists. Different versions of a named file must be read by role.')
