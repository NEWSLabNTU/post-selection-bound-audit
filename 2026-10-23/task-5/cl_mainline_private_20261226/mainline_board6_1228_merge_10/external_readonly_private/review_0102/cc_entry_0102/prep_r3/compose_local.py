"""Offline code artifacts only. Nothing here loads any study inputs or issues an approval."""
import ast, json, difflib, re, hashlib
from pathlib import Path
out=Path(__file__).resolve().parent
review=Path('cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_2133')
lib=Path('cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j')
ab=Path('cl436_womd_reader_implementation/s12/records/second_use_r5_interface/p12_ab_31f_20270101/evo20_r5')
q=Path('WITHHELD_INPUTS/record_v2_35518b590143d940003f9de1').read_text(encoding='utf8').splitlines(True)
exec((review/'review_patches_readonly_r2.py').read_text(encoding='utf8').split('folder=Path')[0])
stem=lib.parent.as_posix()
T,P,M=stem+'/29k/fast30p/train30p/training_j.py',stem+'/29j/packet_fields_j.py',stem+'/next/measured_next.py'
E,F,O='cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/entry.py','cl1328_wf_origin/p12_29h/fit_h/29i/entry_i.py','formal_evo_entry.py'
orig={k:(lib/'aim_31f'/k).read_bytes() for k in [T,P,M]}
base={**orig,M:(ab/'measured_next.py').read_bytes(),E:(ab/'entry.py').read_bytes(),O:(ab/O).read_bytes()}
new=apply(base,review/'AB_TRAINING_PROOF_r5.patch')
wf={**orig,F:(lib/'ready_31f'/F).read_bytes()}
combo=apply(wf,review/'CC_NODE_A_WF_P12_BING_PROPOSED_r2_20270101.patch')
for k in [T,P]:
    combo[k]=new[k]
    combo[M]=combo[M].replace(H(wf[k]).encode(),H(new[k]).encode())
adj=combo.copy()
adj[F]=(combo[F].decode()
        .replace('    errors, seen = [], set()\n','    errors, seen = [], set()\n    gap = {}\n')
        .replace('        seen.add(id(exc))\n','''        seen.add(id(exc))
        if type(exc) is ValueError and exc.args == ('training-gap',) and hasattr(exc, 'training_gap_rows'):
            gap['training_gap_rows'] = exc.training_gap_rows
''')
        .replace('release=release, errors=errors))','release=release, errors=errors, **gap))')).encode()
adj[M]=combo[M].replace(H(combo[F]).encode(),H(adj[F]).encode())
def change(k,b,a):
    return ''.join(difflib.unified_diff(b.decode().splitlines(True),a.decode().splitlines(True),'a/'+k,'b/'+k))
def emit(path,b):
    if isinstance(b,str):b=b.encode()
    p=out/path
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(b)
    return H(b)
def wire(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
for k,b in new.items():emit('AutoBot/'+k,b)
for k,b in adj.items():emit('Wayformer/'+k,b)
h={}
h['WF_TRAINING_GAP_ROWS_r3.patch']=emit('WF_TRAINING_GAP_ROWS_r3.patch',''.join(change(k,combo[k],adj[k]) for k in (F,M)))
h['WF_COMBINED_r3.patch']=emit('WF_COMBINED_r3.patch',''.join(change(k,wf[k],adj[k]) for k in (T,P,F,M)))
abm=(ab/'CODE_MANIFEST.json').read_bytes()
prev=json.loads(abm)
for k in new:abm=abm.replace(H(base[k]).encode(),H(new[k]).encode())
abpins=json.loads(abm)
h['AutoBot/CODE_MANIFEST.json']=emit('AutoBot/CODE_MANIFEST.json',abm)
abdiff={k:v for k,v in abpins['files'].items() if v!=prev['files'][k]}
emit('AB_candidate_changes.json',wire(dict(files=abdiff,manifest=H(abm))))
codes=json.loads(ast.literal_eval(q[183].strip()[9:-1]))
print('WF fixed entries',len(codes))
for k in adj:
    print('WF',k.split('/')[-1],codes[k]==H(wf[k]),H(combo[k]),H(adj[k]))
    codes[k]=H(adj[k])
print('AB changes',len(abdiff))
for k in new:print('AB',k.split('/')[-1],H(new[k]))
h['WF_plan_code_static.json']=emit('WF_plan_code_static.json',wire(codes))
h['WF_plan_code_assembly.py.fragment']=emit('WF_plan_code_assembly.py.fragment','code=doc('+repr(wire(codes).rstrip())+')\n'+''.join(q[184:188])+q[233]+'plan_sha=sha(issuer.wire(plan))\n')
red=change('WF_outer.sh',q[0].encode(),('umask 077\nexec 2>>"$WF_PRIVATE_STDERR"\n'+q[0].replace(' 2>&1','')).encode())
inner=''.join(q[257:272])
red+=change('WF_ORIGINAL_CALL.sh',inner.encode(),inner.replace(' 2>&1','').encode())
h['WF_STDERR_r3.patch']=emit('WF_STDERR_r3.patch',red)
print(h)
emit('PREP_SHA256.txt',''.join(v+'  '+k+'\n' for k,v in h.items()))
