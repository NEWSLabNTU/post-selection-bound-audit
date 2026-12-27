"""Derive the adapter by splitting the previously reviewed program. No target imports."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from context3 import *
changes=[]
def save(k,s):
    p=identify(k)
    ast.parse(s)
    out('auto/'+p.name,s)
    changes.append(delta(p.read_text('utf8'),s,p.name))
s=identify('X01').read_text('utf8')
needle="    streams={k:[] for k in 'HOU'}"
s=once(s,'def singles(mod,ad,w,sink):','def blocks(mod,w):')
s=once(s,needle+'\n    summaries={}\n','')
s=once(s,'        O,U=group(ad,rows,a,tuple(ids),sink,H)',"""        yield start,rows,a,tuple(ids),H

def historical(mod,w):
    tops=[]
    for start,rows,a,ids,H in blocks(mod,w):
        for y,p in H:
            need(y.shape==(6,60,5) and p.shape==(6,) and y.dtype==p.dtype==np.float32)
            need(np.isfinite(y).all() and np.isfinite(p).all())
        if not start:summary=mod.Q.s0_summary(*H[0])
        tops.extend(winner(r) for r in H)
    return np.stack(tops),summary

def singles(mod,ad,w,sink):
    streams={k:[] for k in 'OU'}
    summaries={}
    for start,rows,a,ids,H in blocks(mod,w):
        O,U=group(ad,rows,a,ids,sink,H)""")
s=once(s,"zip('HOU',(H,O,U))","zip('OU',(O,U))")
s=once(s,'        sink.pair(key,ids,j,h.digest(),layout,stride,changes(O[j],U[j]))',"""        metrics=changes(O[j],U[j])
        if len(ids)==1:need(metrics['same_y'] and metrics['same_p'])
        sink.pair(key,ids,j,h.digest(),layout,stride,metrics)""")
save('X01',s)
s=identify('X02').read_text('utf8')
s=once(s,'from .pair import need, stamp, singles, combos','from .pair import need, stamp, singles, combos, historical\nfrom .fields import DECISION')
s=once(s,'    m.ACT.validate_binding_values(a)','    need(set(a)==set(DECISION))  # verified in fields.validated_projection before any GPU work')
s=once(s,'def system(m,ad,seed,ws,a,sink):','def preflight(m,seed,ws,a):')
s=once(s,"    streams=[singles(m,ad,w,sink) for w in ws]\n    P={s:policy(m,a,ws,[v[s] for v in streams],speed) for s in 'HOU'}",'''    hp=policy(m,a,ws,[historical(m,w) for w in ws],speed)
    plans=[]''')
s=s[:s.index('        ch={k:choices')]+'''        h=choices(hp,i)
        old=hp['d'].need(i)
        n+=len(old);b+=int(bool(old));s+=int(bool(h['rows'][1]))
        t+=sum(len(r)>=2 for r in h['rows'].values())
        true_old=anchor(w,i,h,hp)
        need(sorted(true_old)==old)
        H=finish(m,hp,i,h,true_old)
        need(set(H)==set(w.hist['final']) and all(stamp(H[k])==stamp(w.hist['final'][k]) for k in H))
        need(stamp(H['S'])==stamp(w.hist['output_1']))
        for k in old:
            m.M.combo_ids(w.meta['slot_ids'],w.meta['cand_ids'],k)
        plans.append((h,old,true_old,H))
    need((n,b,t,s)==EXPECTED[seed])
    return plans

def execute(m,ad,seed,ws,a,plans,sink):
    need(len(plans)==len(ws)==4817 and all(w.system==seed for w in ws))
    speed=np.array([w.speed for w in ws],float)
    streams=[singles(m,ad,w,sink) for w in ws]
    P={k:policy(m,a,ws,[v[k] for v in streams],speed) for k in 'OU'}
    extra=0
    for i,w in enumerate(ws):
        h,old,true_old,H=plans[i]
        o,u=(choices(P[k],i) for k in 'OU')
        ch={'H':h,'O':o,'U':u}
        new=P['U']['d'].need(i)
        extra+=len(set(new)-set(old))
        need(extra<=3*4081)
'''+s[s.index('        c=combos('):s.index('    need((n,b,t,s)==EXPECTED')]+'    return extra\n'
save('X02',s)
s=identify('X09').read_text('utf8')
s=s[:s.index('def run_in_memory')]+'''def aggregate(paths,roster,second_roster):
    need(len(paths)==14451 and list(roster)==list(second_roster))
'''+s[s.index('    reports={}'):].replace('stream.paths','paths').replace('return reducer.close_with_verified_bounds(reports)','return reports')
save('X09',s)
for k in ['X03','X04']:out('auto/'+identify(k).name,identify(k).read_bytes())
out('auto/CHANGE.diff',''.join(changes))
