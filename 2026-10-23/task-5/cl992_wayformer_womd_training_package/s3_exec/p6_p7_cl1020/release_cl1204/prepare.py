"""PC only. Build review inputs from approved code. No P6 or server access."""
import difflib, hashlib, json, sys
from pathlib import Path
R=Path(__file__).resolve().parent
D=R.parent
C=D/'code'
T=D.parents[2]
J=T/'cl1204_wf_womd_s08_p6_p7_supplement'
SITE=J/'SITE_S08.json'
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f: f.write(b)
    print(h(p),p)
def inputs():
    sup=J/'SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md'
    assert h(sup)=='6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5'
    for line in sup.read_text(encoding='utf8').splitlines():
        a=line.split(' | ')
        if a[0] in ('C07 C10 C11 C12 C13 C14 C15 C16 C17 C18 C19 C20 C21 C22 C23 C24 C25 C26 C27 C28 C32 C34 C43').split():
            p=T/a[2][3:]
            print(p,'observed',h(p),'expected',a[3])
            assert h(p)==a[3]
    sys.path[:0]=[str(C/'cl1162_home'),str(C/'cl1064')]
    import make_main_first as M, make_cl1058 as N, make_rearm_chain as G
    assert G.M is M and N.M is M and Path(M.__file__).parent==C/'cl1162_home'
    return M,G,dict(M.SITE,**json.loads(SITE.read_bytes()))
def checks():
    for name,source in [('check_m6','cl1038_rehearsal'),('check_z','cl1058_rehearsal'),('compare_packed','cl1063')]:
        p=C/source/(name+'.py')
        old=p.read_text(encoding='utf8')
        x=old
        if name!='compare_packed':
            x=x.replace("str(Path(__file__).resolve().parent)", "str(H / 'code/"+source+"')")
            x=x.replace("'code/cl1038'","'code/cl1162_home'").replace("code/cl1038/make_main","code/cl1162_home/make_main").replace("code/cl1058/make_later","code/cl1162_home/make_later")
            x=x.replace("side = {}" if name=='check_m6' else "side, setting = {}, {}", """sets = json.loads((H.parents[2] / 'cl1204_wf_womd_s08_p6_p7_supplement/SITE_S08.json').read_bytes())['sets']
(rec / 'site08.json').write_text(json.dumps(dict(code=str(H / 'code/p7g'), allocator=M.SITE['allocator'], sets=sets)))
"""+("side = {}" if name=='check_m6' else "side, setting = {}, {}"))
            x=x.replace("str(rec / 'site.json')","str(rec / ('site08.json' if tag=='new' else 'site.json'))")
            if name=='check_z':
                x=x.replace("bad = F.z1(new,", """# Compare exact authorized roots before mapping the 06 baseline to the approved 08 location.
root06 = M.SITE['p7'] + '/sets/'
for segment in old['segments']:
    for key in ('ledger','zero_gates','output'):
        if key in segment:
            assert segment[key].startswith(root06+'s06_')
            segment[key] = sets + '/' + segment[key][len(root06):]
bad = F.z1(new,""")
                x=x.replace("== {'seed', 'release', 'work'} and set(wa) == set(wb)", "== {'seed', 'release', 'work', 'output_root'} and set(wa) == set(wb) and wa['output_root'] == sets and wb['output_root'] == root06.rstrip('/')")
            else:
                x=x.replace("C.m6(new, old) == []","C.m6(new, old) == [] and new['reference']['segments'][0]['output']==sets+'/s08_reference_xy30' and new['actions']['segments'][0]['output']==sets+'/s08_full_actions'")
        else:
            x=x.replace('3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f','1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80').replace('0c81a4133bc560e6925c3df2d79e24f3af521b66ebc55422f0419c4895ff8cb2','ae5bf8bb7f59dc3d9dbeecee3ccb17f606af4dee99ad9a3ce8c371ab5ab19a4a')
            x=x[:x.index('WHOLE =')] + """REF = Path(__file__).resolve().parents[1] / 'independent'
WHOLE = [('step '+n,hashlib.sha256((REF/filename).read_bytes()).hexdigest()) for n,filename in [('1','step_1_pause_241.sh'),('3','step_3_resume_241.sh')]]
""" + x[x.index('\ndef sha'):]
        put(R/'checks'/p.name,x.encode())
        put(R/'checks'/(name+'.diff'),''.join(difflib.unified_diff(old.splitlines(True),x.splitlines(True),str(p),name)).encode())
if __name__=='__main__':
    M,G,s=inputs()
    checks()
    aside=s['chain_release']+'.held_for_s08'
    base='s08_main_first_'
    ref=R/'independent'
    for n,args in [('1_pause',dict(step='pause',aside=aside,after=0,exact=False)),('3_resume',dict(step='resume',aside=aside,before=s['p7']+'/'+base+'2_start'))]:
        cfg,sh=M.step(s,base+n,args,refused=[aside] if n=='1_pause' else [])
        put(ref/('step_'+n+'_241.sh'),sh)
        put(ref/('STEP_'+n.upper()+'.json'),cfg)
    for n,b in G.build('08',s,dict(G.MORE),None).items(): put(ref/n,b)
    sets='reference_xy30 full_actions zero_gates N1_a0 N1b_a0 N2_a0 N2_a1 N1_a1 N1b_a1 N1_a2 N1b_a2 N1_a3 N1b_a3'.split()
    put(R/'destinations.tsv',('path\tSEAL.json SHA256\n'+''.join(s['sets']+'/s08_'+n+'\tPENDING\n' for n in sets)).encode())
    dep=['host\tPC source\tSHA256\t241 target\tobserved\tpost-placement']
    for folder,key in [('p7','code_1'),('p7g','code_2')]:
        for p in sorted((C/folder).rglob('*.py')):
            dep.append('241\t%s\t%s\t%s/%s\tPENDING\tPENDING'%(p,h(p),s[key],p.relative_to(C/folder).as_posix()))
        dep.append('241\tM.SITE\t%s\t%s/CODE_MANIFEST.sha256\tPENDING\tPENDING'%(s[key+'_manifest'],s[key]))
    seg=json.loads((D/'release_seg1x_T22928/RELEASE_P7_S06_X.json').read_bytes())['segments'][0]
    dep.append('241\t06 reference config\t%s\t%s\tPENDING\tPENDING'%(seg['cache_sha256'],seg['cache']))
    for x in [s['chain']+'/EXIT.json',s['chain_release'],s['fit_exit'],s['p7']+'/sets/input_gates/SEAL.json',s['python'],s['sets']]:
        dep.append('241\toperational dependency\tUNVERIFIED\t'+x+'\tPENDING\tPENDING')
    put(R/'dependencies.tsv',('\n'.join(dep)+'\n').encode())
    paths=[C/'make_handover_package.py',C/'cl1038_rehearsal/check_props.py',C/'cl1058_rehearsal/check_fz.py',C/'handover/make_p7g_release.py',D/'release_handover_s06_x/CONFIG_SEED_06.json',D/'p6_s06/MANIFEST.json',D/'release_seg1x_T22928/RELEASE_P7_S06_X.json',D/'release_seg1x_T22928/WAITER_CONFIG_S06_X.json',D/'release_seg1x_T22928/switch_241.sh']
    paths+=list((R/'checks').glob('*.py'))+list(ref.iterdir())+[Path(__file__),R/'destinations.tsv',R/'dependencies.tsv']
    put(R/'inputs.json',json.dumps({str(p.relative_to(T)):h(p) for p in paths},indent=1,sort_keys=True).encode())
