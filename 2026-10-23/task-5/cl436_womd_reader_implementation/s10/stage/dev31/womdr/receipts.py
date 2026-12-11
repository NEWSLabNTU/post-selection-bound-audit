"""Real-format receipt binders (CL436 supplement 01 item 4 and the receipt wiring), called by seed_main before access.

Rows 001-004: CL250 VERIFICATION_PHASE_B*.json, `seeds.<seed>.gate`. Noise gates: CL308 GATE_*.json and SEED_SEAL (`passed`).
Row 269: CONVERSION_SUMMARY.json, INPUT_SUMMARY.json (evaluation) and CL211 final_summary.json / final_aggregate.json
(training), reconciled with the read's label-free census before any source access.
"""
import json
import os
import re
import shlex

from .common import Stop, sha256_file

CONTROL_RECEIPTS = ('native_input', 'repeat_forward', 'write_back', 'slot_identity')
NOISE_GATES = ('ROSTER', 'P', 'T', 'U', 'K', 'R', 'V', 'pseudo_reference_array', 'positive_seal', 'code_pin',
               'guard_change')
PER_SEED_GATES = ('R', 'V', 'positive_seal')
REPEAT_MAX_TRAJ_M, REPEAT_MAX_SCORE = 1e-5, 1e-6          # spec row 002
CL308_PARTITIONS = [(m, a) for m in ('N1', 'N1b', 'N2') for a in range(4 if m != 'N2' else 2)]
PSEUDO_STATUS = 'array arithmetic PASS / production equivalence pending'     # cl308_cpu.py:623
SEAL_GATE_KEYS = ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH')               # cl308_gpu.py:589-592 (+ R_/V_<seed>)
# CL308 wave 1 receipt reuse (PROMPT_CL308_WAVE1_RESUME3.md section 3, RESUME4 section 4; work/gates/GUARD_CHANGE_RECORD.json)
GUARD_DISPATCHES = {'RESUME3': '13ae51e77e9b9ce30729a52fd89bc2092631e563d5e91cec48497d26087873cf',
                    'RESUME4': 'babba77190a4f6b4b830e6526cff63a97dd59129769415db123bd189a140a9c5'}
GUARD_OLD, GUARD_NEW = 'deploy_s03', 'w1r4_now'
RECEIPT_GUARD_NAME = {'ROSTER': 'ROSTER', 'P': 'P', 'T': 'T', 'U': 'U', 'K': 'K', 'pseudo_reference_array': 'PSEUDOTRUTH'}
# CL308 wave 2, plan A (RULINGS_2026-11-21_1612, fef85b26): only these tables of cl308_common.py gain 20261008, at the end
COMMON_TABLES = ('SEEDS', 'LEDGER_SHA', 'CHECKPOINT', 'TRAIN_CONFIG')
# supplement 06 (ruling 2026-11-22 01:00 item 1): 'config' is not compared between waves; each wave's pin 'config' must
# equal that wave's bound cl308_config.json (the pin stores the whole parsed file, cl308_gpu.py:424)
WAVE_PIN_FIELDS = ('producer_version', 'tools_sha256', 'schema', 'stream_map', 'batch_size', 'python', 'numpy', 'torch',
                   'cuda')
# supplement 06 (ruling item 2): stage.sh is not a producer file (cl308_gpu.py:413-414); between waves its all-code digest
# may be either known version -- as pinned in wave 1, or the RESUME7 version (priority line and comments only)
STAGE_SH_VERSIONS = ('d7a06ea080792629ec9149d32c85926c175ba4680f3dba12bc5d275e9567bb2e',
                     '0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4')
# supplement 05 (owner-confirmed widening of plan A): the three pinned files that carry per-seed bindings; each may only
# gain the new seed between waves, every other pinned file is byte-identical
SEED_FILES = {'cl308_common.py': 'common_py', 'cl308_config.json': 'config_json', 'sandbox.sh': 'sandbox_sh'}
_SH_ASSIGN = re.compile(r'([A-Za-z_][A-Za-z0-9_]*)=("?)([^"\s;`\\]*)\2')
_SH_VAR = re.compile(r'\$\{([A-Za-z_][A-Za-z0-9_]*)\}|\$([A-Za-z_][A-Za-z0-9_]*)')


def _bound_json(ent, label):
    if not ent:
        raise Stop('receipt_binding', '%s absent' % label)
    path, sha = ent
    if not os.path.isfile(path) or sha256_file(path) != sha:
        raise Stop('receipt_binding', '%s digest' % label)
    with open(path, encoding='utf-8') as f:
        return json.load(f), sha


