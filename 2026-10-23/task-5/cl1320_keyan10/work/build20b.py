from c20 import *
import difflib,ast
base=T/'cl1294_autobot_service'
def diff(a,b,name):
    ast.parse(b,feature_version=(3,10))
    return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='original/'+name,tofile='candidate/'+name))
def edit(a,x,y):
    assert a.count(x)==1,x
    return a.replace(x,y)
def save(name,text):
    if (work/name).exists():
        assert t(work/name)==text
        return
    with (work/name).open('x',encoding='utf8',newline='\n') as f:f.write(text)
gain=t(work/'gain20.py')
ast.parse(gain,feature_version=(3,10))
ast.parse(t(work/'arm20.py'),feature_version=(3,10))
a=t(wfpar);b=t(q(27))
ap=edit(a,"    rows=[]\n    def capture(model,members,paper):","""    from . import gain20
    split20=gain20.wf(parts,gates)
    rows=[]
    def capture(model,members,paper):""")
ap=edit(ap,'comparisons,conditional,archive) is True','comparisons,conditional,archive,split20) is True')
bp=edit(b,'comparisons,conditional,archive):','comparisons,conditional,archive,split20):')
bp=edit(bp,"        # No worker,","""        passed=tuple(str(s) for s in SEEDS if gates[s]['pass'])
        need(tuple(split20)==passed)
        for cell in split20.values():
            if cell is None:continue
            need(type(cell)==dict and set(cell)=={'h_S','h_N','p','q'})
            need(all(type(x)==float and math.isfinite(x) and x>=0 for x in cell.values()))
        # No worker,""")
bp=edit(bp,'archive=archive))','archive=archive,gain20_mm=split20))')
save('WF.diff',diff(a,ap,'wf16/parent.py')+diff(b,bp,'wf16/output.py'))
for name,content in [('parent.py',ap),('output.py',bp)]: save(name,content)
S=[]
for l in t(q(43)).splitlines():
    digest,target,p=l.split('\t')
    assert h(T/p)==digest
    if target in ('wf16/parent.py','wf16/output.py'):
        f=work/target.split('/')[-1]
        p=f.relative_to(T).as_posix()
        digest=h(f)
    S.append('\t'.join([digest,target,p]))
S.append('\t'.join([h(work/'gain20.py'),'wf16/gain20.py',(work/'gain20.py').relative_to(T).as_posix()]))
save('WF_LAYOUT.tsv','\n'.join(S)+'\n')
# Apply the exact audited historical edits to isolated strings. No target is imported.
def prior(rel):
    a=t(ho.parents[1]/rel)
    src=t(base/'ENTRY_CL1294.diff').split('--- existing/'+rel+'\n')[1].split('\n--- ')[0]
    for piece in re.split(r'(?m)^@@ [^\n]+\n',src)[1:]:
        p=piece.splitlines()
        pre='\n'.join(x[1:] for x in p if x.startswith((' ','-')))
        post='\n'.join(x[1:] for x in p if x.startswith((' ','+')))
        a=edit(a,pre,post)
    return a
label=prior('cl1260_main/ho_label.py')
for phrase in ('registration_attempted = True','R.accounting.start(','R.accounting.link_reader(','MAIN_SEAL.json'):
    assert phrase in label
assert label.count('R.accounting.start(')==1
off="第二次接标签，用于多对象分析，逐窗逐臂平均误差另签留存"
ext=t(q(21)).split("PURPOSE = '")[1].split("'")[0]
tail="及单次替换相对C-med和N6的正负部与逐窗事后二选一总体描述"
def purpose(v):return v.replace('，逐窗',tail+'，逐窗',1)
old="第二次接标签，只用于多对象分析"
new=edit(label,"        U.put_json(os.path.join(R.root, 'RESULTS_DESCRIPTIVE.json'), dict(","""        import gain20
        U.need(R.main_sealed and R.session.phase=='done', 'no early statistics')
        split20=gain20.heldout(pop,loss,reg)
        U.put_json(os.path.join(R.root, 'RESULTS_DESCRIPTIVE.json'), dict(
            gain20_mm=split20, gain20_scope='all windows, S(F0), X=C-med minus S loss, Y=C-med minus N6 loss',""")
new=edit(new,"            head, sign='gain = error(S0)", "            sign='gain = error(S0)")
new=edit(new,'            gain20_mm=split20,','            head, gain20_mm=split20,')
common=prior('code/v2/ho_common.py')
site=t(base/'site_entry.py')
stage=diff(label,new,'ho_label.py')+diff(common,edit(common,"LABEL_FILES = ('q6.py',","LABEL_FILES = ('gain20.py','q6.py',"),'ho_common.py')
stage+=diff(site,edit(edit(site,old,purpose(off)),ext,purpose(ext)),'site_entry.py')
save('Q6.diff',stage)
for mode,scope in [('OFF',off),('AC',ext)]:
    changes=''
    for f in [ho/'ho_reader.py',ho.parent/'launch/make_release.py',q(21)]:
        before=t(f)
        changes+=diff(before,edit(before,ext if f==q(21) else old,purpose(scope)),f.name)
    save('Q6_'+mode+'.diff',changes)
save('SUPPLEMENT.sha256',''.join(h(f)+'  '+f.name+'\n' for f in sorted(work.iterdir()) if f.name!='SUPPLEMENT.sha256'))
print(t(work/'SUPPLEMENT.sha256'))
