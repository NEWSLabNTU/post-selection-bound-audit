"""Read back only the offline increment. Never import or run the two original entrypoints."""
from pathlib import Path
from hashlib import sha256
from types import ModuleType,SimpleNamespace
import ast
import json
import re
import sys
import zipfile
from intake_d import eq,verified,read,receipt,here,root,pins
verified(here/'build_d.py','d1a1948293eb23c8e9ddbb2bc707bc8f5c6fd7f17dc4e35100d7e304ec34ea37')
from build_d import MORE, dest, pack, manifest, original

def H(s):
    return sha256(s.encode()).hexdigest()


def load_new(name,b):
    module=ModuleType(name)
    exec(compile(b,name,'exec'),module.__dict__)
    return module


def refuses(label,fn,typ,reason):
    try:
        fn()
    except typ as e:
        eq(label,str(e),reason)
        return
    eq(label,'unexpected acceptance',reason)


def apply_checked(text,patch):
    old=text.splitlines(keepends=True)
    cursor=0
    out=[]
    for line in patch.splitlines(keepends=True):
        if line.startswith('@@'):
            target=int(re.search(r'@@ -([0-9]+)',line)[1])-1
            eq('forward hunk',target>=cursor,True)
            out.extend(old[cursor:target])
            cursor=target
        elif line.startswith((' ','-')):
            eq('hunk source L'+str(cursor+1),old[cursor]==line[1:],True)
            if line[0]==' ':out.append(old[cursor])
            cursor+=1
        elif line.startswith('+'):
            out.append(line[1:])
        else:
            eq('valid hunk',False,True)
    return ''.join(out+old[cursor:])


def scope_delta(data,src,inv):
    diff=data['observer.diff'].decode()
    eq('only two ordinary changes',re.findall(r'^--- a/(.+)$',diff,re.M),
       ['scoring_entries.py','f3_inputs.py'])
    pure=load_new('admin08',data['dev08_entry.py'])
    for i,name,fname,links in [(17,'scoring_entries.py','run',['scope','entry','options','match']),
                              (22,'f3_inputs.py','assemble',['mapping'])]:
        part=diff.split('+++ b/'+name+'\n')[1].split('--- a/')[0]
        new=apply_checked(src[i],part)
        eq('proposed LF source '+name,H(new),inv['proposed_utf8_lf'][name])
        compile(new,name,'exec')
        tree=ast.parse(new)
        f,=[v for v in tree.body if isinstance(v,ast.FunctionDef) and v.name==fname]
        eq('optional collector '+fname,f.args.kwonlyargs[-1].arg,'observe08')
        f.args.kwonlyargs.pop()
        eq('disabled by default',ast.literal_eval(f.args.kw_defaults.pop()),None)
        blocks=[v for v in f.body if isinstance(v,ast.If) and ast.unparse(v.test)=='observe08 is not None']
        eq(fname+' insertion count',len(blocks),len(links))
        for node,link in zip(blocks,links):
            if link=='scope':
                eq('08 f3 dev only',ast.unparse(node.body[0].value.args[0]),
                   "mode == 'f3' and req['split'] == 'dev'")
            elif link=='options':
                eq('forward optional observer',ast.unparse(node.body[0]),"options['observe08'] = observe08")
            else:
                call=node.body[-1].value
                eq(link+' callback',ast.unparse(call.func),'observe08.'+link)
                method=getattr(pure.Observer08,link)
                eq(link+' argument count',len(call.args),method.__code__.co_argcount-1)
            f.body.remove(node)
        eq('all original statements preserved '+name,ast.dump(tree)==ast.dump(ast.parse(src[i])),True)
    for entry in ('window_ordinals','digest','canonical','metadata_only'):
        eq(entry+' callable',callable(getattr(pure,entry)),True)
    for i,name in [(69,'canonical'),(69,'digest'),(70,'window_ordinals')]:
        def fn(raw):
            return next(n for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef) and n.name==name)
        eq(name+' actual body',ast.dump(fn(data['dev08_entry.py']))==ast.dump(fn(src[i])),True)
    code=ast.parse(data['dev08_entry.py'])
    calls={ast.unparse(n.func) for n in ast.walk(code) if isinstance(n,ast.Call)}
    eq('no load or I/O in observer',sorted(calls & {'open','eval','exec','load_window','load_sources',
       'ledger.read_predictions','open_access','gate.NR.load_scene_bytes','gate.authority_from_scene'}),[])
    eq('only standard imports',sorted(n.names[0].name for n in code.body if isinstance(n,ast.Import)),
       ['hashlib','json','re'])
    return pure


def check_archive(z,versions):
    with zipfile.ZipFile(z) as bundle:
        required=['mtr_binding.py','dev08_entry.py','observer.diff','BINDINGS_08.json']
        if bundle.namelist()!=required: return 'members'
        for name in required:
            if sha256(bundle.read(name)).hexdigest()!=versions[name]:return 'version-'+name
    return 'complete'


