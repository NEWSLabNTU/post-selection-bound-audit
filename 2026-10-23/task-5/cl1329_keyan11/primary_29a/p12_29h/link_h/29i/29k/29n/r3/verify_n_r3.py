from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3231": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3483": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py",
  "7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219"
 ],
 "3484": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_fields_j.py",
  "0ce46d6d774e7a65616c31216834ee89346104037bdd7a6e49219a560759aae1"
 ],
 "4106": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py",
  "1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9"
 ],
 "4107": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "4110": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "4112": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/primitives.py",
  "dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb"
 ],
 "4113": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/r9_input.py",
  "421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb"
 ],
 "4118": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "4120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4130": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py",
  "321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422"
 ],
 "4140": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py",
  "520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e"
 ],
 "4141": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py",
  "a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"
 ],
 "4143": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py",
  "5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"
 ],
 "4144": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "4145": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl245_core.py",
  "d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"
 ],
 "4146": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl248_core.py",
  "2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"
 ],
 "4147": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl253_core.py",
  "e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"
 ],
 "4148": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py",
  "1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"
 ],
 "4149": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/analysis_core.py",
  "7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267"
 ],
 "4150": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "4151": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py",
  "00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"
 ],
 "4157": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "4159": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/toy_n_r2.py",
  "ae2fabfb99c1cabb240aa1515cd33d85a8ca73780f14478a816b8a316d4be7ce"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,subprocess,os
from dataclasses import replace
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[key]='1'
sys.path[:0]=[str(D),str(D.parent),str(D.parent/"r2")]
def rejected(k,call,want):
    try:call()
    except ValueError as e:got=str(e)
    else:got='accepted'
    ck(k,got,want)
class Cut(Exception):pass

def exercise(name):
    import link_n as n
    ctx=n.load(name)
    from toy_n_r2 import toy
    import fit_n_r3 as fit
    f=ctx.job.f
    np=f.np
    p,v=toy(ctx)
    new,expected=n.adapt(ctx,p,v)
    ck('unchanged tensors '+name,(new.cell.records is p.cell.records,new.s0 is p.s0,new.menus is p.menus,
         expected.columns==f.ndp.COLUMNS,expected.axis==v.axis,expected.pins==v.pins),(True,)*6)
    rejected('label swap',lambda:n.adapt(ctx,p,replace(v,columns=v.columns[::-1])),'view')
    rejected('wrong anchor',lambda:n.adapt(ctx,p,replace(v,pins=v.pins[::-1])),'view')
    ck('two imports',ctx.reader.r9 is f.ndp.r9,name=='NDPNet')
    report={}
    use=[]
    def take():
        use.append(1)
        return p,v
    def first(src,bank):
        ck('shared cell',src.cell.name,name)
        target=np.stack([z for k,pin,z in bank])
        ck('generated both',np.array_equal(target,f.w.rounded(src.s0+src.e+src.A+src.B)*1000.),True)
        packs=list(f.stream(src.cell,bank,fit.teacher(src,bank)))
        ck('order',[(j,a) for j,a,q in packs],[(j,a) for j in range(3) for a in range(5)])
        ck('same target',all(q.target_mm is packs[0][2].target_mm and not q.target_mm.flags.writeable for j,a,q in packs),True)
        ck('support, folds, first winner',all(len(q.test_idx)==2 and len(q.train_idx)==8 and
             (q.arms['S'].position[:10]==32).all() and q.arms['S'].position[-1]==-1 for j,a,q in packs),True)
        q=packs[0][2]
        for k,bad,want in [('target_mm',target+1.,'target'),('outer',2,'sequence'),('test',q.keep,'fold')]:
            other=n.NS(**dict(vars(q),**{k:bad}))
            rejected('packet '+k,lambda:f.check(src.cell,bank,other,0,0),want)
        rejected('missing W3',lambda:ctx.job.distinct({'fine_W':0}),'two-W-fields')
        rejected('missing fine_W',lambda:ctx.job.distinct({'W3':0}),'two-W-fields')
        # Exactly one real consumer fold. The next packet boundary deliberately stops this test.
        rec,trace=ctx.job.pkt.fold_records(src.cell,bank,q,0,0,f.draw29(),f.check)
        ck('two fields on two held rows',[(i,'fine_W' in r.loss,'W3' in r.loss) for i,r in rec.items()],[(0,True,True),(5,True,True)])
        for i,r in rec.items():
            ctx.job.distinct(r.loss)
            ck('shared target pointer '+str(i),r.window.target is bank[i][2],True)
        ck('student trace',len(trace.student),5)
        raise Cut()
        yield
    try:n.execute(ctx,lambda run:run(take),first,report)
    except Cut: stop='at-consumer'
    else:stop='did-not-stop'
    ck('increment boundary',(stop,use,report['failure_class'],report['completed']),('at-consumer',[1],'Cut',[]))
    ck('real stages',set(report['stages']),{'read','project-and-draw','total','AB/generate','AB/fit-combine'})
    ck('pre-cut timing',all(v['seconds'] is not None and v['tree_peak_rss_bytes']>0 for v in report['stages'].values()),True)
    print('artificial only',name,'expected timing record observed',[(k,v['seconds'],v['tree_peak_rss_bytes']) for k,v in report['stages'].items()])
    print('RESULT: PASS')

if __name__=='__main__':
    if len(sys.argv)>1:exercise(sys.argv[1])
    else:
        for k in ref:raw(k)
        import link_n as n
        for name in n.NAMES:
            run=subprocess.run([sys.executable,'-IB','-X','utf8',str(Path(__file__).resolve()),name],check=False)
            ck('actual local exercise '+name,run.returncode,0)
            path=D.parent/'r2'/'toy_n_r2.py'
            digest=ref['4159'][1]
            rejected('bad worker binding',lambda:n.supervise(name,path,'0'*64),'software-toy_n_r2.py')
            got=n.supervise(name,path,digest)
            ck('real exit and meter projection '+name,(got['terminal'],got['worker_exit'],len(got['stages'])),
               ('ok',0,19) if name=='NDPNet' else ('incomplete',1,19))
            ck('private marker', 'must-stay-private' in str(got),False)
            ck('only administrative fields',set(got),{'stages','terminal','worker_exit','sample_misses','unmeasured','failed_stages'})
        for k in ref:raw(k)
        print('RESULT: PASS')
