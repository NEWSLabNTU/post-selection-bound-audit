from c14 import *
import ast
src=Y/'wf';d=Y/'r2';d.mkdir(exist_ok=False)
def emit(f,x):
    ast.parse(x,feature_version=9)
    with (d/f).open('x',encoding='utf8',newline='\n') as fh:fh.write(x)
prop=T/'cl1314_wf_first/proposed'
main=t(prop/'main.py')
k="    if not z.gate['pass']:return z"
assert main.count(k)==1
emit('main.py',main.replace(k,k+"""
    if model=='WF':
        z.item4=tuple((row.key,row.L,row.base['E'],row.base['H'],row.base['Hdel'],
                       row.base['R2'] if row.L>=2 else None) for row in rows)
"""))
emit('use.py',t(prop/'use.py').replace(h(prop/'main.py'),h(d/'main.py')))
emit('item7.py',t(src/'item7.py').replace('r=idx[i:i+32]','r=idx[i:min(i+32,2000)]')
     .replace('stage.private_prefix(key,prefix)','stage.private_prefix(key,prefix,num,den)'))
emit('receipt.py',t(src/'receipt.py').replace('private_prefix(self,key,values)','private_prefix(self,key,values,num,den)')
     .replace("data=wire([None if np.isnan(v) else float(v) for v in values])","""need(num.shape==den.shape==values.shape and np.isfinite(num).all() and np.isfinite(den).all())
        data=wire([(None if np.isnan(v) else float(v),a,b) for v,a,b in zip(values,num,den)])"""))
emit('paired_r3.py',t(X/'wf/paired_r3.py').replace("loss=self.native.losses(o,y).J","""quant=self.native.losses(o,y)
            loss=quant.J
            # Observation-only read, per-mode temporary never crosses the worker.
            ade=1000*np.linalg.norm(o.q-np.asarray(y,dtype=float),axis=-1).mean(axis=-1)
            need(ade.shape==(len(keys),6) and np.isfinite(ade).all())
            pw=np.array([fsum(v) for v in (ade*o.p)])
            mn=ade.min(1)
            need(np.array_equal(mn,quant.minimum) and np.allclose(pw,quant.weighted,rtol=0,atol=1e-9))
            need(np.array_equal(loss,ade[np.arange(len(keys)),o.win]))
            self.side.append((m.sid,len(keys),pw,mn,o.win.copy(),float(loss[0]),float(pw[0]),float(mn[0])))""")
     .replace('self.data=[]','self.data=[];self.side=[]')
     .replace('return data if passed else None','return (data,self.side) if passed else None'))
emit('parent.py',t(src/'parent.py')
 .replace("self.arms=contrast.keep(result)","""self.arms=contrast.keep(result)
        self.b7=result.item4 if self.profile else None""")
 .replace("return self.issuer.stage_private_once(s,reduced,profile,frames,self.arms)","""# Keep the evaluation #12b profile inside its original seed boundary.
        receipt=self.issuer.local_profile_receipt(s,profile)
        need((receipt is not None)==self.profile)
        return self.issuer.stage_private_once(s,reduced,receipt,frames,self.arms,self.b7)""")
 .replace("def reconcile_seed(m,roster,part,frames):","def reconcile_seed(m,roster,part,projection,b7):")
 .replace("    need(len(frames)==len(roster.ids)==len(loss))","""    frames,side=projection
    need(len(frames)==len(roster.ids)==len(loss)==len(side)==len(b7))
    offsets=[0]
    for frame,extra,orig in zip(frames,side,b7):
        sid,slots,out,keys,J=frame
        name,n,pw,mn,mode,s0,p0,m0=extra
        occ=sum(x is not None for x in slots)-1
        need(sid==name==orig[0] and len(out)==orig[1])
        need(len(J)==n==len(keys)==1+occ+31*len(out))
        need(pw.shape==mn.shape==mode.shape==(n,) and mode.dtype.kind in 'iu')
        need(np.isfinite(pw).all() and np.isfinite(mn).all() and ((mode>=0)&(mode<6)).all())
        for x,y in ((s0,J[0]),(s0,orig[2]),(p0,pw[0]),(m0,mn[0])):close(x,y)
        offsets.append(offsets[-1]+n)
    need(offsets[0]==0 and offsets[-1]==3150786)
    """)
 .replace("    fit=[x[-1] for x in refs if x[-1] is not None]","""    for calc,raw in zip(refs,b7):
        for x,y in zip(calc[1:4],raw[2:5]):close(x,y)
        need((raw[5] is None)==(calc[4] is None))
        if raw[5] is not None:close(raw[5],calc[4])
    # The reference for CL176 comes from the actual item-4 producer, never the recomputed fit.
    refs=tuple((sid,e,h,hd,fit) for sid,L,e,h,hd,fit in b7)
    fit=[x[-1] for x in refs if x[-1] is not None]""")
 .replace("for part,profile,frames,vectors in accepted:", "for part,profile,frames,vectors,b7 in accepted:")
 .replace("workers[s]=reconcile_seed(m,roster,part,frames)","""need(issuer.check_profile_receipt(s,profile) is True)
            workers[s]=reconcile_seed(m,roster,part,frames,b7)""")
 .replace("and vectors is None and profile is None","and vectors is None and profile is None and b7 is None"))
rows=[]
for line in t(src/'DELTA.tsv').splitlines():
    old,path=line.split('\t')
    f=T/path
    assert h(f)==old
    if (d/f.name).exists():f=d/f.name
    rows.append(f)
rows.extend([src/'later.py',z(16).parent/'native_exception.py'])
assert len(set(rows))==len(rows)
for f in rows:
 if f.suffix=='.py':ast.parse(t(f),feature_version=9)
with (d/'READS.tsv').open('x',encoding='utf8',newline='\n') as fh:
 for f in rows:fh.write(h(f)+'\t'+f.relative_to(T).as_posix()+'\n')
print(h(d/'READS.tsv'),len(rows))
