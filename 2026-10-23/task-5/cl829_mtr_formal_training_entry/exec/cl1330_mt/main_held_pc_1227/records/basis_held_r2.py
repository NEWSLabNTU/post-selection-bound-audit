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

refs=json.loads("{\"C900\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\DISPATCH_MAIN_HELD_PC_20261227.md\",\"c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7\"],\"C901\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_DISPATCH_MAIN_HELD_PC_20261227.txt\",\"77e058dbba6fa0687b614fe306a7281b7bb0b33a0cbf73813460e3d52d64c631\"],\"C902\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\MAIN_HELD_PC_CUSTODY_20261227.md\",\"53ed20a56eb4de24d92f85c5bc4c9f5d313834550df036e2f014cd8c3073ac69\"],\"C903\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_MAIN_HELD_PC_CUSTODY_20261227.txt\",\"3c1f23216cb1256f184fce0e37ea3ed5ff7b5bd0b3731370ae99249602a74e3c\"],\"C92\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\run1_1226_pc\\\\RELEASE.json\",\"c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9\"],\"C943\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\projection_sign_joint.py\",\"fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2\"],\"C945\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\projection_sign.py\",\"c223652409978cdb92478568b430623b0026fb4ac0b73663f2b7af0b46c79244\"],\"C965\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\doc_held.py\",\"47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c\"],\"C960\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\request_held.sh\",\"72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3\"],\"C961\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\receive_held.py\",\"e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6\"],\"C964\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_held.py\",\"94aa31a747f27dbfc69eec460b06c74972e14e1c67df825d345bf1a8c43126e7\"],\"C969\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\records\\\\check_held.txt\",\"959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a\"]}")
def fixed(k):
    fn,d=refs[k]
    b=(root/fn).read_bytes()
    ck(k,sha(b),d)
    return b
for a,c in [('C900','C901'),('C902','C903')]:
    ck(c+' exists',(root/refs[c][0]).is_file(),True)
    lines=fixed(c).decode('utf-8-sig').splitlines()
    ck(c+' last',lines[-1],'RESULT: PASS')
    ck(c+' binds',[x for x in lines if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+refs[a][1]])
    fixed(a)
old=(home/'HANDOFF_HELD_PC.md').read_bytes()
ck('draft',sha(old),'af1bf3505a2601e5ae6884c39506027e21e0b5a52dec9de18b7fe5012b229afd')
fail=(rec/'doc_held_HANDOFF_HELD_PC.txt').read_bytes()
ck('refusal prefix',sha(fail)[:8],'a9905813')
say('refusal SHA-256',sha(fail))
for x in fail.decode('utf8').splitlines():
    if x.startswith(('REFUSE','SUMMARY','returncode')):say(x)
ck('refusal reason',[x for x in fail.decode('utf8').splitlines() if x.startswith('REFUSE ')],['REFUSE C945 projection_sign.py has newer siblings: projection_sign_joint.py'])
code=json.loads(fixed('C92'))['code']
for k in ['C943','C945']:
    file=Path(refs[k][0])
    key='projection_sign/womdr/'+file.name
    b=fixed(k)
    ck('C92 '+key,code[key],sha(b))
    ck(k+' in draft claims',any(v.startswith(k+' | sha | ') and v.endswith(sha(b)) for v in old.decode('utf-8-sig').splitlines()),True)
    for i,v in enumerate(b.decode('utf8').splitlines(),1):
        if k=='C943' and (i==14 or v.startswith('def ') or i==131) or k=='C945' and (i==25 or v.startswith('def publish')):say(k,i,v)
for k in ('C960','C961','C964','C965','C969'):fixed(k)
for i,v in enumerate(old.decode('utf-8-sig').splitlines(),1):
    if 'SUPERSEDED-OK ' in v or '{{NOW}}' in v:say(i,v)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
