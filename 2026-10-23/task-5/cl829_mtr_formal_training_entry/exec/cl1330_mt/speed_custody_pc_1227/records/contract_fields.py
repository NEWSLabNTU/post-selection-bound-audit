from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
doc=root/r'cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md'
claims=root/r'cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_SPEED_CUSTODIAN_20261227.txt'
dp='45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d'
cp='2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0'

d=doc.read_bytes()
ck('dispatch',sha(d),dp)
ck('claims',sha(claims.read_bytes()),cp)
refs={}
for v in d.decode('utf-8-sig').splitlines()[24:71]:
    k,role,path,h=v.split(' | ')
    if role!='sha' or not path.startswith('T5\\') or '..' in Path(path).parts or Path(path[3:]).is_absolute():raise SystemExit('unknown path')
    refs[k]=(root/path[3:],h)
def known(k):
    f,h=refs[k]
    x=f.read_bytes()
    ck(k+' '+str(f),sha(x),h)
    return x

for k,(p,h) in json.loads("{\"C918\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\parent41.py\",\"95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1\"],\"C116\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\joint41.py\",\"0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92\"],\"C216\":[\"cl1329_keyan11\\\\b2_1226\\\\pc_fallback_folds_1226\\\\fallback.py\",\"409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046\"],\"C709\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\check_join.py\",\"51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97\"]}").items():
    ck(k+' source '+p,sha((root/p).read_bytes()),h)
# Only the fields used by the administrative intake. Do not follow any asset paths.
r=json.loads(known('C92'))
for key in ('root','kind','uid','host','interpreter','run','counts','spare_root'):
    say('admin field',key,r.get(key))
say('code container',type(r.get('code')).__name__)
say('input binding shape',sorted(r['inputs']['input']),type(r['inputs']['npz_root']).__name__)
say('identifiers and code binding names only',list(r['code'])[:3] if type(r['code']) is dict else [])
ck('after',sha(src.read_bytes()),sys.argv[1])
