"""Resolve ONLY explicit public PC sources. Emit private-to-this-directory copies and diff.
No import, run, discovery, checkout or access to a ledger. Original bytes are immutable.
"""
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr
import difflib, hashlib, traceback
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
TK=ROOT/'cl_mainline_coord_resume_20261226/takeover'
NAME='DISPATCH_WF_NUPLAN_JOIN_PC_20261226'
def check(name,got,want):
    print(name,'observed',got,'expected',want,flush=True)
    if got!=want: raise ValueError(name)
def sha(data):
    return hashlib.sha256(data).hexdigest()
def refs(text):
    return {l.split(' | ')[0]: l.split(' | ')[2:] for l in text.splitlines() if ' | sha | T5\\' in l}
def file(name):
    return ROOT/name.removeprefix('T5\\').replace('\\','/')
def write(name,data):
    with (HERE/name).open('xb') as fp: fp.write(data)
    check(name,sha((HERE/name).read_bytes()),sha(data))
def go():
    a=TK/('CLAIMS_'+NAME+'.txt')
    b=TK/(NAME+'.md')
    c=a.read_bytes()
    check('receipt',sha(c),'703aaf10f514bd0d3409e56a2b6d10023b4fe25d09f5f5265019422915c09ae9')
    h=c.decode('utf8').splitlines()
    check('end',h[-1],'RESULT: PASS')
    d=b.read_bytes()
    check('dispatch',sha(d),'583690c9b2fdc02d4b3b46cabec27392f5b57c155ae33a593d2c243cc6364b89')
    check('after fill',h[1],'draft sha256 after fill: '+sha(d))
    refs0=refs(d.decode('utf8'))
    check('bound files',len(refs0),16)
    data={}
    def take(tag,ref):
        path,pin=ref
        raw=file(path).read_bytes()
        check(tag+' '+path,sha(raw),pin)
        data[tag]=raw
    for key,v in refs0.items(): take(key,v)
    for doc,body in (('C05','C04'),('C72','C71'),('C74','C73')):
        lines=data[doc].decode('utf-8-sig').splitlines()
        check(doc+' footer',lines[-1],'RESULT: PASS')
        check(doc+' body',lines[1],'draft sha256 after fill: '+sha(data[body]))
    inv=refs(data['C04'].decode('utf-8-sig'))
    prior=refs(data['C71'].decode('utf-8-sig'))
    use={'after':'58','choice':'64','all_pc':'70','post':'72','link':'73','fixture':'75',
         'sections':'76','joint':'77','joint_fixture':'78','flow_fixture':'80','cal2':'84'}
    inputs={nm:inv['C'+n] for nm,n in use.items()}
    inputs.update({k:refs0[v] for k,v in [('flow','C35'),('three','C36'),('final','C61')]})
    for i,name in enumerate(('wf.r2.day_bands','wf.r2.stat_inference','wf.r2.postlabel_analysis',
            'wf.secondary22.secondary_r2','wf.cosine22.bands','cosine'),50):
        inputs[name]=prior['C'+str(i)]
    for name,ref in inputs.items():take(name,ref)
    dep=[
        ('all_pc','core','wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl259/cl240_core.py','bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e'),
        ('all_pc','join','cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/transfer7b_pc/join_r2.py','925656842969a3f44a48854f88be8b81adb833bb3b0436d412179746fc5c2ed5'),
        ('fixture','six','cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/six_pc/six_r2.py','2d3380bbf43d14123f3fa9f80ad4aa18c61e85829c8c829f0bbea8605a63e52c'),
        ('flow_fixture','daily3','cl1328_wf_origin/nuplan_donor_pc22/calibration_v1/daily3.py','7d8e77e328fbe96e3f22b2dbaae98fb98b2e684c561b70132750e2e1c7330502'),
        ('flow_fixture','transfer','cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/cosine7b_pc/transfer_tap.py','dd7a59ce76cdf00ce89b42a033f90cdddd02808be5125a2cca496ec8bbd2cd33')]
    for origin,name,path,pin in dep:
        check(name+' bound in '+origin,any(pin in l and path.split('/')[-1] in l for l in data[origin].decode().splitlines()),True)
        inputs[name]=['T5\\'+path.replace('/','\\'),pin]
        take(name,inputs[name])
    edits={}
    def delta(n,a,b):
        if n not in edits: edits[n]=data[n].decode().replace('\r\n','\n')
        check(n+' anchor '+a.splitlines()[0].strip(),edits[n].count(a),1)
        edits[n]=edits[n].replace(a,b)
    # Keep original RNG, calculations and return values. The observer receives the
    # live array plus the independent index trace from the RNG site, then reduces.
    delta('three','            draw=_draw(si,rank[i],pool)',
        '            draw=_draw(si,rank[i],pool)\n            if observer is not None and getattr(observer,"tap",None) is not None:\n                observer.tap.drawn(observer.seed,positions[i],draw)')
    delta('three','def _calibrated(c,p,v,y,errors,draw):','def _calibrated(c,p,v,y,errors,draw,box=None):')
    delta('three','    return float(gain[0]),np.nan if draw is None else float(gain[1:].mean())',
        '    if box is not None:box.append((cm,choices,targets[1:],draw))\n    return float(gain[0]),np.nan if draw is None else float(gain[1:].mean())')
    delta('three','        self.empty[i]=len(v)==0','        self.empty[i]=len(v)==0\n        box=[]')
    delta('three','self.prime[i]=_calibrated(c,p,v,y,errors,draw)','self.prime[i]=_calibrated(c,p,v,y,errors,draw,box)')
    delta('three','            self.prime.fill(np.nan)','            self.prime.fill(np.nan)\n        if self.fault is None and self.tap is not None:\n            self.tap.window(self.seed,i,*box.pop(),self.prime[i])')
    delta('three','        self.main,self.seed=main,s','        self.main,self.seed=main,s\n        self.tap=None')
    delta('three','def run(main,retained,core):','def run(main,retained,core,*,tap=None):')
    delta('three','    original=from_buffers(main,retained,core,observers=observers)',
        '    for observer in observers.values():observer.tap=tap\n    original=from_buffers(main,retained,core,observers=observers)')
    # Observe v2 winner immediately after the old tie breaker. Preserve v2_rows.
    delta('transfer','        h = {s: np.zeros(n) for s in SEEDS}',
        '        self.selected = {s: [None]*n for s in SEEDS}\n        h = {s: np.zeros(n) for s in SEEDS}')
    delta('transfer','                _, H, j, tie, _ = vals[s]',
        '                _, H, j, tie, _ = vals[s]\n                self.selected[s][i] = (row["key"],wid,j,H)')
    delta('cosine','        self.amounts = {k:{} for k in METHODS}',
        '        self.frozen_groups = {}\n        self.amounts = {k:{} for k in METHODS}')
    delta('cosine','                need(np.array_equal(groups>=0,valid), \'bin membership\')',
        '                need(np.array_equal(groups>=0,valid), \'bin membership\')\n                self.frozen_groups.setdefault((s,t),{})[mode] = groups')
    # Factor only the already-checked scalar reductions. No trajectory batches.
    delta('final','    def summarize(ss):','    return reduced(meta,entries,rows,bands)\n\n\ndef reduced(meta,entries,rows,bands):\n    def summarize(ss):')
    diff=[]
    for k,v in edits.items():
        name=k+'_join.py'
        diff.extend(difflib.unified_diff(data[k].decode().replace('\r\n','\n').splitlines(True),
                          v.splitlines(True),fromfile=inputs[k][0],tofile=name))
        write(name,v.encode())
        inputs[k+'_join']=['T5\\'+str((HERE/name).relative_to(ROOT)).replace('/','\\'),sha(v.encode())]
    write('changes.diff',''.join(diff).encode())
    write('pins.tsv',''.join('\t'.join((nm,*row))+'\n' for nm,row in inputs.items()).encode())
    print('only bound source text read; no program or test imported')
if __name__=='__main__':
    (HERE/'records').mkdir()
    with (HERE/'records/source.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try: go()
        except Exception:
            traceback.print_exc()
            raise
