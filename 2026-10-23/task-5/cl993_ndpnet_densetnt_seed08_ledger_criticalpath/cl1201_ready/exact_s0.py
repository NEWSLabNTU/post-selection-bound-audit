"""CL1246 clarification. Read only the three existing 133 S0 outputs and staged S0, emit aggregates."""
import hashlib,json,sqlite3
from pathlib import Path
import numpy as np
sha=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
def load(tag):
    f=Path(tag)/'S0_0.sqlite'
    db=sqlite3.connect('file:'+str(f)+'?mode=ro&immutable=1',uri=True)
    m={k:json.loads(v) for k,v in db.execute('SELECT key,value FROM metadata')}
    assert m['seed']==20261008 and m['model']=='ndpnet' and m['product']=='S0' and m['amplitude']==0 and m['checkpoint_sha256']==desc['weight']
    assert m['n0_sha256']=='f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a'
    out={}
    for w,i,x,s,b in db.execute("SELECT window_id,top_index,xy30,scores,xy FROM rows JOIN tail USING(window_id,key) WHERE key='S0'"):
        out[w]=(int(i),np.concatenate([np.frombuffer(q,'<f8').reshape(6,30,2) for q in (x,b)],axis=1),np.frombuffer(s,'<f8'))
    db.close()
    assert set(out)==(set(Path('card_two.txt').read_text().split()) if tag=='two' else set(ref))
    return out
def compare(tag,a,b,old):
    it=ix=isc=combined=0
    mx=m30=ms=0.
    for w,(i,x,s) in a.items():
        j,y,t=b[w]
        tt=i==j
        xx=x.astype('<f8',copy=False).tobytes()==y.astype('<f8',copy=False).tobytes()
        ss=s.astype('<f8',copy=False).tobytes()==t.astype('<f8',copy=False).tobytes()
        it+=int(tt);ix+=int(xx);isc+=int(ss);combined+=int(tt and xx and ss)
        delta=np.abs(x-y)
        mx=max(mx,float(delta.max()));m30=max(m30,float(delta[:,:30].max()));ms=max(ms,float(np.abs(s-t).max()))
    summary=dict(pair=tag,rows=len(a),top_equal=it,top_changed=len(a)-it,xy_equal=ix,scores_equal=isc,combined_equal=combined,max60=mx,max30=m30,max_score=ms)
    print('EXACT',json.dumps(summary),flush=True)
    if (len(a),len(a)-it,mx,m30,ms)!=(old['rows'],len(old['choice']),old['max60'],old['max30'],old['score']):raise SystemExit('CONFLICT '+tag)
    if tag=='repeat' and old['bitwise_equal']!=combined:raise SystemExit('CONFLICT same-host equality')
desc=json.loads(Path('formal_s0_20261008.json').read_text())
z=np.load('formal_s0_20261008.npz',allow_pickle=False)
T,X,S=z['top'],z['xy'],z['scores']
ref={w:(int(T[i]),X[i],S[i]) for i,w in enumerate(z['windows'].tolist())}
assert len(ref)==5858 and desc['seed']==20261008
for tag in ['two','p1','p2']:
    old=json.loads(Path(tag+'.json').read_text())
    a=load(tag)
    compare(tag,a,ref,old['formal'])
    if tag=='p1':first=a
compare('repeat',a,first,old['repeat'])
print('ORIGINAL_MAXIMA_AND_INDEX_COUNTS_MATCH')
