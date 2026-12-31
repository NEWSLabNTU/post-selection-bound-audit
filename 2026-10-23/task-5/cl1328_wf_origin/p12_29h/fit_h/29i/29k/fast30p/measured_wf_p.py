"""In-process P12 connection. No file path, network, archive, CLI or output channel for data."""
from pathlib import Path
from hashlib import sha256
import sys

NEXT=Path(__file__).resolve().parent
ROOT=NEXT.parents[5]
COMMON=[
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py",
  "91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py",
  "86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/weights_i.py",
  "08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/kernels.py",
  "2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/prepare_h.py",
  "bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/choose_h.py",
  "e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"
 ]
]
CUSTODY=["cl1328_wf_origin/p12_29h/fit_h/29i/29k/sealed_k.py","6a02f293a1793321ba5dc26b78db9e5f4e6032181ef6830681315fc0842004ee"]

def require(ok,why):
    if not ok:raise ValueError(why)

def source(pair,mod=None):
    path,digest=pair
    p=ROOT/path
    require(sha256(p.read_bytes()).hexdigest()==digest,'source-'+p.name)
    if mod is not None:require(Path(mod.__file__).resolve()==p,'origin-'+p.name)

for pair in COMMON:source(pair)
sys.path.insert(0,str(NEXT.parent))
import chain_i as c
from chain_i import w,link,np
for pair in COMMON:
    if Path(pair[0]).stem in sys.modules:source(pair,sys.modules[Path(pair[0]).stem])

FAST = [['cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/paired_h.py', 'e393fd22d875a6c361a31fc27f442cf17ed97b0b55654679a688709349805124'], ['cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/parts_30p.py', '85561b6b05fba8b8f61ba171d5f82bc5d41eb278c9f7f113e05e6740607a81be'], ['cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/pool_parts.py', 'f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2'], ['cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/paired_pool.py', 'bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1'], ['cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/band_k.py', 'b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659']]
for pair in FAST: source(pair)
# Keep the original paired_h for schedule(). spawn inherits the numerical paths.
sys.path[:0]=list(dict.fromkeys([str((ROOT/FAST[0][0]).parent.parent)]+
                               [str((ROOT/p).parent) for p,_ in FAST]))
from fast30p import paired_h as wf_parallel
source(FAST[0],wf_parallel)
for pair in FAST[1:]: source(pair,sys.modules[Path(pair[0]).stem])
# The external release pins bound30p in both copies of the worker's package check.
require(Path(sys.modules['bound30p'].__file__).resolve()==(ROOT/FAST[0][0]).with_name('bound30p.py'),'bound-origin')

def only_once(origin):
    # Do not access the lazy view, even via hasattr, before read_cell returns.
    def take():
        nonlocal origin
        current=origin
        require(current is not None,'consumed')
        origin=None
        data=current.read_cell()
        require(data['cell']==current.cell=='Wayformer' and current.name=='F0','wf-scope')
        require(data['axis']==current.axis and len(set(current.pins))==len(current.axis),'wf-anchors')
        return data,current,None
    return take

def fitted(src,bank):
    # Use the same fit iterator, not an additional port_i.fit pass.
    def packets():
        for p in c.wf_stream(src,bank):
            for arm,spec in [(p.arms['S'],'S'),(p.arms['Sdonor'],'Sdonor'),(p.T,'S'),(p.R,'Sdonor'),
                             (p.arms['CG'],'CG'),(p.arms['N6'],'N6')]:
                raw=arm.score
                require(np.array_equal(arm.act,np.isfinite(raw)&(raw>p.choices[spec]['tau'])),'wf-metres-gate')
            yield p
    return c.consume(src.cell,bank,packets())

def _job(take,reduce_world,report):
    """A single job owns this report. All arrays stay in the calling process."""
    require(type(report) is dict and not report,'fresh-report')
    meter=link.Meter()
    result={}
    report.update(completed=[],terminal='pending-external-exit',failure_class=None)
    try:
        with meter.measure(report):
            with meter.stage('read'):
                data,view,side=take()
            with meter.stage('project-and-draw'):
                src=w.basis(data,view,side)
                del data,side
                ids=link.paired_h.schedule(len(src.cell.keys))
                ids.setflags(write=False)
            for code,_ in w.ORDER:
                with meter.stage(code+'/generate'):
                    bank=src.bank(code)
                with meter.stage(code+'/fit-combine'):
                    out=reduce_world(src,bank)
                with meter.stage(code+'/fixed'):
                    fixed=c.fixed_bands(src.cell,out,ids)
                with meter.stage(code+'/profile'):
                    profile=wf_parallel.paired(src.cell,out.rows,ids)
                    require(profile[4]['draws']==len(ids)==2000,'draw-count')
                result[code]=(out,c.NS(fixed=fixed,profiled=profile))
                report['completed'].append(code)
        return result
    except BaseException as e:
        report['failure_class']=type(e).__name__
        raise
    finally:
        stages=report.get('stages',meter.rows)
        report.setdefault('stages',stages)
        report['failed_stages']=[k for k,r in stages.items() if r['status']!='ok']
        report['sample_misses']=stages['total']['misses'] if 'total' in stages else None
        report['unmeasured']=[k for k,r in stages.items() if not r['samples'] or r['seconds'] is None]

def wayformer(origin,report):
    """Trusted process supplies a fresh custody_i.Origin(keeper). No second reader."""
    cls=type(origin)
    mod=sys.modules[cls.__module__]
    source(CUSTODY,mod)
    require(cls is mod.Origin,'wf-class')
    require(mod.wf is w.wf_modules()[0],'wf-single-package')
    return _job(only_once(origin),fitted,report)

def after_wait(report,returncode):
    """Supervisor only. Pass the actual waited worker exit code. Never infer it from report."""
    require(type(returncode) is int and report['terminal']=='pending-external-exit','wait-once')
    full=report['completed']==[k for k,_ in w.ORDER]
    ok=(returncode==0 and full and not report['failure_class'] and not report['failed_stages']
        and not report['unmeasured'] and not report['sample_misses'] and report.get('resource_error') is None)
    return dict(report,worker_exit=returncode,terminal='ok' if ok else 'incomplete')