def bind_controls(spec, seed, n_cache, n_deletions):
    v, sha = _bound_json((spec or {}).get('verification'), 'control verification receipt')
    g = ((v.get('seeds') or {}).get(str(seed)) or {}).get('gate')
    if not isinstance(g, dict) or int(g.get('seed', -1)) != int(seed):
        raise Stop('receipt_binding', 'control receipt has no gate record for this seed')
    try:
        W = int(g['windows'])
        res = {'native_input': W == n_cache and int(g['native_bitwise_pass']) == W,
               # row 002 registered criterion (spec 364): tolerances and identical Top-1 on every cached window
               'repeat_forward': W == n_cache and float(g['max_trajectory_difference_m']) <= REPEAT_MAX_TRAJ_M and
               float(g['max_score_difference']) <= REPEAT_MAX_SCORE and int(g['top1_mismatches']) == 0,
               'write_back': int(g['writebacks']) == n_deletions,
               'slot_identity': W == n_cache and int(g['slot_identity_pass']) == W}
        counts = {'native_input': [int(g['native_bitwise_pass']), W],
                  # registered criterion (tolerances + identical Top-1) holds on every window -> W pass; otherwise the
                  # receipt does not say how many windows pass, so no count is claimed
                  'repeat_forward': [W if res['repeat_forward'] else None, W],
                  'write_back': [int(g['writebacks']), n_deletions], 'slot_identity': [int(g['slot_identity_pass']), W]}
    except (KeyError, TypeError, ValueError):
        raise Stop('receipt_binding', 'control receipt fields')
    out = {k: {'status': 'pass' if res[k] else 'fail', 'sha256': sha, 'counts': counts[k]} for k in CONTROL_RECEIPTS}
    out['repeat_forward']['criterion'] = 'registered: max trajectory difference <= 1e-5 m, max score difference <= 1e-6, ' \
                                         'identical Top-1 (row 002)'
    out['repeat_forward']['producer_bitwise_check'] = {
        'windows_bitwise_equal': counts['repeat_forward'][0], 'windows': W,
        'note': 'upstream producer extra bitwise check (forward_cl250_r3.py:106-107); not the registered criterion'}
    return out


def roster_totals(cache_ids, metas):
    """Label-free CL308 coverage expectations from the authenticated cache (cl308_cpu.py:346-353, 565-573)."""
    k = [int(metas[w]['n_occ']) for w in cache_ids]
    L = [int(metas[w]['L_w']) for w in cache_ids]
    t = {'windows': len(cache_ids), 'sum_k': sum(k), 'sum_L': sum(L), 'sum_kL': sum(a * b for a, b in zip(k, L)),
         'replaceable': sum(1 for x in L if x >= 1)}
    t['n2_actions'] = t['windows'] + t['sum_k'] + t['sum_kL']
    return t


def _need(cond, what):
    if not cond:
        raise Stop('receipt_binding', what)


def _bound_text(ent, label):
    if not ent:
        raise Stop('receipt_binding', '%s absent' % label)
    path, sha = ent
    if not os.path.isfile(path) or sha256_file(path) != sha:
        raise Stop('receipt_binding', '%s digest' % label)
    with open(path, encoding='utf-8') as f:
        return f.read(), sha


def _imap_rows(ent, label):
    text, sha = _bound_text(ent, label)
    rows = [json.loads(x) for x in text.splitlines() if x.strip()]
    return rows, sha


