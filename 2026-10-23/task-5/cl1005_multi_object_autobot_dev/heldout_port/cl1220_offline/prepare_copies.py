from pathlib import Path
import difflib,hashlib
from offline1220 import PURPOSE
root=Path('../code')
manifest=[]
patch=[]
for name in ['v2/ho_label.py','v2/ho_reader.py','launch/make_release.py','launch/ho_access_log.py','reh/check_run.py','reh/check_run_2.py']:
    path=root/name
    old=path.read_text(encoding='utf8')
    s=old
    def rep(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    if name.endswith(('ho_reader.py','make_release.py')):
        rep('第二次接标签，只用于多对象分析',PURPOSE)
    if name.endswith('ho_access_log.py'):
        rep('    what, reader, path = a[0], load(a[1]), a[2]',"""    what, reader, path = a[0], load(a[1]), a[2]
    if reader.PURPOSE_HELDOUT != %r:
        no('purpose must cover both analyses and separately authorized retention')"""%PURPOSE)
    if name.endswith('ho_label.py'):
        rep('    pre = load_prelabel(cfg, pop)',"""    import offline1220 as extension
    binding1220, provider = extension.prepare(R,pop)
    pre = load_prelabel(cfg, pop)""")
        i=s.index('        b = io.BytesIO()',s.index("R.at('main_scores')"))
        j=s.index('        R.main_sealed = True',i)
        s=s[:i]+"""        receipt = extension.retain(provider,loss,n)
        U.put_json(os.path.join(R.root,'WRITE_RECEIPT.json'),receipt)
        U.put_json(os.path.join(R.root,'MAIN_SEAL.json'),
                   {f:U.sha_file(os.path.join(R.root,f)) for f in ('RESULTS_MAIN.json','WRITE_RECEIPT.json')})
"""+s[j:]
        i=s.index("        if cfg['write_all_action_errors']")
        j=s.index("        R.at('finish')",i)
        s=s[:i]+"""        R.at('single_swap_exploratory')
        results = extension.summarize(pop,binding1220,loss,provider.stats,
                                      extension.primary_adapter(tab,m,pop))
        U.put_json(os.path.join(R.root,'SCENE_AGGREGATES.json'),results)
        info['retention_write_sha256']=receipt['write_sha256']
"""+s[j:]
        rep("out = dict(out, results=res,", """if R and R.main_sealed:
            out['retention_write_sha256'] = json.loads(open(os.path.join(a.root,'WRITE_RECEIPT.json'),encoding='utf8').read())['write_sha256']
        out = dict(out, results=res,""")
        rep("('RESULTS_MAIN.json', 'MAIN_SEAL.json', 'RESULTS_DESCRIPTIVE.json')","('RESULTS_MAIN.json', 'MAIN_SEAL.json', 'RESULTS_DESCRIPTIVE.json','SCENE_AGGREGATES.json','WRITE_RECEIPT.json')")
        rep("  E  only with the config switch: one native Top-1 error per action into a private file; a failure here changes nothing.","  E  in-memory single-swap analysis after descriptive output. All-action export disabled.")
    if name.startswith('reh/'):
        rep('WINDOW_ERRORS_MAIN\\.npz|ALL_ACTION_ERRORS\\.npz','WRITE_RECEIPT\\.json|SCENE_AGGREGATES\\.json')
        rep('all(U.sha_file(root + \'/\' + f) == d for f, d in seal.items()) and len(seal) == 2',
            "set(seal)=={'RESULTS_MAIN.json','WRITE_RECEIPT.json'} and all(U.sha_file(root + '/' + f) == d for f, d in seal.items())")
        rep('    files = sorted(os.path.relpath',"""    # Only the isolated ordinary run area is allowed. No retention path is provided.
    files = sorted(os.path.relpath""")
    compile(s,name,'exec')
    out=Path(name)
    out.parent.mkdir(exist_ok=True)
    if out.exists():
        assert out.read_bytes()==s.encode()
    else:
        with out.open('x',encoding='utf8',newline='\n') as f:f.write(s)
    patch.extend(difflib.unified_diff(old.splitlines(True),s.splitlines(True),'a/'+name,'b/'+name))
    for p in [path,out]:
        manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p))
for name in ['offline1220.py','synthetic.py','prepare_copies.py']:
    p=Path(name)
    patch.extend(difflib.unified_diff([],p.read_text(encoding='utf8').splitlines(True),'/dev/null','b/'+name))
    manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p))
for p in [root/'v2/ho_child.py',root/'v2/ho_common.py',root/'v2/ho_core.py',root/'v2/join_labels.py',root/'launch_gen2/ho_evidence.py',Path('../../../cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py')]:
    manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p))
for name,lines in [('scoped.diff',''.join(patch)),('sources.txt','\n'.join(manifest)+'\n')]:
    with open(name,'x',encoding='utf8',newline='\n') as f:f.write(lines)
