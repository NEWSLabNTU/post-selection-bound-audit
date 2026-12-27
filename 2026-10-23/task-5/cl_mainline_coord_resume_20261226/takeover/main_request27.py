"""Static, no execution of request, no private files."""
import hashlib,sys,ast,re,json
from pathlib import Path
d={"C92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"C116":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\joint41.py","0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92"],"C301":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt","8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"],"C326":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\mtr_sink40.py","711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b"],"C342":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_extra42.py","9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0"],"C504":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\held27.py","c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575"],"C913":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\mtr_parent29.py","d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4"],"C914":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\dual.py","0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"],"C915":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\joint.py","88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14"],"C916":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\store41.py","a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669"],"C917":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"C918":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py","95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1"],"C920":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C952":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\request_held.sh","72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3"],"C953":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\projection_sign\\womdr\\projection_sign_joint.py","fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2"],"C954":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\endpoint40.py","9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73"],"C955":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\executed29.py","c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278"],"C956":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\paper29.py","743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba"]}
def pin(b):return hashlib.sha256(b).hexdigest()
def check(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise ValueError(k)
def me():check('sha',pin(Path(__file__).read_bytes()),sys.argv[1])
me()
src={}
for k,(f,h) in d.items():
    b=Path(f).read_bytes()
    check(k+':'+f,pin(b),h)
    src[k]=b.decode('utf-8')
rel=json.loads(src['C92'])
for k,(f,h) in d.items():
    if '\\code\\' in f:
        check(k+' release program',rel['code'][f.split('\\code\\')[-1].replace('\\','/')],h)
sh=src['C952']
check('header',sh.splitlines()[:4],['nvidia-smi --help >/dev/null 2>&1 || exit 70','set -eu',"export CUDA_VISIBLE_DEVICES=''","/usr/bin/python3 -IBS - <<'MTR_ONLY'"])
check('end',sh.splitlines()[-1],'MTR_ONLY')
tree=ast.parse('\n'.join(sh.splitlines()[4:-1]))
def literals(k):return ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==k))
check('grant',literals('RELEASE'),d['C92'][1])
check('root',literals('ROOT'),rel['root'])
check('seeds',literals('SEEDS'),rel['seeds'])
check('controls',literals('CONTROL'),{k:pin(json.dumps(rel[k],sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')) for k in ('disclosures','order_control')})
check('joint',next(x for x in src['C301'].splitlines() if x.startswith('step joint_01 ended ')),'step joint_01 ended '+literals('END')+' rc 0 after 50.1 s, peak 1123 MB')
real=next(n for n in ast.parse(src['C914']).body if isinstance(n,ast.Assign) and n.targets[0].id=='COLUMNS')
check('columns',literals('COLS'),ast.literal_eval(real.value))
check('ORDER',next([a.id for a in n.value.elts] for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='ORDER'),['EXIT','STEP','RECORD','MAIN'])
check('distinct access',sorted(n.args[0].id for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='get'),['EXIT','MAIN','RECORD','STEP'])
check('descriptors',[ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='os.open'],['os.open(str(p), os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)'])
check('imports',sorted(a.name for n in ast.walk(tree) if isinstance(n,ast.Import) for a in n.names),sorted('os sys stat re json math hashlib datetime pwd'.split()))
check('from',[(n.module,[a.name for a in n.names]) for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)],[('pathlib',['Path'])])
check('output keys', [sorted(ast.literal_eval(k) for k in n.args[0].keys) for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='compact' and isinstance(n.args[0],ast.Dict)],[['held','main']])
me()