def common_tables(text):
    """(lines outside the four seed tables, {table: literal value}) of a cl308_common.py source."""
    import ast
    tree = ast.parse(text)
    spans, values = [], {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and \
                node.targets[0].id in COMMON_TABLES:
            if node.targets[0].id in values:
                raise Stop('receipt_binding', 'a seed table is assigned twice in cl308_common.py')
            values[node.targets[0].id] = ast.literal_eval(node.value)
            spans.append((node.lineno, node.end_lineno))
    if sorted(values) != sorted(COMMON_TABLES):
        raise Stop('receipt_binding', 'cl308_common.py seed tables not found')
    lines = text.split('\n')
    keep = [l for i, l in enumerate(lines, 1) if not any(a <= i <= b for a, b in spans)]
    return keep, values


def compare_common(old_text, new_text):
    """Plan A check by the reader itself: line-by-line identity outside the four seed tables; inside them the newer file
    equals the older one with one seed appended at the end of each table (the same seed everywhere)."""
    k0, v0 = common_tables(old_text)
    k1, v1 = common_tables(new_text)
    if k0 != k1:
        raise Stop('receipt_binding', 'cl308_common.py changed outside the four seed tables')
    s0, s1 = tuple(v0['SEEDS']), tuple(v1['SEEDS'])
    if len(s1) != len(s0) + 1 or s1[:len(s0)] != s0:
        raise Stop('receipt_binding', 'SEEDS is not the earlier tuple with one seed appended')
    new = s1[-1]
    for t in ('LEDGER_SHA', 'CHECKPOINT', 'TRAIN_CONFIG'):
        a, b = v0[t], v1[t]
        if not isinstance(a, dict) or not isinstance(b, dict) or list(b)[:len(a)] != list(a) or \
                list(b)[len(a):] != [new] or any(b[x] != a[x] for x in a):
            raise Stop('receipt_binding', '%s is not the earlier table with the new seed appended' % t)
    return new


def compare_config(old_text, new_text, new_seed, prev_seed, train_config):
    """Supplement 05: cl308_config.json parsed as JSON. The newer file equals the older one plus one seed block under
    'binds' keyed by the new seed; every other key and value is equal. The new block has exactly the field set of the
    block of the last earlier seed, and -- as the earlier blocks do (cl308_config.json:43-44, 85-86) -- names the new
    seed's training configuration exactly as the newer cl308_common.py TRAIN_CONFIG does."""
    try:
        a, b = json.loads(old_text), json.loads(new_text)
    except ValueError:
        raise Stop('receipt_binding', 'cl308_config.json is not valid JSON')
    _need(isinstance(a, dict) and isinstance(b, dict) and isinstance(a.get('binds'), dict) and
          isinstance(b.get('binds'), dict) and isinstance(a['binds'].get(prev_seed), dict),
          'cl308_config.json has no seed blocks')
    ab, bb = a['binds'], b['binds']
    _need(sorted(a) == sorted(b) and all(a[k] == b[k] for k in a if k != 'binds') and new_seed not in ab and
          sorted(bb) == sorted(list(ab) + [new_seed]) and all(bb[k] == ab[k] for k in ab),
          'cl308_config.json is not the earlier file with one seed block added')
    blk = bb[new_seed]
    _need(isinstance(blk, dict) and sorted(blk) == sorted(ab[prev_seed]),
          'cl308_config.json new seed block fields differ from the last earlier seed block')
    if 'path' in blk and 'sha256' in blk:
        _need([blk['path'], blk['sha256']] == list(train_config),
              'cl308_config.json new seed block does not name the TRAIN_CONFIG entry of cl308_common.py')


def _sh_expand(value, env):
    """$NAME / ${NAME} expansion with the file's own earlier assignments; None when anything is unresolved."""
    if value is None or '$(' in value or '`' in value:
        return None
    miss = []

    def rep(m):
        n = m.group(1) or m.group(2)
        if n not in env or env[n] is None:
            miss.append(n)
            return ''
        return env[n]
    out = _SH_VAR.sub(rep, value)
    return None if miss or '$' in out else out


def _sh_assignment(line):
    m = _SH_ASSIGN.fullmatch(line.strip())
    return (m.group(1), m.group(3)) if m else None


def _sh_array(lines):
    """(index of the 'A=(' line, index of the line closing that bwrap argument array)."""
    start = [i for i, l in enumerate(lines) if l.lstrip().startswith('A=(')]
    _need(len(start) == 1, 'sandbox.sh argument array not found')
    end = [i for i in range(start[0], len(lines)) if lines[i].rstrip().endswith(')')]
    _need(bool(end), 'sandbox.sh argument array not closed')
    return start[0], end[0]


def _sh_binds(line):
    """The (source, destination) pairs of a line made only of '--ro-bind SRC DST' triples; None for anything else."""
    try:
        tok = shlex.split(line.strip(), comments=False, posix=True)
    except ValueError:
        return None
    if not tok or len(tok) % 3 or any(tok[i] != '--ro-bind' for i in range(0, len(tok), 3)):
        return None
    return [(tok[i + 1], tok[i + 2]) for i in range(0, len(tok), 3)]


def compare_sandbox(old_text, new_text, new_seed, old_seeds, checkpoint, train_config, ledger_dir):
    """Supplement 05: the newer sandbox.sh is the older one with lines inserted -- every older line kept verbatim and in
    order -- and each inserted line binds the new seed's ledger, final checkpoint or training configuration and nothing
    else:
    - before the bwrap argument array: a new variable (no earlier name redefined) whose expanded value is the new seed's
      checkpoint, training configuration, formal ledger directory or that directory's parent;
    - inside the array: only '--ro-bind SRC DST' pairs, SRC and DST expanded with the file's own variables:
      checkpoint -> checkpoint, training configuration -> training configuration, formal ledger directory -> itself or
      the in-sandbox ledger location the earlier seeds use (their ledger parent + '/ledger_<new seed>',
      cl308_common.py:423 reads LEDGER_ROOT/ledger_<seed>).
    The new seed's targets come from the newer cl308_common.py (CHECKPOINT, TRAIN_CONFIG, already verified as appended)
    and from the reader's own configured formal ledger of the new seed."""
    old, new = old_text.split('\n'), new_text.split('\n')
    a0, z0 = _sh_array(old)
    # older lines kept verbatim and in order: earliest-match subsequence; every unmatched newer line is an insertion,
    # placed before older line `pos`
    ins, i = [], 0
    for j, line in enumerate(new):
        if i < len(old) and line == old[i]:
            i += 1
        else:
            ins.append((j, i, line))
    _need(i == len(old), 'sandbox.sh changes, removes or reorders an earlier line')
    bad = 'sandbox.sh adds a line other than a binding of the new seed ledger, checkpoint or training configuration'
    env_old = {}
    for line in old[:a0]:
        a = _sh_assignment(line)
        if a:
            env_old[a[0]] = _sh_expand(a[1], env_old)
    ledger_in = set()
    for line in old[a0:z0 + 1]:
        body = line.strip()
        if body.startswith('A=('):
            body = body[3:]
        if body.endswith(')'):
            body = body[:-1]
        try:
            tok = shlex.split(body)
        except ValueError:
            continue
        for k in range(len(tok) - 2):
            if tok[k] == '--ro-bind':
                for p in (_sh_expand(tok[k + 1], env_old), _sh_expand(tok[k + 2], env_old)):
                    for s in old_seeds:
                        if p and p.endswith('/ledger_%s' % s):
                            ledger_in.add(p[:-len('ledger_%s' % s)] + 'ledger_%s' % new_seed)
    ledger_dir = os.path.normpath(ledger_dir)
    allowed = {'checkpoint': ({checkpoint}, {checkpoint}), 'train_config': ({train_config}, {train_config}),
               'ledger': ({ledger_dir}, {ledger_dir} | ledger_in)}
    values = {checkpoint, train_config, ledger_dir, os.path.dirname(ledger_dir)}
    env, seen = dict(env_old), set()
    for j, pos, line in ins:
        if pos <= a0:                                   # before the array: one new variable per line
            a = _sh_assignment(line)
            _need(a is not None and a[0] not in env and a[0] not in seen, bad)
            v = _sh_expand(a[1], env)
            _need(v is not None and os.path.normpath(v) in values, bad)
            env[a[0]] = v
            seen.add(a[0])
    for j, pos, line in ins:
        if pos <= a0:
            continue
        _need(a0 < pos <= z0, bad)                      # inside the argument array, before its closing line
        pairs = _sh_binds(line)
        _need(pairs is not None, bad)
        for src, dst in pairs:
            s, d = _sh_expand(src, env), _sh_expand(dst, env)
            _need(s is not None and d is not None and
                  any(os.path.normpath(s) in srcs and os.path.normpath(d) in dsts for srcs, dsts in allowed.values()),
                  bad)
    return len(ins)


def load_waves(cfg):
    """CL308 waves (supplements 04, 05): wave 1 carries the GUARD_CHANGE_RECORD; every later wave is verified against
    wave 1 -- pins equal except the three seed-binding files (cl308_common.py, cl308_config.json, sandbox.sh), each of
    those compared by the reader itself as 'only the new seed appended', the deviation record naming both common
    digests, identity maps with the same lexical keys, cache digests and folds, and the earlier seeds' entries
    unchanged."""
    waves = (cfg.get('noise') or {}).get('waves')
    _need(isinstance(waves, list) and waves, 'CL308 waves not configured')
    out = []
    for i, w in enumerate(waves):
        need = ('gates_dir', 'data_dir', 'code_pin', 'identity_map') + tuple(SEED_FILES.values()) + \
            (('guard_change',) if i == 0 else ('deviation',))
        _need(isinstance(w, dict) and all(w.get(k) for k in need), 'CL308 wave %d fields' % (i + 1))
        pin, pin_sha = _bound_json(w['code_pin'], 'wave %d code pin' % (i + 1))
        texts = {}
        for f, key in SEED_FILES.items():
            texts[f], fsha = _bound_text(w[key], 'wave %d %s' % (i + 1, f))
            _need((pin.get('producer_files') or {}).get(f) == fsha and
                  (pin.get('all_code_sha256') or {}).get(f, fsha) == fsha, 'wave %d pin does not bind its %s' % (i + 1, f))
            texts[f + '#sha'] = fsha
        try:
            cfg_doc = json.loads(texts['cl308_config.json'])
        except ValueError:
            raise Stop('receipt_binding', 'wave %d cl308_config.json is not valid JSON' % (i + 1))
        pin_cfg = pin.get('config')
        if isinstance(pin_cfg, str):
            try:
                pin_cfg = json.loads(pin_cfg)
            except ValueError:
                pin_cfg = None
        _need(pin_cfg == cfg_doc, 'wave %d pin config differs from its cl308_config.json' % (i + 1))
        imap, imap_sha = _imap_rows(w['identity_map'], 'wave %d identity map' % (i + 1))
        out.append({'cfg': w, 'pin': pin, 'pin_sha': pin_sha, 'common': texts['cl308_common.py'],
                    'common_sha': texts['cl308_common.py#sha'], 'texts': texts, 'imap': imap, 'imap_sha': imap_sha})
    guard, guard_sha = _bound_json(waves[0]['guard_change'], 'GUARD_CHANGE_RECORD')
    _need(guard.get('dispatches') == GUARD_DISPATCHES and
          (guard.get('reuse_checks') or {}).get('only_install_guards_and_BLOCKED_changed') is True and
          all(isinstance(x, dict) and x.get('is_blocked') == 0 and x.get('unitraj') == 0 and x.get('h5py') == 0
              for x in ((guard.get('reuse_checks') or {}).get('logs') or {'none': None}).values()) and
          isinstance(guard.get('files'), dict) and isinstance(guard.get('reused_receipts'), dict),
          'GUARD_CHANGE_RECORD does not establish the approved reuse')
    out[0]['guard'], out[0]['guard_sha'] = guard, guard_sha
    base = out[0]
    for i, w in enumerate(out[1:], 2):
        p0, p1 = base['pin'], w['pin']
        f0, f1 = dict(p0.get('producer_files') or {}), dict(p1.get('producer_files') or {})
        a0, a1 = dict(p0.get('all_code_sha256') or {}), dict(p1.get('all_code_sha256') or {})
        _need(a0.get('stage.sh') in STAGE_SH_VERSIONS and a1.get('stage.sh') in STAGE_SH_VERSIONS,
              'stage.sh is not one of the two known versions')
        for d in (f0, f1, a0, a1):
            for f in tuple(SEED_FILES) + ('stage.sh',):
                d.pop(f, None)
        _need(f0 == f1 and a0 == a1 and all(p0.get(k) == p1.get(k) for k in WAVE_PIN_FIELDS),
              'wave %d pin differs from wave 1 beyond the three seed-binding files' % i)
        w['new_seed'] = new = compare_common(base['common'], w['common'])
        _, t0 = common_tables(base['common'])
        _, t1 = common_tables(w['common'])
        prev = tuple(t0['SEEDS'])[-1]
        compare_config(base['texts']['cl308_config.json'], w['texts']['cl308_config.json'], new, prev,
                       t1['TRAIN_CONFIG'][new])
        led = ((cfg.get('ledgers') or {}).get(new) or {}).get('dir')
        _need(isinstance(led, str) and led, 'the new seed formal ledger is not configured')
        w['sandbox_inserted_lines'] = compare_sandbox(
            base['texts']['sandbox.sh'], w['texts']['sandbox.sh'], new, tuple(t0['SEEDS']),
            (t1['CHECKPOINT'][new] or {}).get('path'), t1['TRAIN_CONFIG'][new][0], led)
        dev, _ = _bound_text(w['cfg']['deviation'], 'wave %d deviation record' % i)
        _need(base['common_sha'] in dev and w['common_sha'] in dev, 'deviation record does not name both digests')
        r0, r1 = base['imap'], w['imap']
        _need([x.get('scenario_id') for x in r0] == [x.get('scenario_id') for x in r1], 'identity maps differ in keys')
        for x, y in zip(r0, r1):
            fx, fy = x.get('formal_shards') or {}, y.get('formal_shards') or {}
            _need({k: v for k, v in x.items() if k != 'formal_shards'} == {k: v for k, v in y.items() if k != 'formal_shards'}
                  and all(fy.get(s) == fx[s] for s in fx) and w['new_seed'] in fy,
                  'wave %d identity map changes an earlier entry' % i)
    return out


def check_seed_pins(cfg, waves):
    """Each seed binds the pin of one wave; seeds of a wave share it."""
    pins = {w['pin_sha'] for w in waves}
    for s, g in (cfg.get('noise_gates') or {}).items():
        ent = (g or {}).get('code_pin') or [None, None]
        if ent[1] not in pins:
            raise Stop('receipt_binding', 'a seed binds a pin of no configured wave')


def code_matches_pin(rec, nm, receipt_sha, pin, guard):
    """Supplement 04 section 1: every producer file's recorded digest equals the pin, or -- for a receipt the GUARD record
    lists as reused under its own name (reused_receipts[ROSTER|P|T|U|K|PSEUDOTRUTH] == this receipt's digest) -- equals
    the record's old (deploy_s03) digest while the record's new (w1r4_now) digest equals the pin."""
    cs = (rec.get('bindings') or {}).get('code_sha256') or {}
    pf = pin.get('producer_files') or {}
    reused = nm in RECEIPT_GUARD_NAME and (guard.get('reused_receipts') or {}).get(RECEIPT_GUARD_NAME[nm]) == receipt_sha
    if not pf or not set(pf) <= set(cs):
        return False
    for f, d in pf.items():
        if cs[f] == d:
            continue
        g = (guard.get('files') or {}).get(f) or {}
        if not (reused and cs[f] == g.get(GUARD_OLD) and g.get(GUARD_NEW) == d):
            return False
    return True


def bind_noise_gates(spec, seed, tot, cfg):
    """Each CL308 producer receipt parsed by its own schema (supplement 02 finding 3; cl308_cpu.py:47-50, 340-372,
    560-624; cl308_gpu.py:236-272, 395-409, 417-452, 572-608). Shared P/T/U/ROSTER: full traversal (no subset), counts
    equal to the expected coverage and to this cache's totals, seed-independence statement, scope bindings, pin
    equivalence. K and pseudo-truth: the requested seed's ten partitions / per-seed record. R, V and the seed seal: the
    requested seed is mandatory; R's numerical, coverage and investigation outcome; the seal's gate digests, code pin,
    registered checkpoint, formal ledger and cache bindings equal the bound receipts."""
    from .release import REGISTERED_CHECKPOINTS
    s = str(seed)
    v, sha = {}, {}
    for nm in NOISE_GATES:
        v[nm], sha[nm] = _bound_json((spec or {}).get(nm), 'noise gate %s' % nm)
        _need(isinstance(v[nm], dict), 'noise gate %s is not a record' % nm)
        if nm not in ('code_pin', 'guard_change'):          # the pin and the GUARD record are records, not gates
            _need(isinstance(v[nm].get('passed'), bool), 'noise gate %s has no passed flag' % nm)
    noise = cfg.get('noise') or {}
    cws = noise.get('cache_windows_sha256')
    _need(isinstance(cws, str) and len(cws) == 64, 'cache windows digest not bound')
    waves = load_waves(cfg)
    base = waves[0]
    seed_wave = [w for w in waves if w['pin_sha'] == sha['code_pin']]
    _need(len(seed_wave) == 1, 'the bound code pin belongs to no configured wave')
    _need(sha['guard_change'] == base['guard_sha'], 'the bound GUARD_CHANGE_RECORD is not wave 1\'s')
    pin, guard = v['code_pin'], base['guard']
    _need(isinstance(pin.get('producer_files'), dict) and pin['producer_files'] and
          isinstance(base['pin'].get('gate_receipts'), dict), 'code pin fields')

    def code_equiv(rec, nm):
        # the seed's own wave pin; a later wave is verified against wave 1, so wave 1 evidence stays valid there
        return code_matches_pin(rec, nm, sha[nm], pin, guard) or code_matches_pin(rec, nm, sha[nm], base['pin'], guard)
    # shared, seed-independent evidence
    exp = {'P_rows_N1': tot['sum_kL'], 'P_rows_N1b': tot['sum_kL'], 'windows': tot['windows']}
    exp.update({'T_rows_%s_%d' % (m, i): tot['sum_kL'] for m in ('N1', 'N1b') for i in range(4)})
    exp.update({'T_rows_N2_%d' % i: tot['n2_actions'] for i in range(2)})
    exp.update({'U_vectors_N1_%d' % i: tot['sum_kL'] for i in range(4)})
    exp.update({'U_vectors_N1b_%d' % i: 14 * tot['sum_kL'] for i in range(4)})
    exp.update({'U_vectors_N2_%d' % i: tot['sum_k'] + tot['sum_L'] for i in range(2)})
    for nm in ('P', 'T', 'U'):
        r = v[nm]
        _need(r.get('gate') == nm and r.get('subset') is None and isinstance(r.get('expected'), dict),
              'gate %s scope (full traversal)' % nm)
        _need(r['expected'] == exp and all((r.get('counts') or {}).get(k) == x for k, x in exp.items()),
              'gate %s coverage differs from this cache' % nm)
        _need(isinstance(r.get('seed_independence'), str) and r['seed_independence'], 'gate %s seed independence' % nm)
        _need((r.get('bindings') or {}).get('cache_windows_sha256') == cws, 'gate %s cache binding' % nm)
        _need(code_equiv(r, nm), 'gate %s code differs from the producer pin' % nm)
    _need(code_equiv(v['ROSTER'], 'ROSTER'), 'gate ROSTER code differs from the producer pin')
    # supplement 06 (ruling item 3): ROSTER is the one listed by the pin of the seed's own wave (wave 2 re-runs ROSTER for
    # all three seeds, so 20261008's ledger checks enter the bound chain); P, T, U stay the ones wave 1's pin lists
    _need(isinstance(seed_wave[0]['pin'].get('gate_receipts'), dict) and
          seed_wave[0]['pin']['gate_receipts'].get('ROSTER') == sha['ROSTER'],
          "the bound ROSTER receipt is not the one listed by its wave's pin")
    for nm, pin_name in (('P', 'P'), ('T', 'T'), ('U', 'U')):
        _need(base['pin']['gate_receipts'].get(pin_name) == sha[nm], 'wave 1 pin does not list the bound %s receipt' % nm)
    # K: the requested seed's ten partitions
    k = v['K']
    kc = k.get('counts') or {}
    rows = {'N1': tot['sum_kL'], 'N1b': tot['sum_kL'], 'N2': tot['n2_actions']}
    _need(k.get('gate') == 'K' and all(kc.get('K_rows|%s|%s|%d' % (s, m, i)) == rows[m] for m, i in CL308_PARTITIONS),
          'gate K does not cover this seed')
    _need(all(('%s|%s|%d' % (s, m, i)) in (k.get('partition_stats') or {}) for m, i in CL308_PARTITIONS),
          'gate K partition statistics for this seed')
    _need(all(kc.get('K_kind_0|%s|N2|%d' % (s, i)) == tot['windows'] and kc.get('K_kind_1|%s|N2|%d' % (s, i)) == tot['sum_k']
              and kc.get('K_kind_2|%s|N2|%d' % (s, i)) == tot['sum_kL'] for i in range(2)), 'gate K N2 kinds')
    _need(code_equiv(k, 'K') and (k.get('bindings') or {}).get('cache_windows_sha256') == cws, 'gate K bindings')
    # pseudo-truth: per-seed record
    p = v['pseudo_reference_array']
    ps = (p.get('per_seed') or {}).get(s)
    _need(p.get('gate') == 'PSEUDOTRUTH' and isinstance(ps, dict), 'pseudo-truth receipt does not cover this seed')
    _need(ps.get('windows') == tot['windows'] and ps.get('actions') == tot['n2_actions'] and
          ps.get('scorable') == tot['windows'], 'pseudo-truth counts for this seed')
    _need(not p['passed'] or (p.get('status') == PSEUDO_STATUS and p.get('real_passed') is True and
                              p.get('fixtures_passed') is True), 'pseudo-truth status')
    _need(code_equiv(p, 'pseudo_reference_array') and (p.get('bindings') or {}).get('cache_windows_sha256') == cws,
          'pseudo-truth bindings')
    # R, V: requested seed mandatory
    r = v['R']
    _need(r.get('gate') == 'R' and str(r.get('seed')) == s, 'gate R does not name this seed')
    _need(code_equiv(r, 'R'), 'gate R code differs from the producer pin')
    rc = r.get('counts') or {}
    _need(rc.get('windows') == tot['replaceable'] and rc.get('rows') == tot['sum_kL'], 'gate R coverage')
    inv_needed = r.get('needs_investigation_gt_1e-4_m')
    _need(isinstance(inv_needed, bool) and isinstance(r.get('numeric_ok'), bool) and isinstance(r.get('coverage_ok'), bool),
          'gate R numerical fields')
    r_ok = r['numeric_ok'] and r['coverage_ok'] and r.get('t1d_stop') is False and         (not inv_needed or (isinstance(r.get('investigation'), dict) and r['investigation'].get('explained') is True))
    _need(r_ok == r['passed'], 'gate R pass flag differs from its numerical, coverage and investigation outcome')
    vv = v['V']
    _need(vv.get('gate') == 'V' and str(vv.get('seed')) == s, 'gate V does not name this seed')
    _need(code_equiv(vv, 'V'), 'gate V code differs from the producer pin')
    vc = vv.get('counts') or {}
    _need(not vv['passed'] or (vc.get('shards') == tot['windows'] == vc.get('equal') and vc.get('actions') == tot['n2_actions']
                               and vv.get('files_left') == 0), 'gate V coverage')
    # seed seal
    se = v['positive_seal']
    _need(str(se.get('seed')) == s, 'seed seal does not name this seed')
    parts = se.get('partitions') or {}
    _need(sorted(parts) == sorted('%s|%s|%d' % (s, m, i) for m, i in CL308_PARTITIONS) and
          all(int((x or {}).get('failures', -1)) == 0 for x in parts.values()), 'seed seal partitions')
    want = {n: sha[n if n != 'PSEUDOTRUTH' else 'pseudo_reference_array'] for n in SEAL_GATE_KEYS}
    want.update({'R_%s' % s: sha['R'], 'V_%s' % s: sha['V']})
    _need(se.get('gate_receipts_sha256') == want, 'seed seal gate digests differ from the bound receipts')
    _need(se.get('code_pin_sha256') == sha['code_pin'], 'seed seal code pin')
    ck = se.get('checkpoint') or {}
    _need(ck.get('sha256') == REGISTERED_CHECKPOINTS[int(seed)], 'seed seal checkpoint is not the registered one')
    led = cfg['ledgers'][s]
    _need(se.get('formal_ledger') == {'HEADER.json': led['header_sha256'], 'INDEX.json': led['index_sha256'],
                                      'ACTION_IDENTITIES.jsonl': led.get('identities_sha256')}, 'seed seal formal ledger')
    _need(se.get('cache_windows_sha256') == cws, 'seed seal cache binding')
    _need(se.get('identity_map_sha256') == seed_wave[0]['imap_sha'], "seed seal identity map is not its wave's")
    _need(isinstance(se.get('manifest_sha256'), str), 'seed seal manifest digest')
    out = {nm: {'status': 'pass' if v[nm].get('passed', True) else 'fail', 'sha256': sha[nm]} for nm in NOISE_GATES}
    out['R']['investigation_required'] = inv_needed
    return out


def same_pin_all_seeds(cfg):
    """Supplement 04: seeds share the pin of their wave; waves are verified against wave 1 (load_waves)."""
    check_seed_pins(cfg, load_waves(cfg))


REGISTERED_POPULATION = {           # spec row 269 (B:12-13; B2:7-9; StageA:9-11) and input row 30 / row 203 (CL429)
    'training': {'shards': 100, 'raw_scenes': 48379, 'converted': 48379, 'conversion_failures': 0,
                 'native_exclusions': 69, 'retained_scenes': 48310, 'training_targets': 486484, 'batch': 128,
                 'steps_per_epoch': 3801, 'epochs': 100, 'updates_per_seed': 380100,
                 'native_exclusions_by_reason': [['IndexError: index 0 is out of bounds for axis 0 with size 0', 51],
                                                 ["TypeError: 'NoneType' object is not iterable", 18]]},
    'evaluation': {'shards': 20, 'raw_scenes': 5867, 'converted': 5867, 'conversion_failures': 0,
                   'windows_before_native': 5867, 'native_exclusions': 9, 'cached': 5858},
    'cl429': {'records': 36854, 'fast_records': 31736, 'high_speed_records': 19468,
              'records_sha256': '4e95462a0ca88eb6c0402fddb0892ee4640e9081736f6470238bebf2a079b681'}}
REG_KEYS = {side: sorted(v) for side, v in REGISTERED_POPULATION.items()}


def training_config(spec, seed):
    """Epochs, batch and seed from the authenticated per-seed training configuration (CL213 config_actual_<seed>.json:
    fields.max_epochs / train_batch_size / seed .value)."""
    tc, sha = _bound_json(((spec or {}).get('training_config') or {}).get(str(seed)), 'training configuration')
    try:
        f = tc['fields']
        out = {'epochs': int(f['max_epochs']['value']), 'batch': int(f['train_batch_size']['value']),
               'seed': int(f['seed']['value'])}
    except (KeyError, TypeError, ValueError):
        raise Stop('population_receipt', 'training configuration fields')
    if out['seed'] != int(seed):
        raise Stop('population_receipt', 'training configuration names another seed')
    return out, sha


def bind_population(spec, n_prenative, n_cache, n_excluded, n_native_failures, seed, mode, cl429_counts):
    if not spec:
        raise Stop('population_receipt', 'no population receipts bound')
    reg = spec.get('registered')
    if not isinstance(reg, dict) or {s: sorted(v) for s, v in reg.items() if isinstance(v, dict)} != REG_KEYS:
        raise Stop('population_registered', 'registered expectation absent or incomplete')
    if mode == 'real' and reg != REGISTERED_POPULATION:
        raise Stop('population_registered', 'registered expectation differs from the specification')
    tcfg, tcfg_sha = training_config(spec, seed)
    conv, s1 = _bound_json(spec.get('eval_conversion'), 'evaluation conversion summary')
    inp, s2 = _bound_json(spec.get('eval_input'), 'evaluation input summary')
    tsum, s3 = _bound_json(spec.get('training_summary'), 'training summary')
    tagg, s4 = _bound_json(spec.get('training_aggregate'), 'training aggregate')
    try:
        ev = {'shards': int(conv['shards']), 'raw_scenes': int(conv['scenarios']), 'converted': int(conv['converted']),
              'conversion_failures': int(conv['failures']), 'windows_before_native': int(inp['windows_before']),
              'native_exclusions': int(inp['excluded_empty_masks']), 'cached': int(inp['windows_after'])}
        sh = tagg['shards']
        reasons = {}
        for x in sh:
            for k, v in (x.get('skip_categories') or {}).items():
                reasons[k] = reasons.get(k, 0) + int(v)
        tr = {'shards': len(sh), 'raw_scenes': sum(int(x['scenarios']) for x in sh),
              'converted': sum(int(x['converted']) for x in sh),
              'native_exclusions': sum(int(x['preprocess_skipped']) for x in sh),
              'training_targets': sum(int(x['samples']) for x in sh)}
        tr['conversion_failures'] = tr['raw_scenes'] - tr['converted']
        tr['retained_scenes'] = tr['converted'] - tr['native_exclusions']
        tr['native_exclusions_by_reason'] = sorted([k, v] for k, v in reasons.items())
        batch, epochs = tcfg['batch'], tcfg['epochs']
        tr.update(batch=batch, steps_per_epoch=int(tsum['steps_per_epoch']), epochs=epochs)
        tr['updates_per_seed'] = tr['steps_per_epoch'] * epochs
        skips_summary = {k: int(v) for k, v in (tsum.get('skips') or {}).items()}
        reader_samples = int((tagg.get('reader') or {}).get('samples', tsum['samples']))
    except (KeyError, TypeError, ValueError):
        raise Stop('population_receipt', 'receipt fields')
    checks = {
        'eval_converted_plus_failures': ev['converted'] + ev['conversion_failures'] == ev['raw_scenes'],
        'eval_before_native_equals_census': ev['windows_before_native'] == n_prenative == ev['converted'],
        'eval_cached_equals_cache': ev['cached'] == n_cache,
        'eval_exclusions_equal_exception_manifest': ev['native_exclusions'] == n_excluded == n_native_failures,
        'eval_before_minus_exclusions': ev['windows_before_native'] - ev['native_exclusions'] == ev['cached'],
        'training_shards': tr['shards'] == int(tsum['shards']),
        'training_scenes': tr['raw_scenes'] == int(tsum['scenarios']),
        'training_targets': tr['training_targets'] == int(tsum['samples']) == reader_samples,
        'training_exclusions_by_reason': skips_summary == reasons and sum(reasons.values()) == tr['native_exclusions'],
        'training_steps_per_epoch': tr['steps_per_epoch'] == -(-tr['training_targets'] // batch)}
    bad = [k for k, v in checks.items() if not v]
    if bad:
        raise Stop('population_receipt', 'receipts do not reconcile')
    diff = [k for side, d in (('training', tr), ('evaluation', ev), ('cl429', cl429_counts))
            for k, v in reg[side].items() if d.get(k) != v]
    if diff:
        raise Stop('population_registered', 'receipt counts differ from the registered counts')
    return {'training': tr, 'evaluation': ev,
            'cl429': {k: cl429_counts[k] for k in ('records', 'fast_records', 'high_speed_records')},
            'checks': checks, 'registered_compared': True,
            'receipts_sha256': {'eval_conversion': s1, 'eval_input': s2, 'training_summary': s3,
                                'training_aggregate': s4},
            'training_config': {'seed': int(seed), 'sha256': tcfg_sha}}
