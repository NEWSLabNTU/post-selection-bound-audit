"""CL1251 static reconciliation. No study imports. Never follow a path from a host record."""
from pathlib import Path as P, PurePosixPath
import json, hashlib, ast, copy, collections, difflib, csv, io, re
Z=P(__file__).resolve().parent
Q=Z.parent
F=Q/'fit241'
A=F/'code'
B=Q/'cl1229b_offline'
C=Q/'cl1229c_synth'
D=Q/'cl1229_rehearsal'
T=Q.parents[2]
dispatch=T/'cl1251_wf_b_binding_reconciliation/DISPATCH_CL1251_WF_B_OFFLINE_BINDINGS_r2.md'
target='/home/thsxw/cl788/wf1206/'
sup='cl449/supervisor.py'
condition='INERT REVIEW. No release or access. Conditional digest, never an observed host digest.'
def check(ok,what):
    if not ok:raise ValueError(what)
def h(data):return hashlib.sha256(data).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def get(p):return json.loads(p.read_bytes())
def sha(p):return h(p.read_bytes())
def lit(p,key):
    n,=[n for n in ast.parse(p.read_bytes()).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==key]
    return ast.literal_eval(n.value)
outputs={}
def table(name,seq):
    f=io.StringIO(newline='')
    w=csv.DictWriter(f,fieldnames=list(seq[0]),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(seq)
    outputs[name]=f.getvalue().encode('utf8')
def review(name,obj):
    outputs[name]=(json.dumps(dict(disposition=condition,evidence=obj),sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def leaves(v,p=''):
    if type(v) in (list,dict):
        it=enumerate(v) if type(v)==list else sorted(v.items())
        for k,u in it:yield from leaves(u,p+'/'+str(k).replace('~','~0').replace('/','~1'))
    else:yield p,v
def compare(name,old,new,source,changed):
    x=dict(leaves(old));y=dict(leaves(new))
    check(x.keys()==y.keys() and enc(old)==source.read_bytes(),name+' original serialization')
    rows=[dict(pointer=k,prior=x[k],projected=y[k],change=enc(x[k])!=enc(y[k])) for k in x]
    delta=[t for t in rows if t['change']]
    check({r['pointer'] for r in delta}==changed,name+' allowed changes')
    raw=source.read_bytes()
    for r in delta:
        src=r['prior'].encode();dst=r['projected'].encode()
        idx=[m.start() for m in re.finditer(re.escape(src),raw)]
        check(idx and len(src)==len(dst)==64,'changed value width')
    proposed=enc(new)
    check(len(proposed)==len(raw),'byte length')
    tokens=[]
    for k in sorted({(r['prior'],r['projected']) for r in delta}):
        for m in re.finditer(k[0].encode(),raw):
            if proposed[m.start():m.end()]==k[1].encode():
                tokens.append(dict(offset=m.start(),length=64,old=k[0],proposed=k[1]))
    check(len(tokens)==len(delta),'offsets')
    oldb=bytearray(raw)
    for t in tokens:oldb[t['offset']:t['offset']+64]=t['proposed'].encode()
    check(oldb==proposed,'whole file substitution')
    item=dict(source=str(source),before=h(raw),projected=h(proposed),size_bytes=len(raw),leaf_count=len(rows),
              changed_leaves=len(delta),unchanged_leaves=len(rows)-len(delta),edits=delta,byte_spans=sorted(tokens,key=lambda v:v['offset']))
    review(name+'.review.json',dict(identity=item,field_comparison=rows))
    return item
def release_pin(seed,bh,mh):
    # Hash disjoint tokens of the frozen compact serialization. No assembled permission object, phrase or output.
    x=hashlib.sha256()
    for s in ('{"binding_sha256":"',bh,'","code_manifest_sha256":"',mh,'","phrase":"',
              'RELEASE-CL449-BLIND-FIT:',seed,':',bh,'","schema":"cl449-release-v1","system":',seed,'}\n'):
        x.update(s.encode('ascii'))
    return x.hexdigest()
check(sha(dispatch)=='a0ef328a6aef1813d22abc8450bd3080fd739779df7cc4d8461f61dfe9fd355d','dispatch')
pins={int(i):v for i,v in re.findall(r'^C(\d+) \| sha \| .* \| ([0-9a-f]{64})$',dispatch.read_text(encoding='utf8'),re.M)}
historical={8:B/'supervisor.py',9:B/'production.manifest.sha256',10:B/'impact.json',16:F/'launch241.py',17:F/'sign.json',
            18:F/'20261006.json',19:F/'20261007.json',20:F/'20261008.json',21:D/'inventory.json'}
for n,path in historical.items():check(sha(path)==pins[n],str(n))
order=lit(A/'cl449/codefiles.py','CODE_FILES')
check(len(order)==len(set(order))==43,'code count')
sign=get(F/'sign.json');newsign=copy.deepcopy(sign)
impact=get(B/'impact.json')['production']
check(list(order)==impact['order'],'order')
old={};new={};code=[];sources={}
for pos,name in enumerate(order,1):
    path=A/name
    check(path.resolve()==path and A in path.parents,'path')
    after=B/'supervisor.py' if name==sup else path
    old[name]=sha(path);new[name]=sha(after)
    sources['code/'+name]=str(after)
    code.append(dict(ordinal=pos,relative=name,old_source=str(path),prior=old[name],review_source=str(after),proposed=new[name],target=target+'code/'+name,changed=old[name]!=new[name]))
check([k for k in order if old[k]!=new[k]]==[sup],'code delta')
check(all(sign['changed'][k][1]==old[k] for k in sign['changed']),'historical origin')
check(sign['shell']==new['launch/blindfit_launch.sh'] and sign['launcher']==pins[16],'launcher shell')
check(sha(Q/'launch241.py')==pins[16] and sha(Q/'launch241.sh')==sign['shell'],'launcher provenance')
def manifest(m):return ''.join('%s  %s\n'%(m[k],k) for k in order).encode('ascii')
prev,prop=manifest(old),manifest(new)
check(prop==historical[9].read_bytes() and h(prev)==impact['manifest_before'] and h(prop)==impact['manifest_proposed'],'manifest bytes')
table('manifest_43.tsv',code)
outputs['manifest.diff']=''.join(difflib.unified_diff(prev.decode().splitlines(True),prop.decode().splitlines(True),'historical manifest','CL1251 projected manifest')).encode()
newsign['changed'][sup][1]=new[sup]
noncode=lit(A/'cl449/realbind.py','EXPECTED')
features=lit(A/'cl449/inputs.py','FEATURE_FILES_OPENED')
for field,name in [('EGO_SCORER_SHA256','ego_scorer.py'),('REFERENCE_PREDICTORS_SHA256','reference_predictors.py')]:
    check(lit(A/'frozen/cl131/cl131/scoring.py',field)==new['frozen/scorer/'+name],'scorer')
changed={'/changed/cl449~1supervisor.py/1'}
edits={};chain=[];references={}
def ref(path,seed,role,pin,after,consumers,method):
    if path in references:
        r=references[path]
        check((r['role'],r['prior'],r['proposed'])==(role,pin,after),role)
        if seed not in r['seeds']:r['seeds'].append(seed)
    else:references[path]=dict(seeds=[seed],role=role,prior=pin,proposed=after,consumers=consumers,verification=method)
for i in range(3):
    file=historical[18+i];seed=file.stem;s=int(seed)
    b=get(file);item=sign['systems'][seed]
    check(b['code']==old and sha(file)==item['binding'] and item['manifest']==h(prev),'old code')
    check(b['system']==s and b['run_root']==target+'runs/'+seed and b['mode']==b['labels']['kind']=='real','root')
    check(b['fixture'] is None and b['runtime']['device']=='cpu' and b['runtime']['threads']==4 and b['runtime']['cuda_visible_devices']=='','runtime')
    check([b[k] for k in ('publish_delay_s','publish_period_s','max_runtime_s')]==[900,900,28800],'slots')
    check(sum(row[2] for row in b['expected_fold_counts'])==2915,'windows')
    nb=copy.deepcopy(b);nb['code']=new
    check(enc({k:v for k,v in nb.items() if k!='code'})==enc(noncode[s]),'non-code identity')
    edits[seed]=compare(seed,b,nb,file,{'/code/cl449~1supervisor.py'})
    newh=edits[seed]['projected']
    check(newh==impact['binding_digest_projection'][seed]['supervisor_substitution_only'],'CL1229B')
    check(release_pin(seed,sha(file),h(prev))==item['release'],'release method')
    updated=release_pin(seed,newh,h(prop))
    newsign['systems'][seed].update(binding=newh,manifest=h(prop),release=updated)
    changed.update('/systems/'+seed+'/'+k for k in ('binding','manifest','release'))
    x=b['inputs'];lab=b['labels'];model=x['ledger_model']
    check(x['split']=='dev' and x['run_id']=='formal-s'+seed+'-v1' and model['model']=='Wayformer' and model['epoch']==150 and model['checkpoint_sha256']==x['checkpoint_sha256'],'model')
    check(x['features_files']['eval_windows.csv']==x['eval_window_list_sha256'] and x['features_dir']+'/eval_windows.csv'==x['eval_window_list'],'alias')
    check(set(features[1:])==set(x['features_files']),'features')
    check(item['unlock']==lab['unlock_sha256'] and item['plan']==sha(F/'plan.md') and lab['h5_sha256']==sign['cache']['h5_sha256'],'pins')
    for k,name,field in lit(B/'supervisor.py','INPUT_FILES'):
        path=x[k]+('/'+name if name else '')
        ref(path,seed,'bound input',x[field],x[field],'supervisor and LabelFree','reference only, require authorized source attestation and in-scope runtime check')
    for n,v in x['features_files'].items():
        ref(x['features_dir']+'/'+n,seed,'bound input' if n=='eval_windows.csv' else 'feature member',v,v,'LabelFree feature check','reference only, reconcile approved MANIFEST membership before authorized runtime check')
    ref(x['ledger_dir']+'/<members from protected index>',seed,'member set',None,None,'Ledger.read_predictions','no enumeration, obtain signed index membership evidence or defer')
    ref("identity-only:"+x['run_id']+' checkpoint (not opened by fit)',seed,'identity',x['checkpoint_sha256'],x['checkpoint_sha256'],'ledger model equality','internal equality checked, no file probe or fit dependency on weight bytes')
    for n in ['groups','h5']:
        ref(lab[n+'_path'],seed,n,lab[n+'_sha256'],lab[n+'_sha256'],'worker and RealTruth','no probe, publisher pin plus separately authorized worker verification')
    for n in ['unlock','release']:
        check(lab[n+'_path']==target+'authority/'+seed+'.'+n+'.json','authority reference')
        ref(lab[n+'_path'],seed,n,item[n],updated if n=='release' else item[n],'launcher and worker','issuer authentication and byte match pending, no credential created')
    ref(target+'authority/'+seed+'.owner.json',seed,'owner',None,None,'launcher fields and external reviewer','new authenticated decision and issuer-provided digest required')
    chain.append(dict(seed=seed,attempt='wf'+seed+'_a01',historical_binding=item['binding'],proposed_binding=newh,
                      historical_release_pin=item['release'],conditional_release_pin=updated,unlock_reference=item['unlock'],
                      registration=item['plan'],issuer_owner_digest=None,issuer_decision_digest=None,authority=False))
edits['sign']=compare('sign',sign,newsign,F/'sign.json',changed)
check(len(references)==33,'deferred')
review('binding_chain.json',dict(launcher_unchanged=pins[16],shell_unchanged=sign['shell'],historical_manifest=h(prev),proposed_manifest=h(prop),
        projections=edits,system_order=chain,decision='UNISSUED',host_verified_now=False))
review('launcher.review.json',dict(source=str(F/'launch241.py'),before=pins[16],proposed=pins[16],delta=[],source_shell=str(A/'launch/blindfit_launch.sh'),shell=sign['shell'],code_copy=False))
inv=get(D/'inventory.json')
check(inv['ordered_manifest_expected']==h(prev) and inv['ordered_manifest_observed'] is None and inv['ordered_packages_equal'],'history')
check(inv['host'][3:]==sign['python'][:2],'historical interpreter')
check([r['actual_name_version']+[r['actual']] for r in inv['rows'] if r['role']=='RECORD']==sign['packages'],'history packages')
rows=[];deferred=[];counts=collections.Counter()
sources.update({'plan.md':str(F/'plan.md'),'launch241.py':str(F/'launch241.py')})
for k in edits:sources[k+'.json']='projection: '+k+'.review.json'
check(len(sources)==49,'project')
seen=set()
for n,r in enumerate(inv['rows'],1):
    path=r['target'];kind=r['role'];state=r['state'];pin=r['expected'];nextpin=pin
    check(path not in seen,path);seen.add(path)
    source=r['source'];changed_pin=False
    if kind=='project':
        key=path[len(target):];check(path.startswith(target) and key in sources and state=='MISSING','project row')
        check(sha(F/key)==pin,'old project row')
        source=sources[key]
        if key.startswith('code/'):nextpin=new[key[5:]]
        elif key.endswith('.json'):nextpin=edits[key[:-5]]['projected']
        action='await final bytes, placement authority, exclusive creation and readback'
    elif kind=='deferred':
        z=references[path];check(z['prior']==pin,'deferred reference '+path)
        nextpin=z['proposed'];action=z['verification']
        source='binding_chain.json or C18-C20 labels/inputs, by seed'
        deferred.append(dict(row=n,target=path,**dict(z,seeds=','.join(z['seeds']))))
    elif kind=='metadata':
        check(state=='UNPINNED' and pin is None,'metadata')
        action='no independent SHA baseline, request external pin if required, do not promote historical observation'
    else:
        check(kind in ('RECORD','interpreter') and state=='MATCH' and pin==r['actual'],'runtime')
        if kind=='interpreter':check([path,inv['host'][4],pin]==sign['python'],'exe')
        action='historical match, reverify identity under new authority'
    changed_pin=pin!=nextpin
    counts[kind]+=1
    rows.append(dict(row=n,role=kind,target=path,source_before=r['source'],historical_pin=pin,historical_actual=r['actual'],
                     historical_state=state,source_proposed=source,proposed_pin=nextpin,changed_pin=changed_pin,
                     current_observation='NOT PROBED',postplacement='PENDING' if kind=='project' else 'N/A',disposition=action))
check(len(rows)==415 and len(deferred)==33 and len(seen)==415,'row count')
table('host_415.tsv',rows)
table('placement_49.tsv',[r for r in rows if r['role']=='project'])
table('deferred_33.tsv',deferred)
lookup={r['target']:r for r in rows}
for r in get(C/'deployment.json')['dependencies']:
    check(lookup[r['target']]['historical_actual']==r['pre']==r['before_run'],'CL1229C runtime')
check(len(get(C/'deployment.json')['dependencies'])==167,'runtime count')
explicit=[r['target'] for r in rows if r['changed_pin']]
review('inventory_summary.json',dict(source=str(historical[21]),inventory_sha=pins[21],host=inv['host'],original_totals=inv['counts'],
    roles=counts,conditional_pin_changes=explicit,restricted_by_type=collections.Counter(v['role'] for v in deferred),
    current_checks=0,admission=False))
for k,path in historical.items():check(sha(path)==pins[k],'original preserved')
for name,data in outputs.items():
    with (Z/name).open('xb') as f:f.write(data)
    check(sha(Z/name)==h(data),name)
    print(name,h(data))
print('roles',counts,'conditional changes',len(explicit))
print('fields',[(k,v['leaf_count'],v['changed_leaves']) for k,v in edits.items()])
print('sign projection',edits['sign']['projected'])
for r in chain:print(r['seed'],r['proposed_binding'],r['conditional_release_pin'])
