"""Build a dated evidence index or verify an existing one offline.
Only named PC records and synthetic code are read. Candidate, never an issuer.
"""
import ast, csv, hashlib, io, json, re, sys, types, zipfile
from pathlib import Path
from datetime import datetime, timedelta, timezone
D=Path(__file__).resolve().parent
A=D.parent
T=D.parents[3]
W=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'
CATALOG='cf6d847e0ac14c10b88d563ace06f4a7b73f3c3438eb4f18f0db7c070074f14a'
SOURCES=D/'SOURCES13.tsv'
SCOPE=D/'SCOPE13.md'
INDEX=D/'INDEX13.json'
NAMES=('冻结登记与推送','D2-A 和 D2-B','终拟合、参照与套用','P_diff 与声明','三模型与预锁','修订处置','历史普查、暴露和日期','留存、容量与证书范围','构建、独立核对与双机','日带及同次分析准备','顺序与交接','已知访问及未读声明')
def need(x,why='evidence mismatch'):
    if not x: raise ValueError(why)
def H(b):return hashlib.sha256(b).hexdigest()
def encode(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def key(p):return p.relative_to(T).as_posix()
def pin(p,x=None):
    need(T in p.parents and p.is_file() and p.resolve()==p and '..' not in p.parts and not p.is_symlink(),p.name)
    raw=p.read_bytes()
    need(x is None or H(raw)==x,p.name)
    return raw
def checked_module(p,files):
    m=types.ModuleType('review_'+p.stem)
    m.__file__=str(p)
    exec(compile(pin(p,files[key(p)]),str(p),'exec'),m.__dict__)
    return m
def members(raw,mode):
    if mode=='pairs':
        return [line.split('  ',1) for line in raw.decode('utf-8-sig').splitlines()]
    if mode=='pc48':
        return [(v['sha256'],v['t5_relative']) for v in csv.DictReader(io.StringIO(raw.decode()),delimiter='\t')]
    return [line.split('\t')[1:] for line in raw.decode('utf-8-sig').splitlines()[1:]]
def proof():
    rows=list(csv.DictReader(io.StringIO(pin(SOURCES,CATALOG).decode()),delimiter='\t'))
    files={v['t5_relative']:v['sha256'] for v in rows}
    need(len(rows)==len(files)==195)
    for n,x in files.items():pin(T/n,x)
    def select(s):
        n,=[p for p in files if p.endswith('/'+s)]
        return n
    def raw(s):
        n=select(s)
        return pin(T/n,files[n])
    def doc(s):return json.loads(raw(s))
    roles=checked_module(D/'roles13.py',files)
    expected=roles.cross()
    need(encode(expected)==raw('ROLES13.json'))
    for old in expected['historical_only']:
        bad=dict(expected['selected'])
        bad[old['target']]=old['old']
        try:roles.compare(bad,expected)
        except ValueError:continue
        raise ValueError('stale version accepted')
    desk=checked_module(A/'desk22.py',files)
    snap=desk.lock_rows()
    need(desk.DUMP(snap)==raw('desk22.json'))
    nested={}
    for p,form,num in [('split/bindings.tsv','pc48',48),('a13_22/BINDINGS.tsv','tsv',37),
                       ('nuplan_s3_pc22/r3/BINDINGS.sha256','pairs',26)]:
        mm=members(raw(p),form)
        need(len(mm)==num and len({n for h,n in mm})==num)
        for h,n in mm:pin(T/n,h)
        nested[select(p)]={'sha256':files[select(p)],'members':num}
    for n,row in expected['manifests'].items():
        need(files[n]==row['sha256'])
        nested[n]={'sha256':row['sha256'],'members':row['rows']}
    more={}
    for n in ['projection22.py','to_stage22.py','source13.py','a13_r2.py','host13.py','p7.py',
              's3_isolation22.py','nuplan_s3_pc22/r3/same_pass.py','after_host22.py','predictions22.py',
              'prior30.py','archive22.py','trust241.py','bootstrap241.py','dependencies24.py','PROJECT_ONLY.zip']:
        p=select(n)
        more[p]=files[p]
    for line in members(raw('a13_22/BINDINGS.tsv'),'tsv'):
        h,n=line
        if n.startswith(('cl240_placebo_truth_and_round2/','cl474_projection_sign_deletion_minade6/','cl488_projection_sign_core/')):
            more[n]=h
    ck=doc('WF241_OWN_BASE_CATALOG.json')
    fq=[(n,h) for g in ck['learned']+ck['hcv'] for n,h in g['files'].items()]
    need(len(fq)==len(dict(fq))==33 and sum(x is not None for n,x in fq)==3)
    need(len(ck['learned'])==6 and len(ck['hcv'])==3 and ck['seeds']==[s['system'] for s in snap['systems']])
    source={}
    for f,names in [('projection22.py',('SOURCE','ATTR','LIST','IDENT','DEV','ASSEMBLER','PIPE')),
                    ('source13.py',('LIST','MAP','DEV','TRAIN','EXPOSURE','ASSEMBLER')),
                    ('joint_lf/forward142.py',('PIN142',))]:
        values={v.targets[0].id:v.value for v in ast.parse(raw(f)).body if isinstance(v,ast.Assign) and isinstance(v.targets[0],ast.Name)}
        for k in names:
            node=values[k]
            val={a.arg:ast.literal_eval(a.value) for a in node.keywords} if k=='PIN142' else ast.literal_eval(node)
            need(k not in source or source[k]==val)
            source[k]=val
    source['build_receipt'],ident,sel,rec,wins=next(ast.literal_eval(v.value) for v in ast.parse(raw('reference241.py')).body if isinstance(v,ast.Assign) and isinstance(v.targets[0],ast.Name) and v.targets[0].id=='CL999C')
    recipe=doc('RECIPE.json')
    need(source['IDENT']==ident and source['LIST']==sel==recipe['selected_csv']['sha256'] and rec==243 and wins==4817)
    need(source['MAP']==H(raw('mapping22.json')) and source['SOURCE']==source['EXPOSURE'])
    need(recipe['state']=='UNBOUND' and recipe['peer']['mig_uuid']==source['PIN142']['mig_uuid'])
    need(source['ASSEMBLER']==H(raw('assemble_exposure.py')))
    source['historical_projection']={'recordings':rec,'windows':wins}
    origin=raw('6366_10.4.42.241/stdout.txt').splitlines()
    source['manifest_sha256']=re.search(rb'[0-9a-f]{64}',origin[37]).group().decode()
    source['time_grid']=recipe['anchor_grid']['sha256']
    need(source['build_receipt'].encode() in origin[59] and source['IDENT'].encode() in origin[15])
    need(source['IDENT'].encode() in raw('6281_10.4.42.243/stdout.txt').splitlines()[23])
    need(source['manifest_sha256']=='f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8')
    need(source['time_grid']=='abf3d93a7320a41f5b184f4ca9a0fd65dfada2c6473c6b21912bab5a592563ab')
    need(expected['selected']['241/code/apply_session.py']==H(raw('verify22/apply_session.py')))
    need(len(expected['historical_only'])==13)
    source['list_path']=recipe['selected_csv']['path']
    source['inputs_241']={'origin':recipe['origin'],'candidate_root':recipe['root'],'own_base':ck['root'],'members':dict(fq)}
    return rows,files,snap,expected,nested,source,more
def build(when,scope_sha):
    need(datetime.fromisoformat(when).utcoffset()==timedelta(hours=8) and when[:10]=='2026-12-22')
    need(re.fullmatch('[a-f0-9]{64}',scope_sha))
    scope=pin(SCOPE,scope_sha).decode()
    rows,files,snap,roles,nested,source,more=proof()
    parts=[]
    need(len(re.findall('^## [0-9]+[.] ',scope,re.M))==13)
    for i,name in enumerate(NAMES,1):
        section=scope.split('## '+str(i)+'. ',1)[1].split('## '+str(i+1)+'. ',1)[0]
        need(section.startswith(name+'\n'))
        paths=[v['t5_relative'] for v in rows if str(i) in v['items'].split('+')]
        need(len(paths)>0)
        entry=dict(item=i,name=name,pc_reviewed_at=when,scope_section_sha256=H(section.encode()),
                   evidence={p:files[p] for p in paths})
        entry['entry_sha256']=H(encode(entry))
        parts.append(entry)
    need(set().union(*(set(p['evidence']) for p in parts))==set(files))
    return dict(schema='WF-nuPlan-7b-item13-replacement-03',state='UNSIGNED',approved_by=None,signed_at=None,
        permit=False,truth_join=False,deploy=False,full_site_inventory=False,
        superseded_not_adopted={'issue13_r2/INDEX13.json':'e5f720facd8ae5ec68ad24eb5da7e20c1fef86efd4359cd21b3c8d3b37a7dc10',
                                'issue13_r2/SCOPE13.md':'ccdd958f4f426d03f443d4a73ea095c7a7317a330060a12c0bf3efa7fdedb055',
                                'INDEX22.json':'55fd2b090abc193a38a0383bf633f30549bb33cde4b535dd4451e1211012d21a',
                                'SCOPE22.md':'022bdba8ab9ba35e222abc1ab7ab08987f2be065b1791854f667a50ec03073a8'},
        scope_sha256=scope_sha,script_sha256=H(pin(Path(__file__).resolve())),source_table_sha256=CATALOG,
        pc_reviewed_at=when,review_time_basis='Asia/Taipei. Review receipt dates only. Neither historical locks nor owner signatures.',
        versions=snap['versions'],first_receipts=snap['systems'],source_identity=source,
        at_signing=dict(archive='ACCOUNTED_DECLARATION_ONLY',additional_bands=False,formal_only=True,
            per_window_batch=128,tail_inclusive=[1,128],certificate_build=False,certificate_score=False,
            certificate_bounds_or_outputs=False,additional_action_scalar_retention=False),
        items=parts,checked_manifests=nested,selected_role_map=roles['selected'],
        additional_scoped_files=more,nonoperative_versions=roles['historical_only'])
def main():
    cmd,digest=sys.argv[1:]
    if cmd=='--compile-unsigned':
        t=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
        b=encode(build(t,digest))
        with INDEX.open('xb') as out:need(out.write(b)==len(b))
        digest=H(b)
    else:need(cmd=='--verify')
    b=pin(INDEX,digest)
    j=json.loads(b)
    need(encode(build(j['pc_reviewed_at'],j['scope_sha256']))==b)
    print('Verified PC evidence only:',j['state'],j['pc_reviewed_at'])
    print('12 item entries, 195 direct files, 9 nested lists, 13 obsolete substitutions refused')
    print('Independent archive proof not claimed. No operational use, site action or label grant.')
    print('SCOPE13.md',j['scope_sha256'])
    print('INDEX13.json',H(b))
if __name__=='__main__':main()
