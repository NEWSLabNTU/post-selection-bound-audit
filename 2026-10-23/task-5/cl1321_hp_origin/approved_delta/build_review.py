"""PC only. Emit an inert review diff and derived references, never an operational archive."""
from pathlib import Path
import ast,hashlib,json,io,zipfile,difflib,re
here=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def need(v,why):
    if not v:raise ValueError(why)
def fixed(p,h):
    x=Path(p).read_bytes()
    print('source',p,sha(x),h,flush=True)
    need(sha(x)==h,p)
    return x
def save(p,x):
    with (here/p).open('xb') as f:f.write(x)
    print('output',p,sha(x))
decision='d5e73c88931ceda0b9821fc7b35fd49b0cfce24bbc09eb7d52220c48382939dd'
fixed('cl1321_keyan10/OWNER_HP_CL1321.txt',decision)
for p,h in [
('cl1321_hp_origin/CUSTODY_CL1321.md','4370122cfd97baceb92a6b02e5483569951c15766c6e33eea36821fdde2c8f68'),
('cl1306_keyan10/auto/holder_stat.py','647a0129b1ba3c07f66759b6ec22791cd48003e320e14883b7042eb17ba9fff3'),
('cl1314_hp_origin/only_m.sh','1c5bc9fbaa1139febae4712839c567bba33b58a0b24de5124d1e048fba3e445d'),
('cl1314_hp_origin/HP-M-CL1314-a01.exit.json','4bddea4bfef7c05f218d85f6e6065c092368b984f1e9a2e3663fca541701636a'),
('cl999_heldout_protected_build_prep/SUPPLEMENT_04_CL999A.md','e8e7bce0e22ac130bdba269b140f92988b33b6210cb940c0c896e5e48d0f9dd1')]:
    fixed(p,h)
binding=json.loads(fixed('cl1319_hp_origin/binding/HOLDER_BINDING.json','b3ed5084601a5903b5169af75b07da6b3de15548efba6ca92c9f1115fb2117b5'))
orig={}
def remember(p,h):
    p=p.replace('\\','/')
    if p not in orig:orig[p]=fixed(p,h)
    need(sha(orig[p])==h,p)
    return p
roles={k:remember(v['path'],v['sha256']) for k,v in binding['modules'].items()}
p=binding['original_pins']
pins=remember(p['path'],p['sha256'])
entries=[line.split('\t') for line in orig[pins].decode('utf-8-sig').splitlines()]
for h,p in entries:remember(p,h)
guest=binding['guest']
blob='cl1312_hp_origin/code_only.zip'
manifest='cl1312_hp_origin/files.json'
with zipfile.ZipFile(io.BytesIO(orig[blob])) as z:
    files=json.loads(orig[manifest])
    need(z.read('files.json')==orig[manifest] and len(files)==51 and len(z.namelist())==52,'base')
    for p,h in files.items():
        b=z.read(p)
        need(sha(b)==h and p not in orig,p)
        orig[p]=b
def tree(m):return sha((json.dumps(sorted(m.items()),separators=(',',':'))+'\n').encode())
need(tree(files)==guest['TREE'] and sha(orig[blob])==guest['BUNDLE'] and sha(orig[manifest])==guest['MANIFEST'],'base pins')
out=orig.copy()
def change(p,a,b,n=1):
    raw=out[p]
    need(raw.count(a.encode())==n,(p,a,raw.count(a.encode())))
    out[p]=raw.replace(a.encode(),b.encode())
def ro(k,a,b,n=1):change(roles[k],a,b,n)
core='cl1306_keyan10/auto/core/interface.py'
parent='cl1307_hp_heldout/parent_r2.py'
ctl='cl1307_keyan10/hp/controller.py'
gp='cl1307_hp_heldout/pins.py'
old='cache_writers_excluded_for_lifetime'
new='member_acquisition_covered'
for p in (core,parent,ctl):change(p,old,new,2 if p==ctl else 1)
change(ctl,"    def member_acquisition_covered(self):return self.require_ref('readonly_exclusion')",
"""    def member_acquisition_covered(self):
        # Only a reference to the original operator's external, acquisition-specific evidence.
        decision = 'd5e73c88931ceda0b9821fc7b35fd49b0cfce24bbc09eb7d52220c48382939dd'
        need(self.require_ref('lifetime_decision') and self.require_ref('member_exclusion'))
        need(self.record['evidence']['lifetime_decision']==decision)
        return self.record['evidence']['member_exclusion']!=decision""")
