"""Build the non-deployed dev08 review tree. No site I/O and no execution of source inputs."""
from intake_o import eq,here,root,pins,verified,receipt,read
from pathlib import Path
from hashlib import sha256
import ast,difflib,json,re,sys,zipfile
MORE={
157: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\records\\origins_o.json","7cedfad66947fc3a5d3d405684fbab466a4cd4a27928aed6258373da8357f6eb"],
158: ["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],
187: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\boundary08.py","7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902"],
}
EXCLUDED={'registered_scores.py','rehearsal_faults.py','wfledger/radii.py','wfledger/scoring.py'}
folder=here/'pc08'
pack=here/'DEV08_SOFTWARE_PC.zip'
catalog=here/'SOFTWARE_08.json'
edits=here/'EDITS_08.json'
patch=here/'SOURCE_08.diff'

def H(b):
    return sha256(b).hexdigest()

def load(i):
    p,h=MORE[i]
    return verified(root/p,h)

def enc(x):
    return (json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()

def put(p,b):
    with p.open('xb') as f:f.write(b)

def contract(plan,ticket):
    verified(here/'PLAN_ASSEMBLE_O.md',plan)
    receipt(verified(here/'CLAIMS_PLAN_ASSEMBLE_O.txt',ticket),plan)

def base():
    inventory=json.loads(load(157))
    plan=load(158)
    eq('text identity',H(plan),inventory['plan_version'])
    eq('historical pair',inventory['same_text'],[True,True])
    eq('two revisions',len(inventory['sources']),2)
    sides=[]
    for parent,manifest in inventory['sources'].items():
        side={n:verified(root/parent/n,h) for n,h in manifest.items()}
        binding=ast.parse(side['mtr_binding.py'])
        v,=[item.value for item in binding.body if isinstance(item,ast.Assign) and item.targets[0].id=='PLAN_SHA']
        eq('historical text matches direct original',ast.literal_eval(v)==H(plan),True)
        sides.append(side)
    eq('same filenames',sorted(sides[0]),sorted(sides[1]))
    eq('same source except binding',[n for n in sides[0] if sides[0][n]!=sides[1][n]],['mtr_binding.py'])
    common={k:b for k,b in sides[0].items() if k!='mtr_binding.py'}
    return common,plan

def apply(text,hunks):
    lines=text.splitlines(True)
    pos=0
    out=[]
    for line in hunks.splitlines(True):
        if line.startswith('@@'):
            index=int(re.search(r'@@ -([0-9]+)',line)[1])-1
            eq('forward section',index>=pos,True)
            out.extend(lines[pos:index])
            pos=index
        else:
            if line[0] in ' -':
                eq('original line '+str(pos+1),lines[pos]==line[1:],True)
                pos+=1
            if line[0] in ' +':out.append(line[1:])
    return ''.join(out+lines[pos:])

def once(code,old,new):
    eq('unique edit at '+old.splitlines()[0][:46],code.count(old),1)
    return code.replace(old,new)

def assembly(all_src,plan):
    old={k:v for k,v in all_src.items() if k not in EXCLUDED}
    old['mtr_binding.py']=read(132)
    data=old.copy()
    diff=read(134).decode()
    target=json.loads(read(135))['proposed_utf8_lf']
    for f in ('scoring_entries.py','f3_inputs.py'):
        hunks=diff.split('+++ b/'+f+'\n',1)[1].split('--- a/',1)[0]
        data[f]=apply(old[f].decode('utf-8-sig'),hunks).encode()
        eq('29N applied in new tree '+f,H(data[f]),target[f])
    # No other seed contributes a deployment address, a real asset version or a release.
    data['mtr_binding.py']=(
       '"""Development 08. PLAN_SHA identifies text only. No location or authorization is issued."""\n'
       +''.join(old['mtr_binding.py'].decode().splitlines(True)[1:4])+
       'PLAN_SHA = '+repr(H(plan))+'\n\n'
       'def __getattr__(name):\n'
       '    if name in ("ROOT","REAL_H5","REAL_SHA"):\n'
       '        raise ImportError("08 release binding not issued: " + name)\n'
       '    raise AttributeError(name)\n').encode()
    io=old['access_io.py'].decode('utf-8-sig').splitlines(True)
    eq('original site constants', [v.split(' = ')[0] for v in io[20:22]],['REAL_H5','REAL_SHA'])
    io[18]='from mtr_binding import PLAN_SHA, SEED\n'
    io[20:22]=['','']
    io[36]+='    from mtr_binding import ROOT, REAL_H5, REAL_SHA\n'
    data['access_io.py']=''.join(io).encode()
    run=data['scoring_entries.py'].decode()
    # Retain F3 only and retain all original dev tests. Do not offer direct command-line access.
    run=run[:run.index('    labels = Labels(reader, wid_map.values())')].rstrip()+'\n'
    run=once(run,'"""CL812 CLI: two scoring entries and a no-H5 assembly rehearsal."""',
        '"""PC review candidate, dev08 F3 only. Site release bindings are absent."""')
    for line in ('import argparse','from wfledger import scoring as stage','from registered_scores import Labels, ScoreFiles'):
        run=once(run,line+'\n','')
    run=once(run,'from f3_inputs import assemble, describe_certificate, require','from f3_inputs import assemble, require')
    run=once(run,'from access_io import ROOT, inside, open_access, pinned, unlocks',
                'from access_io import inside, open_access, pinned, unlocks\nfrom boundary08 import BeforeRead')
    run=once(run,'def run(mode, req, *, observe08=None):',
        'def run(mode, req, *, prior):\n    observe08 = BeforeRead(mode, req, prior)\n    from mtr_binding import ROOT, REAL_H5, REAL_SHA')
    a=run.index("    if mode == 'a1':")
    b=run.index('    root, unlock = unlocks(req, purpose)')
    run=run[:a]+run[b:]
    run=once(run,"    elif mode=='a1':\n        inside(primary,inside(req['run_root'],ROOT))\n",'')
    call="mapping = {gate.wid_of(row): wid_map[gate.identity(row)] for row in asm['eval_list']}"
    run=once(run,'            '+call+'\n','')
    run=once(run,'    primary.mkdir()\n','    '+call+'\n    observe08.before_open(mapping, wid_map, groups)\n    primary.mkdir()\n')
    run+=('\n\ndef checked_dev08(request_path, request_sha256, *, prior):\n'
          '    from mtr_binding import ROOT, REAL_H5, REAL_SHA\n'
          '    return run("f3", json_verified(request_path, request_sha256), prior=prior)\n')
    data['scoring_entries.py']=run.encode()
    data['boundary08.py']=load(187)
    data['dev08_entry.py']=read(133)
    data['joint08.py']=read(75)
    return old,data

def changes(old,data):
    # Full reconstruction via offsets and old byte commitments. Do not print real locator literals.
    summary={}
    review=[]
    for name,b in sorted(data.items()):
        prev=old.get(name,b'')
        if prev==b:continue
        left,right=prev.splitlines(True),b.splitlines(True)
        parts=[]
        for kind,i,j,m,n in difflib.SequenceMatcher(None,left,right,autojunk=False).get_opcodes():
            if kind=='equal':continue
            parts.append(dict(start=i,end=j,removed_sha256=H(b''.join(left[i:j])),insert=b''.join(right[m:n]).decode()))
        summary[name]=dict(before=H(prev),after=H(b),edits=parts)
        def scrub(raw):
            return ['[old binding omitted, see line hash]\n' if s.startswith(('REAL_H5 =','REAL_SHA =')) else s
                    for s in raw.decode().splitlines(True)]
        review.extend(difflib.unified_diff(scrub(prev),scrub(b),'old/'+name if prev else '/dev/null','pc08/'+name,n=2))
    put(edits,enc(summary))
    put(patch,''.join(review).encode())

def dependencies(name,b):
    items=[]
    for node in ast.walk(ast.parse(b)):
        if isinstance(node,ast.Import):items.extend([x.name for x in node.names])
        if isinstance(node,ast.ImportFrom):items.append('wfledger.'+node.module if node.level else node.module)
    return sorted(set(items))

def main():
    common,plan=base()
    orig,data=assembly(common,plan)
    roles={}
    for name,b in sorted(data.items()):
        compile(b,name,'exec')
        if name=='cl807_forward.py': role='ordinal-source-only'
        elif name=='mtr_binding.py':role='dev08-only-from-29N-and-original-text'
        elif name in ('access_io.py','scoring_entries.py','f3_inputs.py'):role='dev08-adapted'
        elif name in ('boundary08.py','dev08_entry.py','joint08.py'):role='dev08-administrative'
        else:role='common-unchanged'
        roles[name]=dict(kind=role,sha256=H(b),base=H(orig[name]) if name in orig else None,
                         imports=dependencies(name,b))
    for p in (folder,pack,edits,patch,catalog):eq('exclusive '+p.name,p.exists(),False)
    folder.mkdir()
    (folder/'wfledger').mkdir()
    changes(orig,data)
    with zipfile.ZipFile(pack,'x',compression=zipfile.ZIP_STORED) as z:
        for name,b in sorted(data.items()):
            put(folder/name,b)
            info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0))
            info.create_system=3
            info.external_attr=0o100644 << 16
            z.writestr(info,b)
    info=dict(role='PC review only, 08 dev minimum_usability_gate',members=roles,archive=H(pack.read_bytes()),
              originals=MORE[157][1],registration_text=H(plan),signature_A=None,permission=None,
              approved_deployment=None,ROOT=None,REAL_H5=None,REAL_SHA=None,prior=None,
              stage_A='boundary08.file_check per lane, file_stage for combined version mapping',
              stage_B='BeforeRead in scoring_entries.run, no observation-only alternative',
              install_required=['Python compatible with original sources, Linux fcntl','numpy','h5py',
                   'cl131.common: canonical_json and check_split','cl131.scoring: H5Truth',
                   'cl149_gate with CB, NR and the registered F3 dependencies including ego scorer and eligibility'],
              AST_only='cl807_forward.py is verified and parsed by preconditions, not imported',
              omitted=sorted(EXCLUDED),edits=H(edits.read_bytes()),display_diff=H(patch.read_bytes()))
    put(catalog,enc(info))
    for p in (pack,catalog,edits,patch):print('BUILT',p.name,H(p.read_bytes()))
    print('FILES',len(data),'PC ONLY')
if __name__=='__main__':
    me,p,r=sys.argv[1:]
    verified(Path(__file__),me)
    try:
        contract(p,r)
        main()
    finally:verified(Path(__file__),me)
