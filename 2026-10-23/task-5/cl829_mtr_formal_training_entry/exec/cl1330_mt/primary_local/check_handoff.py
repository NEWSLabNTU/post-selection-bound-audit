"""Memory-only terminal fixtures for the PC join. No launch or real collection."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import handoff30 as h

idx = h.load('high_order_index')
wire, sha = idx.wire, h.digest
original = Path.read_bytes
files = {}
stamp = '2026-12-24T00:00:00+08:00'
end = sha(b'synthetic-08-close')


def source(path):
    if path in files:
        return files[path]
    if 'synthetic' in path.name or path.name.startswith('closed08_admin30.'):
        raise AssertionError('no real handoff access')
    return original(path)


def terminal():
    origins = json.loads(h.checked(h.MT/'receive08/origins.json', idx.FEED))
    def save(ext, data):
        b = wire(data)
        files[h.MT/'link08prod'/('closed08_admin30.'+ext)] = b
        return sha(b)
    arms = {r: dict(receipt=sha(r.encode())) for r in h.ROLES}
    t = dict(state='ADMIN_CLOSED', run='MT139-CL1311-08-a01', release=False, exit=0,
             start='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27',
             production_only=True, common='UNRESOLVED', science07='NOT_ACCEPTED',
             prior07_C_exit=1, prior07_C_end='UNKNOWN', prior07=origins['07']['receipt'],
             arms=arms, masks=None, gap_bound_checked=True, census_sha=sha(b'counts'), closed=end)
    claim = save('claim', dict(release=False, event=dict(exit=0, arms=arms)))
    rec = dict(release=False, rc=0, sha256={'out':save('out', t)}, closed=end, census=t['census_sha'])
    return save('accepted', dict(run=t['run'], release=False, receipt=rec, claim=claim))


def order(s, live, mismatch=False, missing_nss=False, incomplete=False):
    name, grant = idx.GRANTS[s]
    g = json.loads(h.checked(h.P/name, grant))
    code = h.MT/('order139s'+s)
    cmd = (f"set -eu\ndate -Is\n/usr/bin/python3 -IBS - {s} {g['package']} {grant} <<'END'\n".encode()
           + (code/'collect.py').read_bytes()+b'\nEND\ndate -Is\n')
    buf = [stamp, 'CHAIN 0 EXIT 0 controller_bytes 0']
    def emit(k, data):
        b = wire(data)
        buf.append(f'{k} {sha(b)} {b.decode()}')
        return sha(b)
    arms = {}
    for i, r in enumerate(h.ROLES):
        ns = g['from_ns'] + 10000 + i*100
        active = live and (s=='07' or i==0)
        proof = dict(ready=True, cpu=dict(ready=True), net=32<<30, available=(56 if active else 32)<<30,
                     credit=0, reserved=(24 if active else 0)<<30, free=24000, growth=5844 if active else 0,
                     bytes=24<<30, inodes=50000, c_phase='active' if active else 'returned')
        if active:
            proof.update(last_free_mib=24000,last_c_mib=6444,
                         c_commit=dict(windows=2000,actions=1100000,charged_to=1278746))
        else:
            proof['return_digest']=sha(b'unrelated') if mismatch else end
        if s=='07':
            proof['s08']='between' if active else 'released'
        start=emit(r+' START',dict(seed=s,role=r,proof=proof,ns=ns,parent=1,grant=grant))
        host=sha((s+r).encode())
        buf.append(f'HOST_CHECK_RECEIPT.json {host} pass')
        emit('PRODUCED',dict(windows=5858,actions=148468,host=host))
        stages=[]
        for j,k in enumerate(('produce','verify')):
            event=dict(phase=k,pid=3+j,rc=0,start=ns+1+j*10,end=ns+8+j*10)
            emit(k+'.exit',event)
            stages.append(event)
        part=dict(n=32,top1_flips=0,six_order_flips=0,six_set_flips=0,prob_max_abs=0.)
        for k in ('winner','ordered','all64'):
            part[k+'_gt1mm']=0
            part[k+'_max_abs_m']=0.
        arm=dict(role=r,start=start,release=False,host=host,stages=stages,
                 totals=dict(windows=5858,actions=148468,windows_without_context_object=0,
                             actions_equal_to_the_native_input=5858),
                 pins={k:sha((s+r+k).encode()) for k in ('HEADER.json','LEDGER.jsonl','READBACK.json','RUN_IDENTITY.json')},
                 tail={'all':part,('1_vs_1' if i else '128_vs_31'):part},verification=sha(b'v'),manifest=sha(b'm'))
        if s=='07':
            arm['nss']=sha(('nss'+r).encode())
            kind='mapped_validated' if i else 'unmapped_source_validated'
            if not (missing_nss and i):
                buf.append(f"{r} NSS {kind} {arm['nss']}")
        emit(r+' CLOSED',arm)
        arms[r]=arm
    if not incomplete:
        buf.append('PAIR_CLOSED '+sha(wire(dict(grant=grant,seed=s,release=False,arms=arms))))
    raw=('\n'.join(buf+[stamp,''])).encode()
    status=wire([stamp,stamp,0])
    data={'cmd':b'bash --noprofile --norc -s','input.sha256':sha(cmd).encode(),
          'status':status,'err':b'','out':raw}
    for ext,b in data.items():
        files[h.MT/'link08prod'/f'order139s{s}_collect{s}_synthetic.{ext}']=b
    return 'synthetic',sha(raw),sha(status)


def check():
    accepted=terminal()
    for live in (True,False):
        seven,eight=order('07',live),order('08',live)
        bundle=h.receive(accepted,seven,eight)
        for seed in (20261006,20261007,20261008):
            b=h.binding(bundle,sha(wire(bundle)),seed,sha(b'index'))
            assert b.counts==(5858,3150786,148468) and b.O!=b.O_CERT
        assert bundle['C07_exit']==1 and bundle['C07_end']=='UNKNOWN' and not bundle['read_permit']
        print('independent S07 + S08, 06 retained, three bindings PASS', 'during C' if live else 'after C')
    for seed,kw in [('08',dict(mismatch=True)),('07',dict(mismatch=True)),
                    ('07',dict(missing_nss=True)),('08',dict(incomplete=True))]:
        try:
            h.receive(accepted,order('07',False,**(kw if seed=='07' else {})),
                      order('08',False,**(kw if seed=='08' else {})))
        except (ValueError,KeyError):
            print('rejected',seed,next(iter(kw)))
        else:
            raise AssertionError('accepted invalid closure')


if __name__=='__main__':
    with patch.object(Path,'read_bytes',source):
        check()
