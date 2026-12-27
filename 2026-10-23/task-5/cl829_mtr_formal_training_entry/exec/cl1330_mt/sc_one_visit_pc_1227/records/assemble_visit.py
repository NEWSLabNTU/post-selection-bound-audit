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
refs={"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1610":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt","8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"],"1620":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_admin.py","fd0596c14af5c859d0b1add04f222df6a8b68f2c83d9c0cc094c0c5db48fe42c"],"1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"1622":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\pinned_math.py","13818484865d6755cd698ceb30d3d316a54875e345fd7e53127d59120c92fa24"],"1623":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\source_cg.py","5c2e3e3900cab40e9347c0ec10cab0693a4312063465bbd57977a32fa0eb577b"],"1624":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_first.py","6806c32c5e4716c841a0f3b74959ab0f0d40dc2e1676bee1459952257e515402"],"1633":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_admin.py","db99419c68457be76f8102546ed64fca240da3bb9b87985e46ab60ce6bd3edc2"],"1636":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\borrowed.py","f5a841fe13d28e95205290b58dc42cd006c045bdfc1f30ac7ed35b91b7dc991b"],"1637":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_tail.py","129e5e0926837f970860fca8bfba20cdfdffc89327d7cc47f7e86ea802ec1005"],"1638":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\supervise.py","af3161caa81ddfad81235c1787fa3cea763f594417873f2655eff73ec03df88e"]}
def source(k):
    path,digest=refs[str(k)]
    b=(root/path).read_bytes()
    ck('input '+str(k),sha(b),digest)
    return b.decode('utf8')
def save(p,s):
    b=s.encode('utf8')
    with (home/p).open('xb') as g:g.write(b)
    ck('output '+p,sha((home/p).read_bytes()),sha(b))
    say('saved',p,len(b),sha(b))
import ast
admin=source(1620)
kernel=source(1622)+'\n'+source(1623)+'\n'+source(1624)
tail=kernel+'\n'+source(1636)+'\n'+source(1637)
interpreter=json.loads(source(1513))['interpreter']['path']
base=source(1633)
supervisor=source(1638)
modules=dict(first=kernel,tail=tail)
keys={k:sha(v.encode()) for k,v in modules.items()}
contract=sha(json.dumps([keys,sha(admin.encode()),sha(base.encode()),sha(supervisor.encode()),interpreter],
                   sort_keys=True,separators=(',',':')).encode())
head='import types\nA=types.ModuleType("original")\nexec('+repr(admin)+',A.__dict__)\n'
head+='INTERPRETER='+repr(interpreter)+'\nCONTRACT='+repr(contract)+'\nPROGRAMS='+repr(modules)+'\n'
station=head+base+'\n'+supervisor+'\n'
for name,code in [('station',station),*modules.items()]:
    ast.parse(code)
    say('parsed',name,'observed','syntax valid','expected','syntax valid')
launch="""if __name__=='__main__':
    try:status=station()
    except BaseException:status=85
    sys.exit(status)
"""
cmd="""nvidia-smi --help >/dev/null 2>&1 || exit 70
set -eu
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1
exec """+interpreter+" -IB - <<'SC_VISIT_27'\n"+station+launch+"SC_VISIT_27\n"
save('one_visit.sh',cmd)
h=source(1514)
import types
w=types.ModuleType('wrapper_offline')
w.__file__=refs['1514'][0]
exec(h,w.__dict__)
ck('unmodified wrapper deny patterns absent',w.DENY.search(cmd) is None and not w.RM.findall(cmd),True)
attest=dict(request=sha(cmd.encode()),programs=keys,contract=contract,script=refs['1514'][1],
            reference=refs['1610'][1],receiver_base=refs['1621'][1],release=refs['1513'][1])
save('contract.json',json.dumps(attest,sort_keys=True,separators=(',',':'))+'\n')

ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
