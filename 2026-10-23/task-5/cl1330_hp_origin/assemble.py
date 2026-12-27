"""Local static assembly only. No config generation, evaluation, tickets or installation."""
from pathlib import Path
import ast,difflib,hashlib,json
D=Path(__file__).resolve().parent
T=D.parent
A=T/'cl1294_autobot_service'
H=T/'cl1005_multi_object_autobot_dev/heldout_port'
B=T/'cl1321_keyan10/candidate'
sha=lambda b:hashlib.sha256(b).hexdigest()
def read(p):return p.read_text(encoding='utf8')
def edit(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
files={};source={}
def add(p):
 source[p.name]=p
 files[p.name]=p.read_bytes()
for k in ('cl1005_core.py','ho_child.py','ho_common.py','ho_core.py','ho_pool.py','ho_reader.py','ho_sandbox.sh','ho_tables.json','join_labels.py','make_config.py'):add(H/'code/v2'/k)
for k in ('site_entry.py','accounting_service.py'):add(A/k)
for k in ('scene.py','audit.py','provider.py'):add(H/'cl1230b_offline'/k)
for k in ('history.py','isolation.py'):add(H/'cl1230_interfaces'/k)
for p in (H/'cl1252_q6_offline/q6.py',H/'cl1264_offline/ho_evidence.py',H/'code/launch/make_release.py',T/'cl1312_keyan10/q6/ho_label.py',B/'common/gain20.py',B/'q6/tables21.py',D/'supplement30.py'):add(p)
assert sha(files['ho_label.py'])=='e59e0f3b71da56c2e79f9817cc045756817312d0a6db92d2c9e2382ca93da776'
assert sha(files['q6.py'])=='c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9'
# Apply only the literal source edits of CL1294, never invoke its output builder.
def change(rel,why,pairs):
 k=Path(rel).name
 s=read(source[k])
 for a,b in pairs:
  if k=='ho_label.py' and ('registration_attempted = False' in b or 'Same evaluation' in a):continue
  if k=='ho_label.py' and 'U.append_line(R.server_log, rec)'==a.strip():
   b="""            U.need(R.registration_attempted and R.accounting.phase=='registered', 'not registered')
            rec['binding_sha256']=R.site.binding.fingerprint()
            U.append_line(R.server_log, rec)"""
  s=edit(s,a,b)
 files[k]=s.encode()
spec=read(A/'assemble_review.py')
exec(spec[spec.index("edit('cl1260"):spec.index("for name, note in [")].split("for name,raw in")[0].split("for name in ('call_formal.sh'")[0],dict(edit=change,H=H,BASE='第二次接标签，只用于多对象分析',EXT='第二次接标签，用于多对象分析及事后单次换入场景分组分析，逐窗逐臂平均误差另签留存'))
def alter(k,a,b):files[k]=edit(files[k].decode(),a,b).encode()
def label(a,b):alter('ho_label.py',a,b)
label("""            U.need(not R.registration_attempted, 'one evaluation only')
            R.registration_attempted = True
            U.need(R.accounting.start(R.site.identity, R.session.plan, R.session.messages) is None,
                   'evaluation registration uncertain')
""",'')
label('def prepared_log(R, reader):',"""def registered_reader(R,ctor,**kwargs):
    U.need(not R.registration_attempted, 'one evaluation only')
    R.registration_attempted=True
    U.need(R.accounting.start(R.site.identity,R.session.plan,R.session.messages) is None
           and R.accounting.phase=='registered','uncertain registration')
    return ctor(**kwargs)

def prepared_log(R, reader):""")
label('reader = m.READER.LabelReader.heldout(','reader = registered_reader(R,m.READER.LabelReader.heldout,')
label("        R.at('main_scores')","        import supplement30 as extra30\n        extra30.gate(W,reg,want,differing_fields)\n        R.at('main_scores')")
label("        head = {'label':","        U.need(len(tables)==9,'complete contrasts')\n        head = {'label':")
label("        U.put_json(os.path.join(R.root, 'RESULTS_DESCRIPTIVE.json'), dict(","""        U.need(R.main_sealed and R.session.phase=='done','seal before supplement')
        extra=extra30.optional(extra30.supplement,pop,loss,reg,sealed,acts)
        U.put_json(os.path.join(R.root, 'RESULTS_DESCRIPTIVE.json'), dict(""")
label("            head, sign='gain =", "            head, **extra, sign='gain =")
label("    pre = load_prelabel(cfg, pop)","""    pre = load_prelabel(cfg, pop)
    U.need(pop.n==len(set(pop.keys))==4817 and int(np.sum(pop.repl))==4081,'support')
    for s in U.SYSTEMS:
        for k in W.KS:
            x=pre[s]['output_%d'%k]
            U.need(x.shape==(4817,30,2) and np.isfinite(x).all(),'prelabel support')""")
label("    out = {}\n    for s in U.SYSTEMS:\n        with np.load", """    out = {}
    for s in U.SYSTEMS:
        U.need('prelabel_%d.npz'%s in man['files'],'unsealed prelabel')
        with np.load""")
label('max_restarts=int(cfg[\'max_restarts\'])','max_restarts=0')
alter('make_config.py','max_restarts=3','max_restarts=0')
del files['make_config.py']
add(D/'config30.py')
label("    pop, sealed = U.population(cfg, m)","""    import config30
    U.need(cfg['a1']['seal_manifest_sha256']==config30.A1 and cfg['prelabel']['manifest_sha256']==config30.PRE,'original seals')
    pop, sealed = U.population(cfg, m)
    U.need(U.keys_sha(pop.keys)==cfg['child']['keys_sha256']==R.session.plan.order,'one sealed key order')""")
label("            results={'coverage':","            U.need(np.isin(g,[0,1,2]).all(),'coverage support')\n            results={'coverage':")
label("usage: python -B ho_label.py --mode standin|real --config CFG --config-sha SHA --root ROOT --release P --release-sha SHA --shared-line SHA","Authenticated site_entry.enter_reader only. No direct CLI.")
label("if __name__ == '__main__':\n    sys.exit(main())","if __name__ == '__main__':\n    sys.exit(3)")
alter('ho_common.py',"for dev, launch in (('cuda:0', 'gpu:0'), ('cpu', 'cpu')):", "for dev, launch in (('cuda:0', 'gpu:0'),):")
alter('ho_common.py',"LABEL_FILES = ('q6.py',","LABEL_FILES = ('config30.py','supplement30.py','gain20.py','tables21.py','q6.py',")
dif=read(B/'q6/Q6_21.diff')
purposes=[ast.literal_eval(l.split(' = ')[1]) for l in dif.splitlines() if l.startswith(('+BASE =','+EXTENDED ='))]
for i,key in enumerate(('BASE','EXTENDED')):
 line=next(l for l in files['site_entry.py'].decode().splitlines() if l.startswith(key+' ='))
 alter('site_entry.py',line,key+' = '+repr(purposes[i]))
for k,key in [('ho_reader.py','PURPOSE_HELDOUT'),('make_release.py','PURPOSE'),('scene.py','PURPOSE')]:
 line=next(l for l in files[k].decode().splitlines() if l.startswith(key+' ='))
 alter(k,line,key+' = '+repr(purposes[1]))
# A or C share one purpose. OFF requires the frozen alternative before admission.
for group in ('q6','q6_off'):
 out=D/group
 out.mkdir(exist_ok=True)
 delta=[];pins=[]
 for k,b in sorted(files.items()):
  if group=='q6_off' and k in ('scene.py','make_release.py','ho_reader.py'):b=b.replace(purposes[1].encode(),purposes[0].encode())
  if k.endswith('.py'):ast.parse(b)
  (out/k).write_bytes(b)
  pins.append(sha(b)+'\t'+k+'\n')
  if b!=source[k].read_bytes():
   delta.extend(difflib.unified_diff(read(source[k]).splitlines(True),b.decode().splitlines(True),'a/'+k,'b/'+k))
 for name,data in [('diff',delta),('tsv',pins)]:
  raw=''.join(data).encode()
  (D/(group+'.'+name)).write_bytes(raw)
  print(group,name,sha(raw))
