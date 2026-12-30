import sys
from core_n import j,local,M,S,np
sys.modules['join3']=j
old=local('check_join3',M/'check_join3.py','96f27d515759cb0736abb25f79ef4996462b1d6541187abd14b45239e45d89d8')
check=old.check
def reject(k,fn,why):
    result='accepted'
    try: fn()
    except ValueError as e: result=str(e)
    check(k,result,why)

def fresh():
    W,A,B,Y,_=old.fixture()
    for i,w in enumerate(W):
        rec='SYNTH-29N-'+str(19-i)
        key=dict(recording_id=rec,anchor_us=990+i,center_id="ego")
        wid=j.storage.digest(j.storage.canonical(key))
        w.update(recording=rec,vehicle_day=rec,window_id=wid,label_key=f'{rec}|{990+i}|ego')
        for pack in j.PACKINGS:
            for s in S:
                m=B[pack][s].windows[i]
                m.update(key=key,window_id=wid,vehicle_day=rec,input_sha256=[j.digest(j.encoded([wid,a])) for a in m['actions']])
    Y.keys=[w['label_key'] for w in W]
    for s,a in A.items():
        X=np.zeros((4,36))
        X[:,20]=[.5,2.,4.95,5.]
        a.update(axis=tuple(w['window_id'] for w in W),F0=X,x_P_diff=np.arange(4,dtype=float),
            x_N6_1se_acted=a['N6_acted'].copy(),x_M2_acted=a['N6_acted'].copy(),
            x_N6_score=np.array([1.,0.,0.,0.]),x_S_score=np.array([1.,1.,1.,0.]),
            x_M2_score=np.array([1.,0.,0.,0.]))
    return W,A,B,Y

