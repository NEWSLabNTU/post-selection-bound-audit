"""30J. Pure, unissued join. Never opens files, creates authority or starts work.

Use only in the original trusted process. fetch is its ordinary-source byte map.
Tagged buffers and authenticated metadata views must be supplied by the holder
from one verified snapshot. References alone cannot authenticate those views.
"""
import hashlib
import json

PINS = {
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
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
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
  "8922": [
    "cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json",
    "78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"
  ]
}
SEEDS = {'06': ('01_s06_f3', 20261006, 1215, 1216),
         '07': ('03_s07_f3', 20261007, 1254, 1255)}
FIRST = dict(step='01_s06_f3', seed=20261006, purpose='minimum_usability_gate')


def need(ok, why):
    if not ok:
        raise ValueError(why)


def sha(b):
    need(type(b) is bytes, 'bytes')
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False,
                      separators=(',', ':')).encode('utf-8') + b'\n'


def source(fetch, i):
    path, pin = PINS[str(i)]
    raw = fetch(path)
    need(sha(raw) == pin, 'source ' + str(i))
    return raw


def owner06(fetch):
    """Return the original owner reference, never an unlock or a station order."""
    receipt = source(fetch, 1351).decode('utf-8-sig').splitlines()
    notice = source(fetch, 1350)
    need(receipt[-1] == 'RESULT: PASS' and
         'draft sha256 after fill: ' + sha(notice) in receipt, 'notice')
    ask = source(fetch, 1235)
    need(json.loads(ask)['scope'] == FIRST, 'scope')
    answer = source(fetch, 8922)
    msg = json.loads(answer)['userMessage']
    need(msg['type'] == 'userMessage' and msg['id'] == '01a2c568-6153-7be2-9972-9976ae2f2978', 'owner source')
    block, = msg['content']
    text = block['text'].strip().splitlines()
    need(text[0] == '<send_user_message_question_reply>' and
         text[-1] == '</send_user_message_question_reply>', 'response envelope')
    row, = json.loads('\n'.join(text[1:-1]))
    need(row['answer'] == '批准，仅限 06 这一笔判定' and
         all(s in row['question'] for s in ('20261006', '01_s06_f3', '795')), 'owner decision')
    return dict(scope=dict(FIRST), owner_pin=sha(answer), application=sha(ask), notice=sha(notice))


def _target(which, fetch):
    step, seed, qid, bid = SEEDS[which]
    template = json.loads(source(fetch, qid))['UNISSUED_TEMPLATE']
    binding = json.loads(source(fetch, bid))
    fixed = binding['fixed']
    need((binding['step'], fixed['seed']) == (step, seed) and template['split'] == 'dev', 'seed')
    need(template['a1'] == dict(path=fixed['full'] + '/A1.primary/A1.json', sha256='@A1@')
         and template['groups'] == dict(path=fixed['full'] + '/groups.json', sha256='@GROUPS@')
         and template['formal'] == fixed['formal']
         and template['identities_sha256'] == fixed['a1_identity']
         and template['f3_inputs']['sha256'] == fixed['members']['S03_INPUTS.json'], 'template')
    return fixed


def _bytes(fixed, *, a1, groups, formal, manifest, provenance, s03, dev_bindings):
    # a1, groups, provenance: tuples (verified original path, immutable file bytes).
    # formal, manifest: (actual verified path, actual verified SHA, metadata view
    # from that very source), never a hash supplied by the holder of the output.
    members = fixed['members']
    need(sha(s03) == members['S03_INPUTS.json'] and
         sha(dev_bindings) == members['dev_bindings.json'], 'source versions')
    inputs = json.loads(s03)
    prov = json.loads(dev_bindings)['provenance']
    need(inputs['a1'] == fixed['a1_identity'], 'S03')
    need(a1[0] == fixed['full'] + '/A1.primary/A1.json' and
         groups[0] == fixed['full'] + '/groups.json', 'pair paths')
    if fixed['seed'] == 20261006:
        need(type(a1[1]) is bytes, 'A1 bytes')
        doc = json.loads(a1[1].decode('utf-8'))
        need(type(doc) is dict and wire(doc) == a1[1], 'A1 encoding')
        need(doc.get('identities_sha256') == inputs['a1'], 'A1 identity')
        if 'windows' in doc:
            need(type(doc['windows']) is int and doc['windows'] == 795, 'A1 windows')
    else:
        need(type(a1[1]) is bytes and a1[1] == wire(dict(
            identities_sha256=inputs['a1'], windows=795)), 'A1 bytes')
    fpath, fsha, windows = formal
    need(dict(path=fpath, sha256=fsha) == fixed['formal'], 'formal')
    mpath, msha, scenes = manifest
    need([mpath, msha] == inputs['files']['scene_manifest'], 'manifest')
    need(provenance[0] == prov['path'] and sha(provenance[1]) == prov['sha256'], 'provenance')
    lookup = {}
    for line in provenance[1].decode('utf-8').splitlines():
        row = json.loads(line)
        key = (str(row['scenario_id']), str(row['center_objects_id']))
        name = row['group_name']
        need(lookup.setdefault(key, name) == name, 'ambiguous source')
    expected = {}
    for meta in windows:
        wid, k = meta['window_id'], meta['key']
        need(wid not in expected, 'duplicate window')
        scene = scenes[k['recording_id'], k['anchor_us']]
        expected[wid] = lookup[str(scene['scenario_id']), k['center_id']]
    need(len(expected) == 2915 and len(set(expected.values())) == len(expected), 'full unique')
    need(type(groups[1]) is bytes and groups[1] == wire(expected), 'groups bytes')
    return dict(a1_sha256=sha(a1[1]), groups_sha256=sha(groups[1]))


def pair(which, fetch, **verified_buffers):
    """Two in-domain request slots only. No release or second read."""
    return _bytes(_target(which, fetch), **verified_buffers)


def join06(fetch, *, verified_buffers, primary, log, gate):
    """Only after the holder independently authenticates the operational GATE.
    gate is the original approved unlock reference, not the owner's chat answer.
    """
    owner = owner06(fetch)
    need(gate['sha256'] not in (owner['owner_pin'], owner['application'], owner['notice']),
         'decision is not unlock')
    slots = dict(primary=primary, log=log, gate=dict(gate), **pair('06', fetch, **verified_buffers))
    namespace = {}
    exec(compile(source(fetch, 1302), 'material_30i.py', 'exec', dont_inherit=True), namespace)
    return owner['owner_pin'], slots, namespace['request']('06', fetch, **slots)