class MadeUpGate:
    @staticmethod
    def split_vehicle_day(day):
        return (day, 'toy')

    @staticmethod
    def identity(row):
        return row['recording_id'],row['actual_anchor_timestamp_us']


def checks(m,partial,basis):
    # Toy support is an independent test constructor. No production reference object is mutated.
    orig=basis['expected']
    context={k:orig[k] for k in ('seed','split','purpose','formal_index','checkpoint')}
    fixture=dict(expected=dict(orig,formal_count=3),C2=basis['C2'])
    compare=load_new('joint_reference',read(75)).compare
    static=basis['C2']['static_versions']
    code=dict(ordinal_code=static['cl807_forward.py'],canonical_code=static['storage.py'],
              formal_reader=static['ledger.py'],index_builder=static['index_mtr_ledger.py'])
    entry=H('toy-package')
    reg=H('toy-registration')
    marker=H('["a","z","é"]')
    exports=dict(SEED=orig['seed'],CHECKPOINT=orig['checkpoint'],FORMAL=orig['formal_index'])
    eq('three static exports',all(getattr(partial,k)==v for k,v in exports.items()),True)
    for key in ('PLAN_SHA','ROOT'):
        refuses('closed '+key,lambda:getattr(partial,key),ImportError,'08 release binding not issued: '+key)
    eq('scope pin',m.TARGET==orig,True)
    keys=['z','é','a']
    def meta(k):
        return dict(window_id=k,key=dict(recording_id=k,anchor_us=7),vehicle_day='unit')
    formal=SimpleNamespace(sha256=orig['formal_index'],windows=[meta(k) for k in keys],
         header=dict(packing='formal',cache_sha256=orig['cache_index'],
                     model=dict(seed=orig['seed'],checkpoint_sha256=orig['checkpoint'])))
    cache={k:{} for k in reversed(keys)}
    module=SimpleNamespace(**exports,PLAN_SHA=reg)
    obs=m.Observer08(package=entry,registration=reg,reference=marker,measured=code,registered_count=2)
    obs.entry(formal,module)
    obs.mapping(formal,cache)
    def verify(lane,reference,packet,want,label):
        eq(lane+' '+label,compare(fixture,lane,reference,packet),want)
    yes='administrative-match-only'
    source1=dict(context,registration=reg,package=entry)
    verify('C1',source1,obs.checks['C1'],yes,'static witness')
    verify('C1',dict(source1,package=H('other')),obs.checks['C1'],'different-package','other deployment')
    verify('C1',source1,m.observed_binding(formal,SimpleNamespace(**exports,PLAN_SHA=H('other')),entry,reg),
           'export-PLAN_SHA','registration mismatch')
    refuses('wrong dev seed',lambda:m.scope(SimpleNamespace(sha256=formal.sha256,
            header=dict(formal.header,model=dict(formal.header['model'],seed=0)))),ValueError,'seed')
    source2=dict(context,**code,formal_count=3,cache_index=orig['cache_index'])
    verify('C2',source2,obs.checks['C2'],yes,'reordered UTF8')
    verify('C2',source2,m.observed_mapping(formal,cache,H('["z","é","a"]'),code),
           'violations-normalized_digest_mismatches','unsorted origin')
    verify('C2',source2,m.observed_mapping(formal,{'z':{},'a':{}},marker,code),
           'violations-missing_cache_windows','missing one cache window')
    dup=SimpleNamespace(**dict(vars(formal),windows=[meta(x) for x in ['z','z','a']]))
    refuses('duplicate ordinal',lambda:m.observed_mapping(dup,cache,marker,code),ValueError,'repeated window identity')
    refuses('wrong reader',lambda:m.observed_mapping(formal,cache,marker,dict(code,formal_reader=H('wrong'))),
            ValueError,'different implementation')
    # Toy ordering is z then a, with the middle recording intentionally unmatched.
    win=[dict(recording_id=x,actual_anchor_timestamp_us=7,model_timestamps_sha256=H('toy'),
              vehicle_day='unit') for x in keys]
    matched={'z':'unit','a':'unit'}
    role_names=['scorer','eligibility','windows','matched','scene_manifest']
    versions={r:H('version-'+r) for r in role_names+['a1','groups','f3_inputs']}
    ordered=H('[["z",7],["a",7]]')
    req=dict(split='dev',identities_sha256=ordered,
             **{k:dict(sha256=versions[k]) for k in ('a1','groups','f3_inputs')})
    inputs=dict(files={k:('unused',versions[k]) for k in role_names},a1=ordered)
    a1=dict(identities_sha256=ordered)
    groups={'a':1,'z':2,'é':3}
    asm=dict(identities_sha256=ordered,eval_list=[{},{}])
    wid_map={('z',7):'z',('a',7):'a'}
    def preview(rows):
        return m.pre_match(formal,req,inputs,a1,groups,2,rows,matched,MadeUpGate,
                           lambda xs:json.dumps(xs,separators=(',',':'),ensure_ascii=False))
    view=preview(win)
    eq('metadata counts',[view['metadata_count'],view['unique_metadata'],view['metadata_identity_differences']],[2,2,0])
    eq('order-only reversal',preview(win[::-1])['metadata_identity_differences'],3)
    refuses('metadata duplicate',lambda:preview([win[0],win[1],win[0]]),ValueError,'empty or duplicate evaluation identities')
    obs.match(formal,req,inputs,asm,wid_map,a1,groups)
    source5=dict(context,**versions,formal_count=3,registered_count=2)
    verify('C5',source5,view,'unexpected-fields','preview barred')
    verify('C5',source5,obs.checks['C5'],yes,'two matched three groups')
    for lane in ('C1','C2','C5'):
        eq('exported fields '+lane,sorted(obs.checks[lane]),sorted(basis['comparison'][lane]['schema']['check']))
    def sample(**change):
        kw=dict(formal=formal,req=req,inputs=inputs,asm=asm,wid_map=wid_map,a1=a1,groups=groups,registered_count=2)
        return m.observed_match(**(kw|change))
    for name in role_names:
        swapped=dict(inputs,files=dict(inputs['files'],**{name:('unused',H('x'))}))
        verify('C5',source5,sample(inputs=swapped),'different-'+name,'one file '+name)
    for kw,status,label in [
        (dict(asm=dict(asm,eval_list=[{}])),'matched-support','assembled count'),
        (dict(wid_map={('z',7):'z'}),'matched-support','unique matches'),
        (dict(a1=dict(identities_sha256=H('reverse'))),'violations-identity_mismatches','A1 order'),
        (dict(inputs=dict(inputs,a1=H('other'))),'violations-a1_mismatches','input A1'),
        (dict(groups={'a':1,'z':2,'other':3}),'group-coverage','wrong group key at equal size'),
        (dict(groups=dict(groups,z=1)),'group-cardinality','shared group')]:
        verify('C5',source5,sample(**kw),status,label)
    refuses('rehearsal',lambda:sample(req=dict(req,rehearsal_list=True)),ValueError,'dev only')
    eq('source comparison object unchanged',basis==json.loads(read(81)),True)


