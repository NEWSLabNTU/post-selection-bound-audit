"""In-process command for the original P06 request custodian only.

The issuer has already authenticated the operational permit, its original
registration, time and purpose. No gate, authority or dispatch is created here.
Use the existing trusted process and its original buffers. No standalone CLI.
"""
import hashlib
import json
from pathlib import PurePosixPath
import re
from types import ModuleType

SOURCES = {
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1350": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "1351": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt",
    "2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "170ad8f360286fb50f750cdef8c387ca1cb7430a484aef092587d2cd72793157"
  ],
  "8922": [
    "cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json",
    "78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"
  ]
}
PLAN = '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
SIGNATURE = '52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258'
SIG_RECEIPT = 'bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f'
COMMON = '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa'
PURPOSE = 'minimum_usability_gate'


def require(value, reason):
    if not value:
        raise ValueError(reason)


def load_join(fetch):
    name, pin = SOURCES['1354']
    body = fetch(name)
    require(type(body) is bytes and hashlib.sha256(body).hexdigest() == pin, 'join source')
    api = ModuleType('join_30j')
    exec(compile(body, 'join_30j.py', 'exec', dont_inherit=True), vars(api))
    require(api.FIRST == dict(step='01_s06_f3', seed=20261006, purpose=PURPOSE), 'first only')
    require(all(api.PINS[k] == v for k, v in SOURCES.items() if k != '1354'), 'input pins')
    return api


def checked_reference(ref):
    # Only the two existing public-to-the-issuer fields. Never accept a grant body.
    require(type(ref) is dict and set(ref) == {'path', 'sha256'}, 'gate reference')
    p, h = ref['path'], ref['sha256']
    require(type(p) is str and PurePosixPath(p).root == '/' and '..' not in PurePosixPath(p).parts
            and str(PurePosixPath(p)) == p and not re.search(r'[\x00-\x1f]', p), 'gate path')
    require(type(h) is str and re.fullmatch('[0-9a-f]{64}', h) and h != '0'*64, 'gate digest')
    require(h not in (PLAN, SIGNATURE, SIG_RECEIPT, COMMON)
            and h not in {v[1] for v in SOURCES.values()}, 'administrative substitution')
    return dict(ref)


def readback(result, primary, log, gate, template, binding):
    owner, slots, raw = result
    require(owner == SOURCES['8922'][1], 'owner link')
    require(type(slots) is dict and set(slots) == {'a1_sha256','groups_sha256','primary','log','gate'}
            and slots['primary'] == primary and slots['log'] == log and slots['gate'] == gate,
            'original slots')
    fixed = binding['fixed']
    require(fixed['seed'] == 20261006 and fixed['plan'] == PLAN and binding['step'] == '01_s06_f3',
            'registered first')
    expected = template['UNISSUED_TEMPLATE']
    require(expected['split'] == 'dev' and expected['unlocks'] == {PURPOSE:'@GATE@'}
            and expected['formal'] == fixed['formal'] and expected['identities_sha256'] == fixed['a1_identity'],
            'first template')
    for field in ('a1','groups'):
        pin = slots[field + '_sha256']
        require(type(pin) is str and re.fullmatch('[a-f0-9]{64}', pin) and pin != '0'*64, 'file pin')
        expected[field]['sha256'] = pin
    parents = binding['parents']
    require(set(parents) == {'home','evo'} and primary in parents, 'volume keys')
    secondary, = set(parents) - {primary}
    expected['destination'] = str(PurePosixPath(parents[primary]) / binding['step'])
    expected['backup'] = str(PurePosixPath(parents[secondary]) / binding['step'])
    expected['log'] = log
    expected['unlocks'][PURPOSE] = gate
    canon = json.dumps(expected, sort_keys=True, ensure_ascii=False, allow_nan=False,
                       separators=(',', ':')).encode('utf-8') + b'\n'
    require(type(raw) is bytes and raw == canon, 'request bytes')
    return owner, slots, raw


def prepare(fetch, *, verified_buffers, primary, log, gate):
    """One original join, no second reading of the same inputs. Results stay in memory."""
    cache = {}
    allow = {p for p, _ in SOURCES.values()}
    def once(name):
        require(name in allow, 'undeclared source')
        if name not in cache:
            cache[name] = fetch(name)
        return cache[name]
    ref = checked_reference(gate)
    join = load_join(once)
    issued = join.join06(once, verified_buffers=verified_buffers,
                         primary=primary, log=log, gate=dict(ref))
    return readback(issued, primary, log, ref, json.loads(once(SOURCES['1215'][0])),
                    json.loads(once(SOURCES['1216'][0])))


if __name__ == '__p06_request__':
    result = prepare(fetch, verified_buffers=verified_buffers, primary=primary, log=log, gate=gate)
elif __name__ == '__main__':
    raise SystemExit('Only run from the existing authenticated holder process.')
