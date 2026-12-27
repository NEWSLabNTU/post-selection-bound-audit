from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
import importlib.util, shutil
refs=json.loads("{\"C92\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\run1_1226_pc\\\\RELEASE.json\",\"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9\"],\"C920\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\joint41.py\"],\"C921\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\parent41.py\"],\"C922\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\mtr_parent29.py\"],\"C923\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\check_extra42.py\"],\"C924\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\common41.py\"],\"C925\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\mtr_sink40.py\"],\"C926\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\check_records42.py\"],\"C927\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\store41.py\"],\"C928\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\release41.py\"],\"C932\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\held27.py\"],\"C933\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\run1_1226_pc\\\\carrier26_r2.py\"],\"C904\":[\"cl131_post_seed2_tools\\\\phase_b\\\\ssh_log.py\",\"a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2\"],\"C934\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\run1_1226_pc\\\\look_all0.sh\",\"c24fc70fee5df3ed1fbaf8bab78809cbc94ddf906b7868b979d29b7a514adc59\"],\"C935\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\dual.py\"],\"C936\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\joint.py\"],\"C938\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\executed29.py\"]}")
p,d=refs['C92']
b=(root/p).read_bytes()
ck('release',sha(b),d)
rel=json.loads(b)
for k in ('host','uid','run','root','seeds','attempt'):
    say(k,rel[k])
for k in ('order_control','disclosures'):
    say('PIN',k,sha(json.dumps(rel[k],sort_keys=True,separators=(',',':'),allow_nan=False).encode()))
for k,v in sorted(refs.items()):
    path=root/v[0]
    data=path.read_bytes()
    pin=sha(data)
    if len(v)>1:ck(k,pin,v[1])
    elif 'first_read_two_kept' in v[0]:
        key=path.relative_to(mt/'first_read_two_kept/code').as_posix()
        ck(k,pin,rel['code'][key])
    say('PIN',k,pin)
for x in ['cryptography','Crypto','win32security']:
    say('module',x,importlib.util.find_spec(x) is not None)
for x in ['pwsh','openssl']:say('exe',x,shutil.which(x))
say('python',sys.version)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