change(gp,files[core],sha(out[core]))
bridge='hp07_fd.py'
# Use the two original mountinfo streams. Both checks precede the H counter.
change(bridge,'    table={}\n    nodes=[]','    table={}\n    origins={}\n    nodes=[]')
change(bridge,"        table[path]=(set(parts[5].split(',')),right.split()[0])",
"""        table[path]=(set(parts[5].split(',')),right.split()[0])
        origins[path]=(parts[2],parts[3])""")
change(bridge,'    ro=set(RUNTIME)|set(history(r))',
"""    # Guest path checks alone cannot validate the host side of --ro-bind.
    # Anchor on the already canonical CODE and BASE under the original home.
    # Compare the kernel filesystem device and actual root, including leaf.
    device,root=origins[CODE]
    prefix='/home' if root==CODE[len('/home'):] else ''
    need(root==CODE[len(prefix):])
    for name in (BASE,*history(r)):
        need(name.startswith('/home/thsxw/'))
        need(origins[name]==(device,name[len(prefix):]))
    ro=set(RUNTIME)|set(history(r))""")
changed=sorted(k for k in files if orig[k]!=out[k])
need(set(changed)=={core,parent,ctl,gp,bridge},'guest delta')
for k in files:
    if k.endswith('.py'):
        need(old.encode() not in out[k] and b'readonly_exclusion' not in out[k],k)
newfiles={k:sha(out[k]) for k in files}
out[manifest]=(json.dumps(newfiles,indent=1,sort_keys=True)+'\n').encode()
def bundle(src):
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,'w') as z:
        for name in sorted([*files,'files.json']):
            meta=zipfile.ZipInfo(name)
            meta.create_system=3
            meta.external_attr=0o100400<<16
            z.writestr(meta,src[manifest if name=='files.json' else name])
    return buf.getvalue()
need(bundle(orig)==orig[blob],'exact original archive recipe')
out[blob]=bundle(out)
newpins={'MANIFEST':sha(out[manifest]),'TREE':tree(newfiles),'BUNDLE':sha(out[blob]),'LINK':sha(out[bridge])}
for key,value in newpins.items():ro('o',guest[key],value)
for p in [roles['observer'],roles['pc'],'cl1312_keyan10/hp/pc_reconcile.py']:
    change(p,guest['MANIFEST'],newpins['MANIFEST'])
for k in ('o','observer'):
    ro(k,"'readonly_exclusion'","'member_exclusion','lifetime_decision'")
ro('inputs',"'readonly_exclusion','original_domain'","'member_exclusion','lifetime_decision','original_domain'")
ro('o','def binding(raw,site):',"""LIFETIME_DECISION='d5e73c88931ceda0b9821fc7b35fd49b0cfce24bbc09eb7d52220c48382939dd'  # HP07 source lifetime amendment only.
def binding(raw,site):""")
ro('o',"    need(set(r['evidence'])==EVIDENCE)","""    need(set(r['evidence'])==EVIDENCE)
    digest(LIFETIME_DECISION)
    need(r['evidence']['lifetime_decision']==LIFETIME_DECISION!=r['evidence']['member_exclusion'])""")
ro('observer','authentication and exclusive custody for the lifetime, including exit.',
   'domain isolation through exit and source coverage through verified member close.')
ro('inputs','def exclusion(items,scope):',"""def exclusion(rows,scope):
    # Only the external original holder can authenticate this actual coverage.
    # Until verified close, keep each outstanding member and every path it depends on.
    items=[r[0] for r in rows]
    need(scope['policy']=='HP07-a01/P-through-verified-member-close')
    need(scope['members']=={r[0]:r[3] for r in rows})
    need(all(type(n) is int for n in scope['members'].values()))""")
ro('inputs',"    exact_flags(scope,'covers_descendants covers_aliases through_final_close')",
"""    exact_flags(scope,'covers_descendants covers_aliases all_writable_shared_maps_excluded '
        'from_before_p includes_mount_setup includes_late_weights shared_ancestors_until_last_use '
        'through_verified_member_close all_fd_copies_closed_before_release '
        'unobserved_close_keeps_protection private_domain_through_final_close')""")
