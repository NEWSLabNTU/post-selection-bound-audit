"""MTR nuPlan dev F3 custody callbacks for link07_b. No CLI, issuer or data reader.

Trust boundary: the independent desk authenticates the appointment, live lease,
owner and review receipts, then approves exact request, spec, worker and launch
bytes. The protected launch checks the final worker pin BEFORE starting it.
@ISSUE@ commits that worker to custody/admission.json. A local digest pair
cannot stand in for this external decision. The attempt tree must be exclusive
and retained, including on error. No recovery, overwrite or subsequent scoring.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys

STEP = '03_s07_f3'
SCOPE = dict(step=STEP, seed=20261007, purpose='minimum_usability_gate')
CONTROL = Path('/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control') / STEP
TEMPLATE = 'WORKER_07B.in.json'
TEMPLATE_PIN = 'b3730e413681ce02b23219ceb5f216873db0d52400e8ebb059e786f7d07d3267'
STATIC1 = '7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f'
# Published pre-existing sources. The holder provides bytes, never path overrides.
INPUTS = {'inner': 'inner.json', 'admin': 'admin_link.py',
          'historic': 'request_r2.sh', 'three': 'THREE_4.txt'}
DOCS = {'python': 'host_q2.py', 'h5py': 'official.whl', 'gate_source': 'cl149_gate.py',
        'deployment': 'deployment.doc', 'imports': 'imports.doc', 'wayformer': 'wayformer.doc'}
PROJECTIONS = {'python': 'PYTHON_30G.json', 'h5py': 'H5PY_F.in.json',
               'publication': 'PUBLICATION_6.json', 'site': 'site.json'}
FIXED = {"python":"8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c","h5py":"6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700","publication":"87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"}
_state = {'phase': 'new'}


def _need(ok, key):
    if not ok:
        raise ValueError(key)


def _sha(buf):
    return hashlib.sha256(buf).hexdigest()


def _valid(value):
    return type(value) is str and re.fullmatch('[a-f0-9]{64}', value) and value != '0' * 64


def _encode(v):
    return (json.dumps(v, sort_keys=True, separators=(',', ':'), ensure_ascii=False,
                       allow_nan=False) + '\n').encode()


def _object(raw):
    def unique(items):
        obj = dict(items)
        _need(len(obj) == len(items), 'duplicate key')
        return obj
    return json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique)


def _read(name):
    p = CONTROL / name
    _need(p.resolve(strict=True) == p and p.is_file(), 'control path')
    with p.open('rb') as f:
        info = os.fstat(f.fileno())
        _need(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, 'control identity')
        return f.read()


def _save(name, buf):
    # Exclusive creation is the on-disk interlock, including across interpreters.
    p = CONTROL / 'attempt' / name
    _need(p.parent.resolve(strict=True) == p.parent, 'attempt directory')
    with p.open('xb') as f:
        _need(f.write(buf) == len(buf), 'short write')
        f.flush()
        os.fsync(f.fileno())
    if os.name == 'posix':
        fd = os.open(p.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    got = _read('attempt/' + name)
    _need(got == buf, 'write readback')
    return got


def _process(t):
    _need(sys.platform == 'linux' and Path(__file__) == CONTROL / 'keeper07.py'
          and Path.cwd() == CONTROL and sys.flags.dont_write_bytecode, 'process')
    _need((os.getpid(), os.getppid()) == (t['pid'], t['parent']), 'process identity')


def _admit(t, raw):
    a = _object(raw)
    _need(_encode(a) == raw and set(a) == set(
        'scope issue_pin owner_pin desk_pin keeper_pin request reference site station prior'.split()),
          'admission shape')
    _need(a['scope'] == SCOPE and type(a['scope']['seed']) is int and
          a['keeper_pin'] == t['keeper_pin'], 'admission scope')
    _need(all(_valid(a[k]) for k in ('issue_pin', 'owner_pin', 'desk_pin', 'keeper_pin',
                                    'request', 'reference', 'site')), 'admission pins')
    _need(type(a['station']) is int and a['station'] > 0 and
          type(a['prior']) is list and len(a['prior']) == 2, 'admission order')
    return a


def _worker(a, issue, spec_pin):
    raw = _read('custody/' + TEMPLATE)
    _need(_sha(raw) == TEMPLATE_PIN, 'worker template')
    worker = _object(raw)['worker_template']
    for marker, value in (('@ISSUE@', issue), ('@SPEC_SHA@', spec_pin),
                          ('@REQUEST_SHA@', a['request']), ('@KEEPER_SHA@', a['keeper_pin'])):
        _need(marker in worker and _valid(value), 'worker input')
        worker = worker.replace(marker, value)
    return worker.encode()


def checkout(t):
    _need(_state['phase'] == 'new', 'checkout used')
    _state['phase'] = 'blocked'
    _need(set(t) == {'step','pid','parent','start','keeper_pin'} and t['step'] == STEP
          and _valid(t['start']) and _valid(t['keeper_pin'])
          and all(type(t[k]) is int and t[k] > 0 for k in ('pid','parent'))
          and t['pid'] != t['parent'], 'ticket')
    _process(t)
    raw = _read('custody/admission.json')
    a = _admit(t, raw)
    issue = _sha(raw)
    spec_raw = _read('start.spec.json')
    spec = _object(spec_raw)
    _need(spec['issue'] == issue and spec['request'] == a['request'] and
          spec['step'] == STEP and spec['mode'] == 'f3' and spec['split'] == 'dev' and
          spec['seed'] == SCOPE['seed'] and type(spec['seed']) is int, 'spec admission')
    worker = _worker(a, issue, _sha(spec_raw))
    _need(_read('worker.sh') == worker, 'approved worker')
    start = _read('attempt/START.json')
    _need(_sha(start) == t['start'], 'start digest')
    s = _object(start)
    _need(s['launcher_pid'] == t['parent'] and s['issue'] == issue and
          s['spec'] == _sha(spec_raw) and s['worker'] == _sha(worker) and
          s['request'] == a['request'] and s['step'] == STEP, 'start binding')
    # The signed assignment supplies the independent issue_pin before site review.
    issued = dict(scope=dict(SCOPE), reference=a['reference'], request=a['request'],
                  worker=_sha(worker), start=t['start'], parent=t['parent'],
                  request_path=str(CONTROL / 'request.json'), issue_pin=a['issue_pin'])
    claim = _encode(dict(ticket=t, issued=issued, issue=issue, station=a['station']))
    _save('KEEPER_CLAIM.json', claim)
    payload = _read('custody/reference.json')
    _need(_sha(payload) == a['reference'], 'reviewed reference')
    ref = _object(payload)
    _need(ref['scope'] == SCOPE, 'reference scope')
    inputs = {k: _read('custody/' + n) for k,n in INPUTS.items()}
    docs = {k: _read('custody/' + n) for k,n in DOCS.items()}
    docs['numpy'] = inputs['historic']
    _need({k:_sha(v) for k,v in docs.items()} == ref['documents'], 'document binding')
    _state.update(phase='claimed', token=a['issue_pin'], ticket=_encode(t),
                  admission=raw, claim=claim, issued=_encode(issued))
    return dict(issued=issued, issue=issue, spec=_sha(spec_raw),
                keeper_pin=t['keeper_pin'], inputs=inputs, payload=payload, documents=docs)


def _take(t, token, phase):
    _need(_state['phase'] == phase, 'callback order')
    _state['phase'] = 'blocked'
    _process(t)
    _need(_encode(t) == _state['ticket'] and token == _state['token'], 'callback identity')
    _need(_read('attempt/KEEPER_CLAIM.json') == _state['claim'] and
          _read('custody/admission.json') == _state['admission'], 'checkout changed')
    return _object(_state['admission'])


def software(t, token):
    a = _take(t, token, 'claimed')
    pins = dict(FIXED, site=a['site'])
    proof = {}
    for role, filename in PROJECTIONS.items():
        raw = _read('custody/' + filename)
        _need(_sha(raw) == pins[role], 'proof ' + role)
        proof[role] = raw
        proof[role + '_pin'] = pins[role]
    site = _object(proof['site'])
    _need(site['installation'] == STATIC1 and site['attempt'] == token and
          site['step'] == STEP and site['seed'] == SCOPE['seed'], 'software assignment')
    _state['phase'] = 'software'
    return proof


def lineage07(t, token):
    # Only the authenticated reconciliations supplied for this attempt are returned.
    # The pinned link uses route_7.lineage07 to verify identities, order and reuse.
    a = _take(t, token, 'software')
    issued = _object(_state['issued'])
    prev = a['prior']
    fields = ('issue_pin','request','start','worker','reference','site')
    current = dict(issued, site=a['site'])
    for row, expected in zip(prev, ('01_s06_f3','02_s06_score')):
        _need(row['step'] == expected and type(row['seed']) is int and row['seed'] == 20261006
              and row['reconciled'] is True and _valid(row['desk_receipt'])
              and type(row['station']) is int and all(_valid(row[k]) for k in fields),
              'prior receipt')
    _need(0 < prev[0]['station'] < prev[1]['station'] < a['station'], 'prior sequence')
    _need(all(len({prev[0][k], prev[1][k], current[k]}) == 3 for k in fields), 'prior identity')
    _state['phase'] = 'ready'
    return dict(fresh=True, exclusive=True, ticket=dict(t), issue=_sha(_state['admission']),
                issued=issued, site=a['site'], prior=prev, station=a['station'])


def keep_companion(t, token, record, context):
    a = _take(t, token, 'ready')
    r, c = _object(record), _object(context)
    q, extra = c.pop('software_q4'), c.pop('software_q6')
    entry = _encode(c)
    _need(r['kind'] == 'CL131_A_29Q4_COMPANION' and r['authorization'] is False
          and r['result']['attempt'] == token and r['result']['seed'] == SCOPE['seed']
          and r['reference'] == a['reference'] and r['site'] == a['site']
          and r['release'] == FIXED['publication'], 'companion scope')
    _need(c['kind'] == 'ENTRY_BEFORE_CLI_29O' and c['authorization'] is False and
          c['pid'] == t['pid'] and c['parent'] == t['parent'] and
          _encode(c['attempt']) == _state['issued'], 'entry scope')
    _need(_sha(entry) == q['original_record_sha256'] == r['entry'] and
          _sha(record) == extra['companion_sha256'] and q['witness'] == r['result']
          and q['projections'] == dict(FIXED, site=a['site']), 'companion binding')
    first = _save('KEEPER_RECORD.json', record)
    second = _save('KEEPER_CONTEXT.json', context)
    _state.update(phase='retained', pair=(first,second), entry=entry)
    return first, second


def confirm(t, token, entry_pin):
    _take(t, token, 'retained')
    entry = _read('attempt/ENTRY.json')
    _need(entry == _state['entry'] and _sha(entry) == entry_pin, 'durable entry')
    pair = (_read('attempt/KEEPER_RECORD.json'), _read('attempt/KEEPER_CONTEXT.json'))
    _need(pair == _state['pair'], 'retained pair')
    ack = _encode(dict(issue_pin=token, entry=entry_pin, claim=_sha(_state['claim']),
                       record=_sha(pair[0]), context=_sha(pair[1])))
    _save('KEEPER_CONFIRM.json', ack)
    _state['phase'] = 'confirmed'
    return token, entry_pin
