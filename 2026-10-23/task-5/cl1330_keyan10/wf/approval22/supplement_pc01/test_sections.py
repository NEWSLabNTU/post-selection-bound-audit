"""Synthetic-only comparison of the signed formulas, retention and failure scopes.
No network, real service, approved grant or experiment input.
"""
from pathlib import Path
import hashlib,types
base=Path(__file__).resolve().parent
prior=base/'all_pc.py'
raw=prior.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='976a50a3b27f5ae9ec72b4c3c75c6f87828dec0dfa78e9ca6a100d8aba529c83'
exec(compile(raw.split(b"cap=post.Capture")[0],str(prior),'exec'))
part=load('isolated',base/'sections.py','8285b66cfc8191fdb0687ae1b584941b5f0d7a176daac66260b11c481a355830')
cap=post.Capture(u['p7'])
h=populate(cap)
manifest='b'*64
count=[0]
def do_checks(mem):
    assert mem.primary=='65d3c2c3c33b81608d55bca9661000ee76d0f1fa2c132839a8b5b80ba4ec3b3b'
    with tempfile.TemporaryDirectory(prefix='WF_PC_ONLY_') as work:
        def save(mem,k):
            return ret.save(lambda name:(Path(work)/(name+k)).open('x+b'),mem.packages,mem.records,
                            package_sha=manifest,primary_sha=mem.primary)
        def second():
            return types.SimpleNamespace(rows=mem.rows,metrics=mem.metrics,packages=mem.packages,primary=mem.primary)
        r=second()
        c=post.six_values(r,arms)
        good=part.six_values(mem,arms)
        assert c==good['coverage'] and not good['issues']
        assert len(mem.records)==len(r.records)==303
        for x,y in zip(mem.records,r.records):
            assert x[:3]==y[:3] and x[-1]==y[-1]
            for a,b in zip(x[3:-1],y[3:-1]):
                np.testing.assert_array_equal(a,b)
        for a,b in zip(mem.fde,r.fde):
            assert a[:3]==b[:3] and a[4]==b[4]
            np.testing.assert_array_equal(a[3],b[3])
        goodfiles=save(mem,'seg')
        assert goodfiles==save(r,'ref') and all(y['status']=='verified' for y in goodfiles.values())
        print('equal to six_r2: 303 ordered rows x four groups, all four byte digests and transient [S0,*R] FDE')
        baseout=post.outcomes(mem)
        def inject(name,pos):
            saved=getattr(part,name)
            tag=name+str(pos)
            calls=[0]
            def trip(*a):
                k=calls[0];calls[0]+=1
                if k==pos: raise ArithmeticError('fixture must not leak')
                return saved(*a)
            q=second()
            try:
                setattr(part,name,trip)
                status=part.six_values(q,arms)
            finally:setattr(part,name,saved)
            assert len(status['issues'])==1 and status['issues'][0]['count']==1
            assert 'fixture must not leak' not in str(status)
            assert calls[0]==len(q.records)*(6 if name=='_arm' else 1)
            outputs=save(q,tag)
            assert outputs['action_ade_mm']==goodfiles['action_ade_mm']
            g={'_calibrated':1,'_sse':2,'_arm':3,'_fde':None}[name]
            for j,key in enumerate(ret.NAMES):
                if j!=g:assert outputs[key]==goodfiles[key]
                else:assert outputs[key]['status']=='missing'
            out=post.outcomes(q)
            for s,metrics in out.items():
                for kind,vals in metrics.items():
                    for a,x in vals.items():
                        affected=(s==part.SEEDS[0] and name=='_arm' and pos==3 and a=='S')
                        if affected:
                            assert np.isnan(x[0]) and np.array_equal(x[1:],baseout[s][kind][a][1:])
                        elif not (name=='_fde' and kind=='fde' and a=='H'):
                            np.testing.assert_array_equal(x,baseout[s][kind][a])
            return q
        k=next(j for j,r in enumerate(mem.records) if len(r[4]))
        inject('_calibrated',k)
        inject('_sse',0)
        inject('_arm',3)
        inject('_arm',5)
        only=inject('_fde',k)
        s,i=mem.records[k][:2]
        assert np.isnan(post.outcomes(only)[s]['fde']['H'][i])
        no=second()
        no.rows=[]
        note=part.six_values(no,arms)
        badfiles=save(no,'capture')
        assert badfiles[ret.NAMES[0]]==goodfiles[ret.NAMES[0]] and all(badfiles[n]['status']=='missing' for n in ret.NAMES[1:])
        assert note['issues'][0]['count']==303
        print('isolated six fault paths, preserved raw matrix, missing cells flagged, no retry, no sensitive message')
        count[0]+=1
        return True
def expose(mem):
    try:return do_checks(mem)
    except Exception:
        import traceback
        traceback.print_exc(file=sys.stdout)
        raise
old,sup=cap.complete(h,choice=choice,commit=commit,predictions=pr,after_host=after,adapter=u['host'].adapter,operations=(('test',expose),))
assert sup['test'] is True and count==[1],sup['test']
assert sha(encode(old))=='55aaf345465e5fa307c9d8359b8780bcd764102776e5251f63ce1f8337d9bc6f'
assert not cap.rows and not cap.metrics
print('PASS host primary, predictions and choice unchanged',sha(encode(old)))
