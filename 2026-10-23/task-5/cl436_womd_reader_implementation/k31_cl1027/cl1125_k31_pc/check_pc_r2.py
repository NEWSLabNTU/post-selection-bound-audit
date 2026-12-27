"""Synthetic history only. No dependency on a mounted dataset or any server."""
import os,sys
for name in ["OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"]:os.environ[name]="1"
os.environ["CUDA_VISIBLE_DEVICES"]=""
import io,json,tarfile,gzip,math,time,copy
from types import SimpleNamespace as NS
import numpy as np
import history_k31 as h
sys.path.insert(0,str(h.HERE.parent/"cl1084_g/candidate"))
sys.path.insert(0,str(h.HERE.parent/"cl1114_h/policies"))
import reader_r2 as r
import policies
def eq(name,x,y):
    print(name,"observed",x,"expected",y,flush=True)
    assert x==y,name

def reject(name,fn,why):
    try: fn()
    except ValueError as ex:eq(name,str(ex),why)
    else: raise AssertionError(name)
def enc(x):return json.dumps(x,separators=(",",":"),allow_nan=False).encode()
def parse(b):return json.loads(b,object_hook=lambda d:NS(**d))
def mock(i):
    n,L=(31,30) if i<33 else ((0,0) if i==59 else (18,0))
    w="pc_mock_%03d"%i
    ids=[9000]+list(range(100,100+n))+list(range(8000,8000-L,-1))
    tracks=[]
    phi=math.pi/2 if i%2==0 else 0.
    for j,actor in enumerate(ids):
        # Local longitudinal motion 5 m/s. Supplied anchor velocity is deliberately 7 m/s.
        states=[]
        for k in range(21):
            u=j+.5*(k-20)
            x,y=(20.,40.+u) if i%2==0 else (20.+u,40.)
            good=not ((j==2 and k==6) or (j==len(ids)-1 and j>0 and k==20))
            states.append(dict(center_x=x,center_y=y,heading=phi,valid=good,
                        velocity_x=0. if i%2==0 else 7.,velocity_y=7. if i%2==0 else 0.))
        tracks.append(dict(id=actor,object_type=1+(j%3),states=states))
    s=dict(tracks=tracks[::-1],sdc_track_index=len(ids)-1,timestamps_seconds=[.1*k for k in range(21)],
           tracks_to_predict=[],objects_of_interest=[],dynamic_map_states=[],scenario_id=w+"|extra")
    b=enc(s)
    m=dict(window_id=w,scenario_id=w,anchor=20,sdc_id=9000,roster=ids[:32],outside=ids[32:],pose=[20.,40.,phi],
           tracks=len(ids),actions=1+2*n+31*L,payload="payloads/"+w+".pb.gz",payload_sha256=h.sha(b))
    return m,b

def archive(path):
    with tarfile.open(path,"x") as f:
        def add(k,b):
            a=tarfile.TarInfo("native_v1/"+k);a.size=len(b)
            f.addfile(a,io.BytesIO(b))
        listing=[]
        for i in range(60):
            m,b=mock(i);listing.append(enc(m))
            add(m["payload"],gzip.compress(b,mtime=0))
        index=b"\n".join(listing[::-1])+b"\n"
        add("windows.jsonl",index);add("summary.json",b"{}")
    return index
def audit(features):
    count=arms=0;tm=0.;n0=0
    with features.open("rb") as src:
        for line in src:
            z=json.loads(line);i=int(z["id"][-3:]);t=z["history"]
            assert r.common.fold_of(z["id"])==z["fold"]
            yaw=np.float32(math.pi/2 if i%2==0 else 0.)
            vx,vy=(0.,7.) if i%2==0 else (7.,0.)
            assert math.hypot(vx,vy)==7.
            ax=float(np.float32(vx)*np.cos(yaw)+np.float32(vy)*np.sin(yaw))
            ay=float(np.float32(vy)*np.cos(yaw)-np.float32(vx)*np.sin(yaw))
            assert t["s0_obj_trajs"][0][20][35:37]==[ax,ay]
            assert z["speed"]==float(np.hypot(ax,ay)) and len(z["context"])==18
            if i%2:assert z["speed"]==7.
            assert z["eligible_context"]==(i<33)
            assert t["s0_obj_trajs_mask"][0][-1] and np.shape(t["s0_obj_trajs"])==(32,21,39)
            count+=1
            if i>=33:
                assert t["cand_ids"]==[] and sum(map(any,t["s0_obj_trajs_mask"]))==(1 if i==59 else 19)
                n0+=1;continue
            assert t["cand_ids"]==list(range(8000,7970,-1))
            assert not t["s0_obj_trajs_mask"][2][6] and not any(t["s0_obj_trajs"][2][6])
            np.testing.assert_allclose([z["context"][0],z["context"][1],*z["context"][-2:]],[16.,0.,5.,10.],rtol=0,atol=2e-6)
            assert t["s0_obj_trajs"][1][20][6:9]==[0.,1.,0.]
            s=dict(slots=t["slot_ids"],outside=t["cand_ids"],speed=z["speed"],context=z["context"])
            start=time.perf_counter()
            X,D,cv,k,b=policies.features(s,t)
            tm+=time.perf_counter()-start
            assert X.shape==(930,111) and D.shape==(31,43)
            np.testing.assert_allclose(X[0,:5],[1/31,32/61,31/61,.61,.30],rtol=0,atol=1e-14)
            assert np.array_equal(X[0,69:87],z["context"])
            assert k==900 and b==900
            arms+=len(X)
            for seed in range(3):
                native=np.zeros((6,30,2));native[0,:,0]=seed+1
                for view in ["geometry","log","sigmoid"]:
                    scores=np.array([.9,.9,.4,.3,.2,.1])
                    a=r.features(s,native,np.log(scores) if view=="log" else scores,view)
                    assert a.shape==((29,) if view=="geometry" else (36,)) and np.isfinite(a).all()
                    assert np.array_equal(a[:18],z["context"]) and a[-8]==seed+1
    eq("rows, no candidates, swap features",(count,n0,arms),(60,27,33*930))
    print("CPU action features elapsed seconds",tm,"for eligible windows",33)
root=h.HERE/"records"/sys.argv[1]
root.mkdir()
src=root/"synthetic.tar";ix=archive(src);pin=h.digest(src)
print("PC synthetic only. No real protobuf, data, label, prediction or scoring.")
for j in range(2):
    out=root/("h%d.jsonl"%j)
    receipt=h.convert(src,ix,pin,h.sha(ix),parse,out)
    print("TIMING",json.dumps(receipt,sort_keys=True))
    eq("n eligible",receipt["eligible"],33)
    if j==0: first=receipt;audit(out)
    else:eq("same PC bytes",receipt["sha256"],first["sha256"])
m,raw=mock(0);s=parse(raw)
for field,v,why in [("anchor",19,"window"),("pose",[0.,0.,0.],"pose"),("actions",1,"menu"),("outside",m["outside"][:-1]+[777777],"pool")]:
    reject(field,lambda:h.project(dict(m,**{field:v}),s),why)
s.tracks[1].states.append(s.tracks[1].states[-1])
reject("extra frame",lambda:h.project(m,s),"history only")
reject("wrong digest",lambda:h.convert(src,ix,"0"*64,h.sha(ix),parse,root/"rejected"),"input digest")
print("PC SYNTHETIC PASS")
