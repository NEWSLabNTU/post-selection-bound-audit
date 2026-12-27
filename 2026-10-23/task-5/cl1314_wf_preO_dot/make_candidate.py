
from pathlib import Path
import ast
import difflib
from hashlib import sha256
from collections import OrderedDict

t5=Path.cwd()
dest=t5/'cl1314_wf_preO_dot'
parts=OrderedDict()
def edit(src,out,subs):
    old=(t5/src).read_text(encoding='utf-8')
    new=old
    for a,b in subs:
        if new.count(a)!=1:
            raise ValueError((src,a,new.count(a)))
        new=new.replace(a,b,1)
    ast.parse(new,filename=out,feature_version=(3,9))
    parts[out]=(src,old,new)

edit('cl1314_wf_first/physical.py','physical.py',[
 ("need(set(v)=={'sid','source_sdc','superset_index','anchor','ts20','valid','native_exception'})\n        mask=np.asarray(v['valid'])\n        need(mask.ndim==1 and len(mask)>=51 and np.isin(mask[:51],(0,1)).all() and v['anchor']==20)",
  "need(set(v)=={'sid','source_sdc','superset_index','anchor','ts20','native_exception'})\n        need(v['anchor']==20)"),
 ("valid=mask[:51].astype(bool),native_exception=event", "native_exception=event"),
 ("return dict(exceptions=u.exceptions,eligible=rows,source_ids=source,cache_ids=keys,\n                build=build,traces=traces),physical",
  "return dict(exceptions=u.exceptions,identity=rows,source_ids=source,cache_ids=keys,\n                build=build,traces=traces),physical")])
edit('cl1314_wf_first/adapter.py','adapter.py',[
 ("from .native_provider import NativeProvider","from .native_provider import NativeProvider\nfrom .eligibility_and_descriptive import structural"),
 ("self.phase='eligible'\n        return self.inputs","self.phase='structural'\n        z=self.inputs\n        return structural(z['identity'],z['cache_ids'],z['traces'],z['build'],z['exceptions'].matches)"),
 ("self.phase=='eligible' and tuple", "self.phase=='structural' and tuple"),
 ("need(np.asarray(valid).dtype==np.bool_ and np.array_equal(valid,np.ones(30,dtype=bool)))\n            if i in keep:",
  "need(np.asarray(valid).dtype==np.bool_ and valid.shape==(30,))\n            if i in keep and valid.all():")])
edit('cl1314_wf_first/native_provider.py','native_provider.py',[
 ("from .receipts import need, SEEDS","from .receipts import need, SEEDS\nfrom .eligibility_and_descriptive import Census, checked_bits"),
 ("final=[]; total=0","final=[]; total=0; census=Census(prenative)"),
 ("            row=prenative[i]","            need(i<len(prenative))\n            row=prenative[i]"),
 ("# Excluded identities use the previously authenticated validity trace only.",
  "# Actual issuer projects only the original SDC validity, within this authorized scan.\n                # No exception replay, future trajectory or prelabel WF9-based assumption."),
 ("            bits=np.asarray(v)\n            if bits.ndim==2 and bits.shape[1]==1:bits=bits[:,0]\n            need(bits.ndim==1 and len(bits)>=51 and np.equal(bits[21:51],1).all())\n            valid=bits[21:51].astype(bool,copy=True)\n            if row['cached']:",
  "            valid=checked_bits(v)\n            if row['cached'] and valid.all():"),
 ("            total+=1\n            yield sid,valid,y",
  "            census.observe(i,sid,valid,y is not None)\n            total+=1\n            yield sid,valid,y"),
 ("        need(total==5867 and len(final)==5858)","        census.finish(lambda rec:self.a.keep_private_eligibility_once(seed,self.obj,rec))\n        need(total==5867 and len(final)==5858)")])
edit('cl1313_keyan10/wf/ingress_r3.py','ingress_r3.py',[
 ("    roster=m.r2.wf_roster(m.core,**source.census())",
  "    roster=source.census()\n    need(roster.eligibility is None) # structure only; never attest future validity before the reservation"),
 ("need(a.close_private_reduction(s,sink.reduced,report,actions.finish(passed)) is True)",
  "need(a.close_private_reduction(s,sink.reduced,report,actions.finish(passed),actions.descriptive) is True)")])
edit('cl1312_wf_restricted_handoff/bridge.py','bridge.py',[
 ("need(state['census']==(5867,9,5858) and state['P7_count']==39)",
  "need(state['provisional_census']==(5867,9,5858) and state['P7_count']==39)\n            need('census' not in state) # no assertion of observed future validity at prelabel")])
edit('cl1314_keyan10/r2/paired_r3.py','paired_r3.py',[
 ("from types import SimpleNamespace as NS","from types import SimpleNamespace as NS\nfrom .eligibility_and_descriptive import descriptive_s0,descriptive_table"),
 ("self.data=[];self.side=[]","self.data=[];self.side=[];self.metric_rows=[];self.annotated=0;self.descriptive=None"),
 ("            loss=quant.J",
  "            loss=quant.J\n            self.metric_rows.append(descriptive_s0(o,y,quant,self.eps))\n            self.annotated+=int(m.has_annotation)"),
 ("        data,self.data=self.data,None",
  "        self.descriptive=descriptive_table(self.metric_rows,self.annotated)\n        self.metric_rows.clear()\n        data,self.data=self.data,None")])
edit('cl1314_keyan10/r2/parent.py','parent.py',[
 ("def close_private_reduction(self,s,reduced,profile,frames):","def close_private_reduction(self,s,reduced,profile,frames,description):"),
 ("        return self.issuer.stage_private_once(s,reduced,receipt,frames,self.arms,self.b7)",
  "        need(set(description)=={'n','annotated_count','unit','minADE6','Top-1 FDE','minFDE6'})\n        need(description['n']==len(self.sources[0].ids) and description['unit']=='mm')\n        # Issuer must bind this separate restricted table to seed/run and its private receipt.\n        return self.issuer.stage_private_once(s,reduced,receipt,frames,self.arms,self.b7,description)")])

for out,(src,old,new) in parts.items():
    fn=dest/out
    if fn.exists():
        raise FileExistsError(fn)
    fn.write_bytes(new.encode())
p=dest/'CHAIN.diff'
p.write_bytes(''.join(''.join(difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),
      fromfile=src,tofile=out)) for out,(src,old,new) in parts.items()).encode())
with (dest/'SELECTED.tsv').open('x',encoding='utf-8',newline='\n') as f:
    f.write('source\tsource_sha256\tcandidate\tcandidate_sha256\n')
    for out,(src,old,new) in parts.items():
        f.write(f'{src}\t{sha256((t5/src).read_bytes()).hexdigest()}\t{out}\t{sha256((dest/out).read_bytes()).hexdigest()}\n')
    out='eligibility_and_descriptive.py'
    f.write(f'-\t-\t{out}\t{sha256((dest/out).read_bytes()).hexdigest()}\n')