def main():
    me,plan,ticket,version,archive=sys.argv[1:]
    verified(Path(__file__),me)
    verified(here/'PLAN_NEXT_08.md',plan)
    receipt(verified(here/'CLAIMS_PLAN_NEXT_08.txt',ticket),plan)
    src=original()
    record=json.loads(verified(manifest,version))
    verified(pack,archive)
    eq('published overlay version',record['archive'],archive)
    eq('no active release',record['production_reference'],None)
    eq('bytes in archive',check_archive(pack,record['members']),'complete')
    eq('single file on incorrect manifest',check_archive(pack,dict(record['members'],**{'dev08_entry.py':H('x')})),
       'version-dev08_entry.py')
    data={k:verified(dest/k,h) for k,h in record['members'].items()}
    inv=json.loads(data['BINDINGS_08.json'])
    eq('inert', (inv['operational'],inv['authority']), (False,None))
    eq('retained missing deployment',[inv['C1'][k] for k in ('approved_package','registration','deployed_package','ROOT')],[None]*4)
    eq('mapping and registration not issued',[inv['C2']['controlled_mapping'],inv['C2']['ordinal_reference'],
       inv['C5']['registered_count'],inv['C5']['a1'],inv['C5']['groups'],inv['C5']['f3_inputs']],[None]*6)
    eq('all named versions',inv['reviewed_source']=={Path(MORE[i][0]).name:MORE[i][1] for i in
       (17,18,19,20,21,22,66,67,68,69,70)},True)
    basis=json.loads(read(81))
    line,=[x for x in src[37].splitlines() if x.startswith('C2905 | ')]
    origin=json.JSONDecoder().raw_decode(line.split('COMPLETE ',1)[1])[0]
    eq('binding source',inv['expected']==basis['expected']==dict(seed=origin['seed'],split='dev',
       purpose='minimum_usability_gate',formal_index=origin['indices']['formal'],cache_index=origin['cache'],
       checkpoint=origin['checkpoint_sha256'],formal_count=origin['n_windows']),True)
    m=scope_delta(data,src,inv)
    checks(m,load_new('candidate',data['mtr_binding.py']),basis)
    verified(pack,archive)
    verified(manifest,version)
    verified(Path(__file__),me)
    print('DELTA AND SYNTHETIC OBSERVERS PASS')


if __name__=='__main__':
    main()
