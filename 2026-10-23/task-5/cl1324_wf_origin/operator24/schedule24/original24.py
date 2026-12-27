"""241 registrar callback only. No CLI, authority creation or scheduler loop."""
import hashlib
import json
import os
import stat
import sys
import time
import types
from pathlib import Path

HOME = Path('/home/thsxw')
LINK = HOME / 'WF_O_LINK24'
RUN = 'WF-O-CL1307-a01'
COORD = '01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
OP = '01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
HOST = 'newslab-server-241'
GPU = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
OWNER = 'd122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd'
MAN = 'ada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976'
PREP = '2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0'
REG = '268392968dcac2bd166c2daad269da563fec6fdc3a5b773429ad78f0c87c67d5'
READY = 'b05445bc83edebc55f64d3eb84fb62bec45a6959e6071d30dd80c14c8daf02d7'
LAYOUT = '97734880ad04bb5ae60c679af2c38fd23ce7f8ccff2126d015d970a84485b150'
SEND = 'c9de0997c4563aeeb50d5fe2959d5e6545069cc1dbf6f56458b0e8881acf281d'
EVENT = 'a5b34407abb5645df633c70458101667fb0ba4777b92e644620a2bda966ce54b'
OFF = 'cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49'
PRIOR = dict(owner='b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5',
             request='ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec',
             claims='1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0',
             rule='0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be',
             rule_claims='b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e')
MTR = set('F_readback C_readback F_exit C_exit full_accept accept32 release'.split())
ORDER = set('order code independent restricted_output site'.split())
COMMON = set('review pc_off slot custody peaks runtime operator isolation'.split())
FIELDS = set(('decision issuer exclusive pc_disabled downstream_release review reviewed_manifest '
              'from_ns until_ns release_ns priority accepted rc windows hp seconds budget').split())


def need(x):
    if not x:
        raise RuntimeError('WF-O retain original number and scheduler exclusion')


def sha(b):
    need(type(b) is bytes and b)
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()


def amounts(x, keys, zeros=()):
    need(type(x) is dict and set(x) == set(keys.split()))
    need(all(type(v) is int and (v >= 0 if k in zeros else v > 0) for k, v in x.items()))


def project(facts, originals):
    """Canonical unsigned projection for the original adjudicator. Never an anchor."""
    need(type(facts) is dict and set(facts) == FIELDS and type(originals) is dict)
    f = json.loads(wire(facts))
    need(f['issuer'] == 'server-241' and f['decision'] == 'APPROVED_ONCE')
    need(f['exclusive'] is True and f['pc_disabled'] is True and f['downstream_release'] is False)
    need(f['review'] == 'PASS' and f['reviewed_manifest'] == MAN)
    need(wire(f['rc']) == wire(dict(F=0, C=0)) and type(f['windows']) is int and f['windows'] == 32)
    accepted = f['accepted']
    need(type(accepted) is dict and set(accepted) == MTR | ORDER | {'private','limits','operator','runtime','unused'})
    need(all(v is True for v in accepted.values()))
    mode = f['priority']
    hp = f['hp']
    keys = COMMON | MTR | ORDER
    if mode == 'AFTER_HP07':
        keys |= {'hp_finished', 'hp_release'}
        expected = dict(finished=True, released=True)
    elif mode == 'WF_O_FIRST':
        expected = dict(ready=True, before_H=True, handover=True, only_O_missing=True)
    else:
        need(mode == 'CLEARED_GAP')
        expected = dict(ready=False, before_H=True, handover=True, no_delay=True)
    need(wire(hp) == wire(expected) and set(originals) == keys)
    pins = {k:sha(v) for k,v in originals.items()}
    need(pins['pc_off'] == OFF)
    b, s = f['budget'], f['seconds']
    amounts(b, 'disk memory inodes fd other_ram other_disk other_inodes reserve seconds',
            ('other_ram','other_disk','other_inodes'))
    amounts(s, 'load forward readback io handover gap')
    need(b['disk'] >= 10*2**30 and b['inodes'] >= 18000)
    need(sum(s.values()) - s['gap'] <= b['seconds'] <= s['gap'])
    need(all(type(f[k]) is int and f[k] > 0 for k in ('from_ns','until_ns','release_ns')))
    need(max(f['from_ns'], f['release_ns']) + b['seconds']*10**9 < f['until_ns'])
    return wire(dict(f, host=HOST, release_host=HOST, run=RUN, gpu=GPU, owner=OWNER,
                     op=OP, registrar24=COORD, registration=REG, ready24=READY, prepared=PREP,
                     manifest=MAN, prior=PRIOR, owner23='68e35102bbe03686a1a1f65547908ad7f3c674613713f0a3be27f6d5cc38c3a0',
                     entry='1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f',
                     proofs=pins, arm_receipts={k:pins[k] for k in MTR}))


