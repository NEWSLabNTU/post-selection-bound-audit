"""Offline administrative cross-check for the unique original a03 exit. No dispatch or grants."""
from pathlib import Path
import hashlib, json, math, re, sys
from datetime import datetime

HERE = Path(__file__).resolve().parent
T = HERE.parents[1]
ROOT = T / 'cl1329_keyan11/newnum/a03/r2'
PC = ROOT / 'e9_a03'
EVENT = PC / 'event'
LOG = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
SEEDS = (20261006, 20261007, 20261008)
ATTEMPT = 'DenseTNT-CL1329-E9-a03'
PERMIT = 'ce2063cf17dbb5bd2402b8558d38c0a33f1d83ce9d41c3c3da6380e580b1b98e'
GRANT = '1013d44cafa6e16bf7f63d37e69963d5c9036cdb5d7c46f1b8a77d69fed26600'
SESSION = '2297fb79da16636e0702048fcab74ec7bdad8b4c0ec70cf2250960b5e904d5f2'
PLAN = '55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
PID = 3654495

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def h(raw):
    return hashlib.sha256(raw).hexdigest()

def wire(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()

def pinned(p, digest):
    b = p.read_bytes()
    require(h(b) == digest, p.name)
    return b

def sequence():
    rows = pinned(ROOT/'numeric_a03/k6r3/GROUPS_CL1318.tsv', PLAN).decode().splitlines()
    q = []
    for row in rows[1:]:
        tag, stream, j, axis, level, brk, base, _ = row.split('\t')
        require(tag == '.'.join([stream,j,axis,level,brk]) and base == stream+'.'+j+'.P0.0.0','axes')
        q.append((int(j),axis,int(level),int(brk)))
    require(len(q) == len(set(q)) == 107, '107 groups')
    return sorted(q,key=lambda k:(k[0] or 20,k[3],k[1],k[2]))

def original():
    pinned(HERE/'DELEGATED_K6_RETURN.txt','5ef0fd9fdc10334a38677422adfb8724a3a858fbd22afdbca719d157dfb2f96f')
    pinned(PC/'pc24.py','312995b950b8abacd2f9aed8e1a15e23ecfc52f85edcec2a3fdc01b4ec9c2dcd')
    pinned(PC/'admin24.py','03f18f841bc7021b1c4f0500d53b71ed34190dd2b0ed45dc1bc4f7afaf913fed')
    pinned(ROOT/'numeric_a03/runtime24.py','fbf82aff2d98c15189101e8e6baf15381e060b5c58673944025cb2bb03505a6c')
    pinned(ROOT/'numeric_a03/k6r3/series19.py','2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f')
    u = json.loads(pinned(ROOT/'stage_a03.json',PERMIT))
    pinned(EVENT/'permit.json',PERMIT)
    g = json.loads(pinned(ROOT/'grant_a03.json',GRANT))
    go = json.loads(pinned(EVENT/'issue.json','f533aef52e9ba4321488386e63c5dea2bc4745aa2c585682f3f78667d3be3c8a'))
    sess = json.loads(pinned(EVENT/'stage241.json',SESSION))
    detach = json.loads(pinned(EVENT/'detach241.json','a8139e318ad52c1a8bbb25cd6dd13c4ecb23f0238a7667ad519c51d80bef91d0'))
    require(go['grant']==GRANT and g['sessions']['241']==SESSION and sess['host']=='241','original session')
    require(all(g[k]==sess[k]==v for k,v in u.items()),'scope or identity drift')
    require(u['scope']=='E9' and u['attempt']==ATTEMPT and detach['pid']==PID, 'E9')
    status = pinned(LOG/'10319_10.4.42.241/stdout.txt','6bd82a0897ebbf04aad8861f037b3b4c93b9fc5dbfc20f5e76d6d2378a87c371')
    mark = json.loads(status.splitlines()[7].split(b' ',4)[4])
    require(mark['pid']==PID and mark['choice']=='full107' and detach['at'] < mark['at_ns'] < g['expires_ns'], 'budget decision')
    return g,mark,sequence()

def verify_exit(doc, g, mark):
    b = doc['budget']
    require(b==dict(budget=mark['receipt'],release=False,groups=107,choice='full107') and b['release'] is False,'budget')
    z=doc['exit']
    require(z['pid']==PID and z['event']==SESSION and type(z['rc']) is int and z['rc']==0,'worker exit')
    argv=['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','-IB',
          '/home/thsxw/womd_recv_v1/DenseTNT_CL1329_E9_a03/code/worker24.py','241',SESSION]
    require(z['argv']==h(wire(argv)),'original worker')
    require(re.fullmatch('[a-f0-9]{64}',z['returned']) and z['when']>mark['at_ns'], 'returned')
    require(all(type(z[k]) is int and z[k]>0 for k in ('elapsed_ns','maxrss_kib','outer')), 'observed resources')
    require(all(math.isfinite(z[k]) and z[k]>=0 for k in ('user_s','system_s')), 'cpu')
    require(z['when']<g['terminal_by']*10**9, 'terminal deadline')
    return dict(pid=PID,elapsed_ns=z['elapsed_ns'],peak_kib=z['maxrss_kib'],returned=z['returned'],
                budget=b['budget'],release=False)

def terminal_snapshot(data,g,mark):
    """Input from the existing administrative request only. Missing terminal data cannot issue anything."""
    lines=data.decode('utf-8').splitlines()
    def unique(prefix):
        found=[s[len(prefix):] for s in lines if s.startswith(prefix)]
        require(len(found)==1, prefix)
        return found[0].strip()
    require(unique('A03_STATE ')=='ENDED' and unique('GROUP_MARKERS ')=='107','not ended')
    require(unique('PROCESS ')==str(PID)+' is gone','worker not confirmed gone')
    for key in ('fault','leg-fault','terminal-fault-a03'):
        require(unique('MARK '+key+' ')=='-','failure marker')
    require(re.fullmatch(r'\d\d-\d\d \d\d:\d\d:\d\d',unique('MARK returned ')), 'return marker')
    def obj(key):
        date,clock,payload=unique('MARK '+key+' ').split(' ',2)
        require(re.fullmatch(r'\d\d-\d\d \d\d:\d\d:\d\d',date+' '+clock), 'receipt date')
        return json.loads(payload)
    require(obj('decision-time')==mark,'wrong budget')
    doc=dict(exit=obj('outer'),budget=obj('budget-close'))
    verify_exit(doc,g,mark)
    return doc

def prior_terminal(number,meta_sha):
    g,mark,_=original()
    require(re.fullmatch(r'[0-9]{5}',number),'source log')
    p=LOG/(number+'_10.4.42.241')
    m=json.loads(pinned(p/'meta.json',meta_sha))
    require(m['n']==int(number) and m['rc']==0 and m['host']=='10.4.42.241','site')
    require(m['request_sha256']=='bbb426231b32ae3b76fc01df578ad57435b54f22ea48bb8ed79eabb1778ad515','source command')
    require(not pinned(p/'stderr.txt',m['stderr_sha256']),'status error')
    return terminal_snapshot(pinned(p/'stdout.txt',m['stdout_sha256']),g,mark)

def received(number,meta_sha,receipt_sha):
    g,mark,_ = original()
    require(re.fullmatch(r'[0-9]{5}',number), 'receipt ID')
    p = LOG/(number+'_10.4.42.241')
    m = json.loads(pinned(p/'meta.json',meta_sha))
    require(m['host']=='10.4.42.241' and m['n']==int(number) and m['rc']==0, 'transport')
    require(datetime.fromisoformat(m['start']).timestamp() < g['terminal_by'], 'command deadline')
    pinned(EVENT/'exit241.sh',m['request_sha256'])
    require(not pinned(p/'stderr.txt',m['stderr_sha256']), 'transport error')
    out = pinned(p/'stdout.txt',m['stdout_sha256'])
    [raw] = [line[9:] for line in out.splitlines() if line.startswith(b'E9_ADMIN ')]
    require(pinned(EVENT/'exit241.json',receipt_sha)==raw and wire(json.loads(raw))==raw, 'custodian receipt')
    return verify_exit(json.loads(raw),g,mark)

RETURN = T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/return03'
RETURN_CODE = {
    'custody03.py':'ffdebcef9a4ab3130c38c50f5e6fb262161a9a1a8942b4d866219406c117edf3',
    'domain03.py':'f1837025c9a259c50c95e245ae0c5f5b4f86c37782bd9dc7db0c59573fdd1a76',
    'project03.py':'634a23c0e2d317d71b0bc47bc1bf277e687f53e821ee94fab4409b97911276dd',
}
CFG='3f1923b4c7bb12eb12a6a68b015499b4e84555a59bacb2fc0127bf722a350a1e'
GO='f533aef52e9ba4321488386e63c5dea2bc4745aa2c585682f3f78667d3be3c8a'

def projection_request(exit_sha):
    """Compute expected request hash only. No dispatch, event write or server access."""
    require(re.fullmatch('[a-f0-9]{64}',exit_sha),'exit hash')
    src={k:pinned(RETURN/k,v) for k,v in RETURN_CODE.items()}
    plan=pinned(ROOT/'numeric_a03/k6r3/GROUPS_CL1318.tsv',PLAN)
    tail=("\ntry:\n    result=restricted_once("+repr(exit_sha)+","+repr(plan)+")\n"
          "    print('K6_PROJECTION',wire(result).decode())\n"
          "except BaseException:\n    raise SystemExit('HOLD K6 projection') from None\n")
    return h(b"set -eu\nulimit -c 0\n/usr/bin/python3 -IB - <<'K6DONE'\n"+
             src['project03.py']+b'\n'+src['domain03.py']+tail.encode()+b'K6DONE\n')

def assess(v,doc,mark,seq):
    """Cross-check the authorised PC fields. No automatic scientific verdict."""
    require(v['attempt']==ATTEMPT and v['session']==SESSION and v['go']==GO and
            v['configuration']==CFG and v['exit_sha']==h(wire(doc)), 'exit link')
    require(v['order']==PLAN and v['ordered'] is True and v['release'] is v['certified'] is False, 'scope')
    digests=v['hashes']
    require(set(digests)=={'restricted','budget'}|{'close-'+str(s) for s in SEEDS}|
            {'group-%03d'%k for k in range(107)}, 'complete hash set')
    require(all(re.fullmatch('[a-f0-9]{64}',s) for s in digests.values()),'digest syntax')
    require(digests['budget']==doc['budget']['budget']==mark['receipt'], 'identical budget')
    expected_timing=('first_seconds','init_seconds','group_seconds','estimate_seconds','peak_kib')
    require(v['timing']=={k:mark[k] for k in expected_timing}, 'budget measurement')
    require(v['outer']=={k:doc['exit'][k] for k in ('elapsed_ns','maxrss_kib','when')}, 'outer timing')
    rows=v['passing']
    require(len(rows)==len(seq)==107,'support count')
    for r in rows:
        require(type(r)==list and all(type(s)==int for s in r) and r==[s for s in SEEDS if s in r], 'support')
    changed=[i for i,r in enumerate(rows) if r!=rows[0]]
    joint=not changed and len(rows[0])>=2
    require(v['same'] is (not changed) and v['joint_support'] is joint, 'joint support drift')
    supports=[[s] for s in SEEDS]+([rows[0]] if joint else [])
    diagnostics=v['diagnostics']
    require([(z['support'],z['view']) for z in diagnostics]==
            [(s,w) for s in supports for w in ('F0-29','F0-36-weight6')], 'support-view coverage')
    cov=v['coverage']
    require(set(cov)=={'oracle_agrees','faults_covered','cv_both'} and
            all(type(x)==bool for x in cov.values()),'coverage flags')
    faults='physical fold views sign arms native draw pool failed report'.split()
    require(v['fault_set_if_covered']==(faults if cov['faults_covered'] else None) and
            v['cv_set_if_covered']==(['joint','seed only'] if cov['cv_both'] else None),'code binding')
    issues=0
    for z in diagnostics:
        require(z['release'] is False and z['implementation_disagreement'] is (not cov['oracle_agrees'])
                and z['missing_coverage'] is (not (cov['cv_both'] and cov['faults_covered'])), 'coverage conflict')
        require(set(z['anchors'])==set(z['by_anchor'])=={'P1a','P1b','P2'},'anchor names')
        for name,anchor in z['anchors'].items():
            require(anchor['certified'] is False and len(anchor['matched'])==3 and len(anchor['effective19'])==19
                    and len(anchor['grid'])==4 and all(len(row)==3 for row in anchor['grid']), 'anchor coverage')
            issues+=len(z['by_anchor'][name])
    return dict(groups=len(seq),same=not changed,joint_support=joint,coverage=cov,diagnostic_flags=issues,
                elapsed_ns=v['outer']['elapsed_ns'],maxrss_kib=v['outer']['maxrss_kib'],release=False,
                certified=False,review_required=True)

def projection(exit_id,exit_meta,exit_sha,num,meta_sha,out_sha):
    received(exit_id,exit_meta,exit_sha)
    doc=json.loads(pinned(EVENT/'exit241.json',exit_sha))
    _,mark,q=original()
    require(re.fullmatch('[0-9]{5}',num) and int(num)>int(exit_id), 'projection ordering')
    p=LOG/(num+'_10.4.42.241')
    m=json.loads(pinned(p/'meta.json',meta_sha))
    require(m['host']=='10.4.42.241' and m['n']==int(num) and m['rc']==0, 'projection site')
    require(m['request_sha256']==projection_request(exit_sha),'projection command')
    pinned(RETURN/'read241.sh',m['request_sha256'])
    require(not pinned(p/'stderr.txt',m['stderr_sha256']), 'projection transport')
    raw=pinned(RETURN/'receipt.json',out_sha)
    require(pinned(p/'stdout.txt',m['stdout_sha256'])==b'K6_PROJECTION '+raw+b'\n','projection bytes')
    obj=json.loads(raw)
    require(raw==wire(obj),'canonical projection')
    return assess(obj,doc,mark,q)

if __name__=='__main__':
    if sys.argv[1:]==['binding']:
        g,m,q=original()
        print('bindings only',len(q),m['choice'],g['terminal_by'],'no exit or release')
    elif sys.argv[1:2]==['terminal']:
        print(wire(prior_terminal(*sys.argv[2:])).decode())
    elif sys.argv[1:2]==['project']:
        print(wire(projection(*sys.argv[2:])).decode())
    else:
        print(wire(received(*sys.argv[1:])).decode())
