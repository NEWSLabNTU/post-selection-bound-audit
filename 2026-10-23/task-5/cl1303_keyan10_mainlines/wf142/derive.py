import sys,base64
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from context3 import *
for n,k in [(14,'C14'),(15,'I10')]:
    assert base64.b64decode(row('I11',n).split()[2],validate=True)==identify(k).read_bytes()
def defs(tag):
    return {v.name:v for v in ast.parse(identify(tag).read_text('utf8')).body if isinstance(v,ast.FunctionDef)}
a,b=defs('I10'),defs('I12')
rows=[('name','policy31_lines','frozen_cl162_lines','AST_no_locations','review')]
for k in sorted(set(a)|set(b)):
    def pos(c):return str(c[k].lineno)+'-'+str(c[k].end_lineno) if k in c else '-'
    match=k in a and k in b and ast.dump(a[k])==ast.dump(b[k])
    rows.append((k,pos(a),pos(b),'same' if match else 'different','ctx path' if k in ['ctx_vec','valid_frames','h_vec','last2_velocity','ego_precheck','path_length'] else 'see per-file diff'))
assert all(r[3]=='same' for r in rows if r[-1]=='ctx path')
tab('wf142/STATIC.tsv',rows)
out('wf142/FEATURES.diff',delta(identify('I12').read_text('utf8'),identify('I10').read_text('utf8'),'features_v1.py'))
diff=[]
mods=[('file','r3','r4','role')]
def edit(k,s):
    p=identify(k);ast.parse(s)
    out('wf142/'+p.name,s)
    diff.append(delta(p.read_text('utf8'),s,p.name))
    mods.append((p.name,sha(p),sha(F/'wf142'/p.name),'r4 replaces r3 in separate candidate only'))
v=identify('C01')
diff.append(delta('',v.read_text('utf8'),'speed.py'))
mods.append(('speed.py','new',sha(v),'flat reviewed module only'))
s=identify('Z05').read_text('utf8')
s=once(s,"    need(required<=set(cfg['sources']))","    required.add('speed.py')\n    need(required<=set(cfg['sources']))")
edit('Z05',s)
s=identify('Z08').read_text('utf8')
s=once(s,'from actions import Batch','from speed import Metadata')
s=once(s,'wf-apply-batch-proposal-1','wf-apply-metadata-proposal-2')
s=once(s,"and meta['speed_source']==hex64(ctx.permit['speed_source']))","and hex64(ctx.permit['speed_source'])==ctx.config['sources']['speed.py'])")
s=once(s,'# Source attestation must certify exact anchor speed values and grouping metadata.','# Verify grouping metadata here. The approved history pass supplies native v0.')
s=once(s,"'vehicle','date','speed','excess'","'vehicle','date','excess'")
s=once(s,"        need(type(r['speed']) is float and np.isfinite(r['speed']) and r['speed']>=0)\n",'')
s=once(s,"batch=Batch(*(tuple(cols[k]) for k in names[:6]),np.array(cols['speed'],dtype=np.float64),","batch=Metadata(*(tuple(cols[k]) for k in names[:6]),")
s=once(s,'    batch.speed.setflags(write=False)\n','')
s=once(s,'        self.i=0','        self.v0=None\n        self.i=0')
edit('Z08',s)
s=identify('Z07').read_text('utf8')
s=once(s,'    from apply_session import _Handoff','    from apply_session import _Handoff\n    from speed import native as anchor_speed,complete')
s=once(s,'==n and np.isfinite(batch.speed).all())','==n)\n    speeds=[]')
s=once(s,'        _,modes,probs=get(i)','        speeds.append(anchor_speed(w))\n        _,modes,probs=get(i)')
s=once(s,'batch.speed[i]','speeds[i]')
s=once(s,'    return apply_system(','    batch=complete(batch,speeds,handoff_ctx)\n    return apply_system(')
edit('Z07',s)
for k in ('F50','I12','Z06','Z11','F41','Z13','Z14','C15','Z15'):
    p=identify(k)
    mods.append((str(k)+' / '+p.name,sha(p),sha(p),'reuse, frozen scope unchanged'))
tab('wf142/MODULES.tsv',mods)
out('wf142/CHANGE.diff',''.join(diff))
print(len(rows)-1,len([r for r in rows if r[3]=='same']))
