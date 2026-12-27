"""CL1135. Local identity checks only. Never resolve a path from a server configuration."""
from pathlib import Path, PurePosixPath
import hashlib, json, re, sys, tarfile
O = Path(__file__).resolve().parent
T = O.parents[1]
P = T/'cl1005_multi_object_autobot_dev'/'womd_port'
R = T/'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
Q = O.parent/'REVIEW_REQUEST_CL1135_MULTIOBJ_WOMD_WALK_r2.md'
def sha(x):
    return hashlib.sha256(x if isinstance(x,bytes) else x.read_bytes()).hexdigest()
def read(x):
    return x.read_text(encoding='utf-8').splitlines()
def check(k,w,g):
    print(k,'expected',w,'observed',g,'MATCH' if w==g else 'MISMATCH',flush=True)
    if w!=g:
        raise SystemExit(1)
def audit():
    print('source script',sha(Path(__file__)))
    receipt=O.parent/('CLAIMS_'+Q.stem+'.txt')
    a=read(receipt)
    check('request.user',sys.argv[1],sha(Q))
    check('receipt.digest','draft sha256 after fill: '+sha(Q),a[1])
    check('receipt.end','RESULT: PASS',a[-1])
    docs={}
    for s in read(Q):
        if not re.match(r'^C\d+ \| ',s):
            continue
        cid,kind,where,*rest=s.split(' | ')
        p=T/where[3:]
        docs[cid]=p
        if kind=='sha':
            check(cid+' '+p.name,rest[0],sha(p))
        else:
            check(cid+' '+p.name,True,rest[1].split('"')[1] in read(p)[int(rest[0])-1])
    report=read(docs['C01'])
    def ref(n):
        return re.findall('[a-f0-9]{64}',report[n-1])[-1]
    v=P/'results/v4'
    for mode,line in [('real',55),('standin',56)]:
        path=v/'cfg_v4'/('config_'+mode+'.json')
        check(path.name,ref(line),sha(path))
    cfg=json.loads((v/'cfg_v4/config_real.json').read_bytes())
    check('design',sha(docs['C08']),cfg['design_sha256'])
    with tarfile.open(docs['C02'],'r:') as tar:
        for name,want in sorted(cfg['code'].items()):
            check('local/'+name,want,sha(P/'code'/name))
            items=[m for m in tar.getmembers() if m.isfile() and PurePosixPath(m.name).name==name]
            check('archive_count/'+name,1,len(items))
            check('v4/'+name,want,sha(tar.extractfile(items[0]).read()))
    for name,line in [('free_v4/FREE.json',269),('BATCH_EFFECT_v4.json',270),
                      ('rehearsal_v4/REHEARSAL_child_full.json',271),
                      ('rehearsal_v4_child_b/REHEARSAL_child.json',272),
                      ('rehearsal_v4/REHEARSAL_child_dead_fallback_k1_label_fails_log_release.json',273),
                      ('rehearsal_v4/RECOMPUTE_20261007.json',274)]:
        check(name,ref(line),sha(v/name))
    check('PREFLIGHT.json',ref(276),sha(P/'results/preflight_v4_a/PREFLIGHT.json'))
    check('free receipt',cfg['free_receipt'][1],sha(v/'free_v4/FREE.json'))
    free=json.loads((v/'free_v4/FREE.json').read_bytes())
    for seed,entry in sorted(free['seeds'].items()):
        check('RANDDEL receipt vs config '+seed,entry['randdel_sha256'],cfg['free'][seed][1])
        check('checkpoint '+seed,entry['child']['checkpoint_sha256'],cfg['child']['seeds'][seed]['checkpoint_sha256'])
        check('free '+seed,(cfg['cache']['expected_n'],0,True),(entry['scenes'],entry['scenes_over_tol'],entry['pass']))
    print('reader PC only, no deployment comparison or tree traversal')
    for name in ('provider','arms','seed_main','environment','preflight','census','draws','inputs','release','item12','readings'):
        print(name+'.py',sha(R/'womdr'/(name+'.py')))
    print('RESULT: PASS')
if __name__=='__main__':
    folder=O/'records'
    folder.mkdir(exist_ok=True)
    with (folder/'identity.txt').open('x',encoding='utf-8') as f:
        sys.stdout=f
        audit()