def sender():
    p = LINK/'code'/'send24.py'
    a = p.lstat()
    need(p.resolve(strict=True) == p and stat.S_ISREG(a.st_mode) and stat.S_IMODE(a.st_mode) == 0o600)
    need(a.st_uid == os.getuid() == 1000090 and a.st_nlink == 1)
    raw = p.read_bytes()
    need(sha(raw) == SEND)
    m = types.ModuleType('_original_send24')
    exec(compile(raw, str(p), 'exec', dont_inherit=True), vars(m))
    m.harden()
    layout = m.check_code(LAYOUT)
    need(layout['event241.py'] == EVENT and layout['send24.py'] == SEND)
    need(m.pane(False) == os.getpid() and os.environ['TMUX'].split(',')[1] == '503573')
    ready = m.parse(m.exact(m.STATE/'READY', READY))
    who = ready['physical']
    need(ready['registration'] == REG and who['pid'] == 503574 and who['tick'] == 14415758)
    need(m.physical(who['pid'], True, LAYOUT) == who)
    m.check_reg(REG, who, layout['wf_main.py'])
    m.exact(HOME/'WF_CL1324'/'MANIFEST.json', MAN)
    m.exact(m.ORIG/'prepared.json', PREP)
    return m


def clear(m, before):
    paths = [m.STATE/'COORD_HOLD', m.STATE/'WF_HOLD', m.ORIG/'O.HOLD',
             HOME/(RUN+'.server23')/'HOLD.json']
    if before:
        paths.extend(m.STATE/k for k in ('COORD_INTENT','COMMITMENT','DELIVERY','WF_RETURN',
                                         'COORD_RETURN','COORD_WAIT','COORD_SIGNED'))
        paths.extend(HOME/(RUN+k) for k in ('','.entry','.grant.json','.occupied24','.issue23','.server23'))
        paths.extend((HOME/'WF_O_CL1306', m.ORIG/'O.event', m.ORIG/'O.handover.json'))
    need(not any(os.path.lexists(p) for p in paths))