ro('inputs',"    need(record.exclusion['basis']==refs['readonly_exclusion'])",
"""    need(refs['lifetime_decision']==digest(o.LIFETIME_DECISION)!=refs['member_exclusion'])
    need(record.exclusion['basis']==refs['member_exclusion'])
    need(record.exclusion['decision']==refs['lifetime_decision'])""")
ro('inputs','exclusion([v[0] for v in pc.obligations(plan)],record.exclusion)','exclusion(pc.obligations(plan),record.exclusion)')
ro('limits18',"    phase.check_scope(assessment)","""    # Check the specific lifetime decision before idle_bytes.
    need(inputs.digest(o.LIFETIME_DECISION)==record.evidence['lifetime_decision']==assessment.decision)
    phase.check_scope(assessment)""")
ro('limits18',"['readonly_exclusion']","['member_exclusion']")
ro('limits18','inputs.exclusion([item[0] for item in pc.obligations(plan)],record.exclusion)','inputs.exclusion(pc.obligations(plan),record.exclusion)')
ro('phase','assessment.writer_guard_through_close is True',"""assessment.guard_through_verified_member_close is True)
    require(assessment.private_domain_through_final_close is True""")
ro('phase',"    require(assessment.exclusion_basis==record.evidence['readonly_exclusion'])",
"""    require(assessment.exclusion_basis==record.evidence['member_exclusion'])
    require(assessment.decision==record.evidence['lifetime_decision']==inputs.digest(o.LIFETIME_DECISION))""")
ro('phase',"        require(assessment.exclusion_basis==verified.evidence['readonly_exclusion'])",
"""        require(assessment.exclusion_basis==verified.evidence['member_exclusion'])
        require(assessment.decision==verified.evidence['lifetime_decision']==inputs.digest(o.LIFETIME_DECISION))""")
for h,p in entries:
    target=p.replace('\\','/')
    if out[target]!=orig[target]:change(pins,h,sha(out[target]))
ro('inputs',sha(orig[pins]),sha(out[pins]))
diff=[];mapping={}
for p in sorted(out):
    if out[p]==orig[p]:continue
    mapping[p]=dict(before=sha(orig[p]),review_only=sha(out[p]))
    if p==blob:continue
    if p.endswith('.py'):
        ast.parse(out[p],filename=p,feature_version=(3,10))
        need(b'readonly_exclusion' not in out[p],p)
    root='guest/' if p in files else 'T5/'
    diff+=list(difflib.unified_diff(orig[p].decode().splitlines(True),out[p].decode().splitlines(True),
               'a/'+root+p,'b/'+root+p,n=3))
need(decision.encode() in out[roles['o']] and decision.encode() in out[ctl],'amendment')
need(b'from_before_p' in out[roles['inputs']] and b'guard_through_verified_member_close' in out[roles['phase']],'scope')
need(all(sha(out[p.replace('\\','/')])==h for h,p in (r.split('\t') for r in out[pins].decode('utf-8-sig').splitlines())),'pins')
for name in files:
    if name.endswith('.py'):
        for key in changed:
            need(files[key].encode() not in out[name],('stale',name,key))
print('changed guest members',changed,'unchanged',len(files)-len(changed))
print('No release. No archive written. Only the approved lifetime amendment is pinned. No FD, reader, ledger, lease, code loading or exit logic changed.')
need(out[bridge].count(b'origins[name]==(device,name[len(prefix):])')==1,'kernel roots')
need(out[bridge].split(b'def born(p):',1)[1]==orig[bridge].split(b'def born(p):',1)[1],'FD flow')
save('lifetime.patch',''.join(diff).encode())
save('projection.json',(json.dumps(dict(state='REVIEW_ONLY_NO_SITE_EVIDENCE',base='CL1319',files=mapping,projected=newpins),indent=2)+'\n').encode())
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with src.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        z=json.loads(line)
        if z.get('ordinal',0)<4709 or z.get('type')!='response_item' or z['payload'].get('type')!='custom_tool_call':continue
        q=z['payload'].get('input','')
        print('tool',z['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