def reconcile(m, anchor, d, result):
    def get(p,h):
        return m.parse(m.exact(p,h))
    clear(m, False)
    need(set(result) == {'sender_wait','coord_return','received','handover'})
    wait = get(m.STATE/'COORD_WAIT',result['sender_wait'])
    cr = get(m.STATE/'COORD_RETURN',result['coord_return'])
    wr = get(m.STATE/'WF_RETURN',cr['receipt'])
    channel = wr['channel']
    need(wait['anchor'] == sha(anchor) and type(wait['rc']) is int and wait['rc'] == 0)
    need(channel['producer']['pid'] == wait['pid'] and channel['producer']['leader'] == os.getpid())
    need(channel['operator'] == get(m.STATE/'READY',READY)['physical'])
    need(channel['registration'] == REG and channel['ready'] == READY)
    need(wr['result'] == cr['result'] == {k:result[k] for k in ('received','handover')})
    h = get(m.ORIG/'O.handover.json',result['handover'])
    box = HOME/(RUN+'.server23')
    r = get(box/'received.json',result['received'])
    lock = get(HOME/(RUN+'.occupied24'),h['lock'])
    pin = sha(wire(d))
    need(get(m.ORIG/'O.event'/'authority.json',pin) == d)
    need(h['authority'] == lock['authority'] == pin and h['received'] == result['received'])
    need(h['priority'] == d['priority'] and h['order'] == d['proofs']['order'])
    need(h['gpu']['apps'] == [] and h['gpu']['info'][1] == lock['gpu'] == GPU)
    need(h['downstream_release'] is False and r['downstream_release'] is False)
    need(lock['slot'] == d['proofs']['slot'] and lock['until'] == d['until_ns'])
    need(r['o_priority']['mtr06_release'] == d['proofs']['release'])
    need(r['o_priority']['pc_prerecord'] == lock['pre'])
    w, pins = r['o_wait'], r['o_pins']
    need(w['run'] == RUN and w['grant'] == pins['grant'] == lock['grant'])
    need(set(pins) == {'grant','intent','complete'} |
         {'%02d_%s'%(i,k) for i in range(6) for k in ('start','pid','claim','commit','raw','exit')})
    need(all(m.digest(v) for v in pins.values()))
    shell = get(box/'shell.json',w['shell_wait'])
    raw = m.exact(box/'raw.log',w['outer_wait']).splitlines()
    need(shell['grant'] == w['grant'] and shell['rc'] == w['shell_rc'] == w['outer_rc'] == 0)
    need([x for x in raw if x.startswith(b'RAW_OUTER_EXIT ')] == [raw[-1]])
    need(raw[-1].split()[:2] == [b'RAW_OUTER_EXIT', b'0'])
    steps = [x[4:] for x in raw if x.startswith(b'RAW ')]
    need(len(steps) == 6)
    pids = set()
    for i,line in enumerate(steps):
        x = json.loads(line)
        need(wire(x).rstrip(b'\n') == line and sha(wire(x)) == pins['%02d_raw'%i])
        need((x['step'],x['seed'],x['job'],x['rc']) ==
             (i,20261006+i//2,('ORDER','REREAD')[i%2],0))
        need(type(x['pid']) is int and x['pid'] > 1 and x['pid'] not in pids)
        pids.add(x['pid'])
        need(sha(wire(dict(x,commit=pins['%02d_commit'%i]))) == pins['%02d_exit'%i])
    need(d['from_ns'] <= lock['at'] <= shell['at'] <= r['at'] <= h['at'] <=
         wr['at'] <= cr['at'] <= wait['at'] <= time.time_ns() < d['until_ns'])
    return wire(dict(role=COORD, operator=OP, run=RUN, owner=OWNER, gpu=GPU, registration=REG,
                     producer=channel['producer'], receiver=channel['operator'], priority=h['priority'],
                     ready=READY, layout=LAYOUT, anchor=sha(anchor), decision=pin, slot=lock['slot'],
                     order=h['order'], release=d['proofs']['release'], lock=h['lock'], grant=w['grant'],
                     wf_return=cr['receipt'], verified=result, pins=sha(wire(pins)), waits=w,
                     exits=[pins['%02d_exit'%i] for i in range(6)], completed_ns=h['at'],
                     status='O_RECEIVED_ONLY', downstream_release=False))


def on_release(lease, authenticated_anchor, decision, originals, sign_once, verify_signed):
    """Called synchronously once by the original trusted coordinator pane.
    Any exception keeps the attempt and external exclusion locked, even after
    an observed O return. No fallback or authority reconstructed from bytes.
    """
    pid = os.getpid()
    need(sys.platform == 'linux' and lease.parent == pid and lease.authority == COORD)
    need(type(lease.until_ns) is int and callable(lease.confirmed))
    need(callable(sign_once) and callable(verify_signed))
    need(type(decision) is bytes and type(originals) is dict)
    records = originals.copy()
    d = json.loads(decision)
    need(project({k:d[k] for k in FIELDS},records) == decision)
    m = sender()
    clear(m, True)
    # Authority supplies an independently approved anchor, never one derived here.
    anchor = authenticated_anchor
    need(type(anchor) is bytes)
    a = m.parse(anchor)
    need(set(a) == {'authority','run','registration','ready','decision','release','slot','order'})
    need(a['authority'] == COORD and a['run'] == RUN)
    need(a['decision'] == sha(decision) and a['registration'] == REG and a['ready'] == READY)
    for k in ('slot','order','release'):
        need(a[k] == d['proofs'][k])
    need(d['until_ns'] <= lease.until_ns)
    need(lease.confirmed(RUN,OWNER,d['proofs']['site'],a['slot']) is True)
    clear(m, True)
    now = time.time_ns()
    need(os.getpid() == pid and max(d['from_ns'], d['release_ns']) <= now)
    need(now + d['budget']['seconds']*10**9 < d['until_ns'])
    result = m.deliver_once(LAYOUT, anchor, decision, records)
    need(os.getpid() == pid and lease.parent == pid and lease.authority == COORD)
    body = reconcile(m, anchor, d, result)
    need(time.time_ns() < d['until_ns'] <= lease.until_ns)
    # Original administrative endorsement only. No private signing material here.
    signed = sign_once(lease, body)
    need(type(signed) is bytes and signed and signed != body)
    envelope = dict(body=m.parse(body), endorsement=m.base64.b64encode(signed).decode('ascii'))
    pin = m.publish('COORD_SIGNED',envelope)
    saved = m.parse(m.exact(m.STATE/'COORD_SIGNED',pin))
    need(m.wire(saved['body']) == body)
    actual = m.base64.b64decode(saved['endorsement'],validate=True)
    need(actual == signed and verify_signed(lease, body, actual) is True)
    clear(m,False)
    need(os.getpid() == pid and time.time_ns() < d['until_ns'] <= lease.until_ns)
    return body, signed, pin
