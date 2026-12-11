"""CL436 supplements 04 and 05: CL308 waves -- section 1 (reused wave-1 receipts under GUARD_CHANGE_RECORD.json) and
plan A (ruling fef85b26), widened by supplement 05 to the three seed-binding files: wave 2 appends 20261008 to the four
seed tables of cl308_common.py, one seed block to cl308_config.json and its read-only binds to sandbox.sh. Each check mutates one
bound file of a two-wave stand-in package (rewritten under a new path and rebound by digest) and asserts the reader's
exact refusal, or asserts a positive property of the unmutated package."""
import copy
import hashlib
import json
import os

import numpy as np

SEEDS = (20261006, 20261007, 20261008)


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _rebind(ent, data, tag):
    """Write mutated bytes next to the bound file and return the new [path, sha256]."""
    p = ent[0] + '.' + tag
    with open(p, 'xb') as f:
        f.write(data)
    return [p, _sha(data)]


def _jload(ent):
    with open(ent[0], encoding='utf-8') as f:
        return json.load(f)


def _jbytes(obj):
    return (json.dumps(obj, indent=1, sort_keys=True) + '\n').encode('utf-8')


def wave_checks(root):
    from standin.cohort import default_layout, make_cohort
    from womdr import inputs as IN
    from womdr import noise as NZ
    from womdr import receipts as RCP
    from womdr import release as REL
    from womdr.common import Stop
    rng = np.random.Generator(np.random.PCG64(11))
    base = json.loads(json.dumps(make_cohort(os.path.join(root, 'cohort'), default_layout(rng, 160))))
    cache = IN.Cache(base['cache'])
    metas = {w: cache.load(i, arrays=False)[0] for i, w in enumerate(cache.ids)}
    tot = RCP.roster_totals(cache.ids, metas)
    chk, n = {}, [0]

    def outcome(cfg, seed, seal=False):
        try:
            RCP.same_pin_all_seeds(cfg)
            g = RCP.bind_noise_gates(cfg['noise_gates'][str(seed)], seed, tot, cfg)
            if seal:
                NZ.Seal(cfg['noise'], seed, cfg, cache, metas, None)
            return 'pass' if all(v['status'] == 'pass' for v in g.values()) else 'gate_not_passed'
        except Stop as e:
            return (e.category, e.detail)

    def tag():
        n[0] += 1
        return 'mut%02d' % n[0]

    def set_everywhere(cfg, old_sha, new_ent):
        """Replace a bound entry wherever the configuration names it (waves and per-seed gates)."""
        for w in cfg['noise']['waves']:
            for k, e in list(w.items()):
                if isinstance(e, list) and e[1] == old_sha:
                    w[k] = new_ent
        for s in cfg['noise_gates']:
            for k, e in list(cfg['noise_gates'][s].items()):
                if isinstance(e, list) and e[1] == old_sha:
                    cfg['noise_gates'][s][k] = new_ent

    w1, w2 = base['noise']['waves']
    # ------------------------------------------------------------------ positives on the unmutated package
    for s in SEEDS:
        chk['s04_base_binds_%d' % s] = outcome(base, s, seal=True) == 'pass'
    guard = _jload(w1['guard_change'])
    pin1, pin2 = _jload(w1['code_pin']), _jload(w2['code_pin'])
    gP = base['noise_gates'][str(SEEDS[2])]['P']
    recP = _jload(gP)
    chk['s04_shared_receipt_needs_wave1_pin'] = (not RCP.code_matches_pin(recP, 'P', gP[1], pin2, guard)) and \
        RCP.code_matches_pin(recP, 'P', gP[1], pin1, guard)
    chk['s04_shared_receipts_recorded_old_digests'] = all(
        (_jload(base['noise_gates'][str(SEEDS[0])][k]).get('bindings') or {}).get('code_sha256', {}).get(f) ==
        guard['files'][f]['deploy_s03'] for k in ('ROSTER', 'P', 'T', 'U', 'K', 'pseudo_reference_array')
        for f in ('cl308_common.py', 'sandbox.sh'))
    three = ('cl308_common.py', 'cl308_config.json', 'sandbox.sh')
    chk['s05_wave_pins_differ_only_in_three_files'] = \
        {k: v for k, v in pin1['producer_files'].items() if k not in three} == \
        {k: v for k, v in pin2['producer_files'].items() if k not in three} and \
        all(pin1['producer_files'][f] != pin2['producer_files'][f] for f in three)
    seals = {}
    for s in SEEDS:
        sl = NZ.Seal(base['noise'], s, base, cache, metas, None)
        seals[s] = (os.path.relpath(sl.gates, root), os.path.relpath(sl.data, root))
    chk['s04_seal_selects_own_wave'] = seals[SEEDS[0]][1].endswith(os.path.join('w1', 'data')) and \
        seals[SEEDS[1]][1].endswith(os.path.join('w1', 'data')) and seals[SEEDS[2]][1].endswith(os.path.join('w2', 'data'))
    cd = REL.configured_digests(base, SEEDS[0])['cl308_gates_all_seeds']
    chk['s04_release_binds_both_commons_pins_maps_guard_deviation'] = all(
        e[1] in cd for e in (w1['common_py'], w2['common_py'], w1['code_pin'], w2['code_pin'], w1['identity_map'],
                             w2['identity_map'], w1['guard_change'], w2['deviation']))
    chk['s05_release_binds_both_configs_and_sandboxes'] = all(
        e[1] in cd for e in (w1['config_json'], w2['config_json'], w1['sandbox_sh'], w2['sandbox_sh']))

    # ------------------------------------------------------------------ section 1 refusals
    def mut_guard(fn, label, want, seed=SEEDS[0]):
        cfg = copy.deepcopy(base)
        g = copy.deepcopy(guard)
        fn(g)
        ne = _rebind(w1['guard_change'], _jbytes(g), tag())
        set_everywhere(cfg, w1['guard_change'][1], ne)
        got = outcome(cfg, seed)
        chk['s04_%s' % label] = got == want
        return got
    mut_guard(lambda g: g['reused_receipts'].pop('P'), 'refuse_old_digest_not_listed_as_reused',
              ('receipt_binding', 'gate P code differs from the producer pin'))
    mut_guard(lambda g: g['reused_receipts'].update(P=g['reused_receipts']['T'], T=g['reused_receipts']['P']),
              'refuse_reused_under_another_name', ('receipt_binding', 'gate P code differs from the producer pin'))
    mut_guard(lambda g: g['files']['cl308_common.py'].__setitem__('w1r4_now', '1' * 64),
              'refuse_guard_new_digest_not_the_pin', ('receipt_binding', 'gate P code differs from the producer pin'))
    mut_guard(lambda g: g['files']['sandbox.sh'].__setitem__('deploy_s03', '2' * 64),
              'refuse_guard_old_digest_not_recorded', ('receipt_binding', 'gate P code differs from the producer pin'))
    mut_guard(lambda g: g['dispatches'].__setitem__('RESUME3', '3' * 64), 'refuse_guard_other_dispatch',
              ('receipt_binding', 'GUARD_CHANGE_RECORD does not establish the approved reuse'))
    mut_guard(lambda g: g['reuse_checks'].__setitem__('only_install_guards_and_BLOCKED_changed', False),
              'refuse_guard_reuse_check_false', ('receipt_binding', 'GUARD_CHANGE_RECORD does not establish the approved reuse'))
    # a per-seed receipt (R) recorded under the old digests is not covered by the reuse
    cfg = copy.deepcopy(base)
    r = _jload(cfg['noise_gates'][str(SEEDS[0])]['R'])
    r['bindings']['code_sha256'] = dict(r['bindings']['code_sha256'], **{f: guard['files'][f]['deploy_s03']
                                                                          for f in ('cl308_common.py', 'sandbox.sh')})
    cfg['noise_gates'][str(SEEDS[0])]['R'] = _rebind(cfg['noise_gates'][str(SEEDS[0])]['R'], _jbytes(r), tag())
    chk['s04_refuse_per_seed_receipt_under_old_digest'] = outcome(cfg, SEEDS[0]) == \
        ('receipt_binding', 'gate R code differs from the producer pin')
    # the seed binds another GUARD record than wave 1's
    cfg = copy.deepcopy(base)
    g = copy.deepcopy(guard)
    g['note'] = 'another record'
    cfg['noise_gates'][str(SEEDS[0])]['guard_change'] = _rebind(w1['guard_change'], _jbytes(g), tag())
    chk['s04_refuse_guard_not_wave1'] = outcome(cfg, SEEDS[0]) == \
        ('receipt_binding', "the bound GUARD_CHANGE_RECORD is not wave 1's")

    # supplement 06 item 1 on wave 1: the pin's config must equal wave 1's bound cl308_config.json
    cfg = copy.deepcopy(base)
    p = copy.deepcopy(pin1)
    p['config'] = dict(p['config'], batch_size=64)
    set_everywhere(cfg, w1['code_pin'][1], _rebind(w1['code_pin'], _jbytes(p), tag()))
    chk['s06_refuse_wave1_pin_config_not_its_file'] = outcome(cfg, SEEDS[0]) == \
        ('receipt_binding', 'wave 1 pin config differs from its cl308_config.json')

    # ------------------------------------------------------------------ section 2 refusals (plan A)
    def mut_pin2(fn, label, want):
        cfg = copy.deepcopy(base)
        p = copy.deepcopy(pin2)
        fn(p)
        ne = _rebind(w2['code_pin'], _jbytes(p), tag())
        set_everywhere(cfg, w2['code_pin'][1], ne)
        got = outcome(cfg, SEEDS[0])
        chk['s04_%s' % label] = got == want
        return got
    beyond = ('receipt_binding', 'wave 2 pin differs from wave 1 beyond the three seed-binding files')
    mut_pin2(lambda p: p['producer_files'].__setitem__('cl308_forward.py', '4' * 64), 'refuse_wave2_pin_fourth_file',
             beyond)
    mut_pin2(lambda p: p['all_code_sha256'].__setitem__('other.py', '4' * 64), 'refuse_wave2_pin_other_code_file', beyond)
    # supplement 06: stage.sh may be either known version; the pin's config must be its own wave's cl308_config.json
    stage_bad = ('receipt_binding', 'stage.sh is not one of the two known versions')
    mut_pin2(lambda p: p['all_code_sha256'].__setitem__('stage.sh', '4' * 64), 'refuse_wave2_stage_sh_third', stage_bad)
    mut_pin2(lambda p: p['all_code_sha256'].pop('stage.sh'), 'refuse_wave2_stage_sh_absent', stage_bad)
    mut_pin2(lambda p: p['all_code_sha256'].__setitem__('stage.sh', RCP.STAGE_SH_VERSIONS[0]),
             'accept_wave2_stage_sh_wave1_version', 'pass')
    with open(w1['config_json'][0], encoding='utf-8') as f:
        cfg1_doc = json.load(f)
    mut_pin2(lambda p: p.__setitem__('config', cfg1_doc), 'refuse_wave2_pin_config_not_its_file',
             ('receipt_binding', 'wave 2 pin config differs from its cl308_config.json'))
    mut_pin2(lambda p: p.__setitem__('config', json.dumps(p['config'])), 'accept_wave2_pin_config_as_json_text', 'pass')
    mut_pin2(lambda p: p.__setitem__('batch_size', 64), 'refuse_wave2_pin_other_field', beyond)
    mut_pin2(lambda p: p['producer_files'].__setitem__('cl308_config.json', '5' * 64), 'refuse_wave2_pin_not_its_config',
             ('receipt_binding', 'wave 2 pin does not bind its cl308_config.json'))
    mut_pin2(lambda p: p['producer_files'].__setitem__('sandbox.sh', '5' * 64), 'refuse_wave2_pin_not_its_sandbox',
             ('receipt_binding', 'wave 2 pin does not bind its sandbox.sh'))
    mut_pin2(lambda p: p['producer_files'].__setitem__('cl308_common.py', '5' * 64), 'refuse_wave2_pin_not_its_common',
             ('receipt_binding', 'wave 2 pin does not bind its cl308_common.py'))

    def mut_file2(fname, fn, label, want, cfg_fn=None):
        """Rewrite one wave-2 seed-binding file, rebind it in the wave-2 pin (producer and all-code digests) and in the
        deviation record, and assert the outcome for seed 20261006 (every seed verifies all waves)."""
        key = RCP.SEED_FILES[fname]
        cfg = copy.deepcopy(base)
        with open(w2[key][0], encoding='utf-8') as f:
            text = f.read()
        new = fn(text)
        assert new != text, label
        ce = _rebind(w2[key], new.encode('utf-8'), tag())
        p = copy.deepcopy(pin2)
        p['producer_files'][fname] = p['all_code_sha256'][fname] = ce[1]
        if fname == 'cl308_config.json':                # the pin stores the parsed file (supplement 06 item 1)
            try:
                p['config'] = json.loads(new)
            except ValueError:
                p['config'] = None
        pe = _rebind(w2['code_pin'], _jbytes(p), tag())
        with open(w2['deviation'][0], encoding='utf-8') as f:
            dv = json.load(f)
        dv['files'][fname]['new_sha256'] = ce[1]
        if fname == 'cl308_common.py':
            dv['new_sha256'] = ce[1]
        de = _rebind(w2['deviation'], _jbytes(dv), tag())
        cfg['noise']['waves'][1].update({key: ce, 'code_pin': pe, 'deviation': de})
        set_everywhere(cfg, w2['code_pin'][1], pe)
        if cfg_fn:
            cfg_fn(cfg)
        got = outcome(cfg, SEEDS[0])
        chk['s0%d_%s' % (4 if fname == 'cl308_common.py' else 5, label)] = got == want
        return got

    def mut_common2(fn, label, want):
        return mut_file2('cl308_common.py', fn, label, want)
    led06 = base['ledgers'][str(SEEDS[0])]['header_sha256']
    mut_common2(lambda t: t.replace(led06, '6' * 64, 1), 'refuse_wave2_table_value_changed',
                ('receipt_binding', 'LEDGER_SHA is not the earlier table with the new seed appended'))
    mut_common2(lambda t: t.replace("SEEDS = ('20261006', '20261007', '20261008')",
                                    "SEEDS = ('20261006', '20261008', '20261007')", 1), 'refuse_wave2_seeds_reordered',
                ('receipt_binding', 'SEEDS is not the earlier tuple with one seed appended'))
    mut_common2(lambda t: t.replace("EXP = {'N1': 1, 'N2': 2, 'N1b': 3}", "EXP = {'N1': 1, 'N2': 2, 'N1b': 4}", 1),
                'refuse_wave2_other_line_changed', ('receipt_binding', 'cl308_common.py changed outside the four seed tables'))
    mut_common2(lambda t: t.replace("TRAIN_CONFIG = {", "TRAIN_CONFIG = {\n", 1), 'accept_wave2_whitespace_inside_table',
                'pass')
    # deviation record naming only one digest
    cfg = copy.deepcopy(base)
    with open(w2['deviation'][0], encoding='utf-8') as f:
        dv = json.load(f)
    dv['old_sha256'] = dv['files']['cl308_common.py']['old_sha256'] = 'see wave 1'
    dv['diff'] = dv['diff'].replace(w1['common_py'][1], '')
    cfg['noise']['waves'][1]['deviation'] = _rebind(w2['deviation'], _jbytes(dv), tag())
    chk['s04_refuse_deviation_one_digest'] = outcome(cfg, SEEDS[0]) == \
        ('receipt_binding', 'deviation record does not name both digests')
    # identity map: the new seed missing / another row field changed
    for label, fn, want in (
            ('refuse_wave2_imap_without_new_seed', lambda r: r[0]['formal_shards'].pop(str(SEEDS[2])),
             ('receipt_binding', 'wave 2 identity map changes an earlier entry')),
            ('refuse_wave2_imap_fold_changed', lambda r: r[1].__setitem__('fold', (r[1]['fold'] + 1) % 5),
             ('receipt_binding', 'wave 2 identity map changes an earlier entry')),
            ('refuse_wave2_imap_reordered', lambda r: r.insert(0, r.pop(1)),
             ('receipt_binding', 'identity maps differ in keys'))):
        cfg = copy.deepcopy(base)
        with open(w2['identity_map'][0], encoding='utf-8') as f:
            rows = [json.loads(x) for x in f if x.strip()]
        fn(rows)
        data = ''.join(json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n'
                       for x in rows).encode('utf-8')
        ne = _rebind(w2['identity_map'], data, tag())
        cfg['noise']['waves'][1]['identity_map'] = ne
        chk['s04_%s' % label] = outcome(cfg, SEEDS[0]) == want
    # seed 3 with wave-1 evidence that does not cover it / with the wave-1 pin
    cfg = copy.deepcopy(base)
    cfg['noise_gates'][str(SEEDS[2])]['K'] = base['noise_gates'][str(SEEDS[0])]['K']
    chk['s04_refuse_seed3_wave1_K'] = outcome(cfg, SEEDS[2]) == ('receipt_binding', 'gate K does not cover this seed')
    cfg = copy.deepcopy(base)
    cfg['noise_gates'][str(SEEDS[2])]['pseudo_reference_array'] = base['noise_gates'][str(SEEDS[0])]['pseudo_reference_array']
    chk['s04_refuse_seed3_wave1_pseudotruth'] = outcome(cfg, SEEDS[2]) == \
        ('receipt_binding', 'pseudo-truth receipt does not cover this seed')
    cfg = copy.deepcopy(base)
    cfg['noise_gates'][str(SEEDS[2])]['code_pin'] = w1['code_pin']
    chk['s04_refuse_seed3_wave1_pin'] = outcome(cfg, SEEDS[2]) == \
        ('receipt_binding', 'gate ROSTER code differs from the producer pin')
    # supplement 06 item 3: ROSTER is the one its own wave's pin lists
    cfg = copy.deepcopy(base)
    cfg['noise_gates'][str(SEEDS[2])]['ROSTER'] = base['noise_gates'][str(SEEDS[0])]['ROSTER']
    chk['s06_refuse_seed3_wave1_roster'] = outcome(cfg, SEEDS[2]) == \
        ('receipt_binding', "the bound ROSTER receipt is not the one listed by its wave's pin")
    cfg = copy.deepcopy(base)
    cfg['noise_gates'][str(SEEDS[0])]['ROSTER'] = base['noise_gates'][str(SEEDS[2])]['ROSTER']
    chk['s06_refuse_seed1_wave2_roster'] = outcome(cfg, SEEDS[0]) == \
        ('receipt_binding', 'gate ROSTER code differs from the producer pin')
    chk['s06_seed3_roster_is_wave2'] = base['noise_gates'][str(SEEDS[2])]['ROSTER'][1] == \
        pin2['gate_receipts']['ROSTER'] != pin1['gate_receipts']['ROSTER'] == base['noise_gates'][str(SEEDS[0])]['ROSTER'][1]
    cfg = copy.deepcopy(base)
    cfg['noise_gates'][str(SEEDS[0])]['code_pin'] = ['/nonexistent', '7' * 64]
    try:
        RCP.same_pin_all_seeds(dict(cfg, noise_gates={str(SEEDS[0]): {'code_pin': w1['code_pin']},
                                                      str(SEEDS[1]): {'code_pin': ['x', '7' * 64]}}))
        chk['s04_refuse_seed_pin_of_no_wave'] = False
    except Stop as e:
        chk['s04_refuse_seed_pin_of_no_wave'] = e.detail == 'a seed binds a pin of no configured wave'
    # the seal's wave must also be the configured gates directory
    cfg = copy.deepcopy(base)
    cfg['noise']['waves'][1]['gates_dir'] = w1['gates_dir']
    try:
        NZ.Seal(cfg['noise'], SEEDS[2], cfg, cache, metas, None)
        chk['s04_seal_refuses_wave_dir_mismatch'] = False
    except Stop as e:
        chk['s04_seal_refuses_wave_dir_mismatch'] = (e.category, e.detail) == \
            ('noise_seal', 'the seal names no configured wave (pin, identity map, gates directory)')
    # ------------------------------------------------------------------ supplement 05: cl308_config.json
    def jedit(fn):
        def go(t):
            d = json.loads(t)
            fn(d)
            return json.dumps(d, indent=1, sort_keys=True) + '\n'
        return go
    one_block = ('receipt_binding', 'cl308_config.json is not the earlier file with one seed block added')
    mut_file2('cl308_config.json', jedit(lambda d: d['binds']['20261007']['bound_import_sha256'].update(
        {'torch/serialization.py': '8' * 64})), 'refuse_wave2_config_earlier_block_value', one_block)
    mut_file2('cl308_config.json', jedit(lambda d: d.__setitem__('batch_size', 64)), 'refuse_wave2_config_other_key',
              one_block)
    mut_file2('cl308_config.json', jedit(lambda d: d['binds'].__setitem__('20261009', d['binds']['20261008'])),
              'refuse_wave2_config_two_new_blocks', one_block)
    with open(w1['config_json'][0], encoding='utf-8') as f:
        cfg1_text = f.read()
    mut_file2('cl308_config.json', lambda t: cfg1_text, 'refuse_wave2_config_without_new_block', one_block)
    mut_file2('cl308_config.json', jedit(lambda d: d['binds']['20261008'].pop('bound_source_sha256')),
              'refuse_wave2_config_new_block_fields',
              ('receipt_binding', 'cl308_config.json new seed block fields differ from the last earlier seed block'))
    mut_file2('cl308_config.json', jedit(lambda d: d['binds']['20261008'].__setitem__('path', '/synthetic/other.json')),
              'refuse_wave2_config_new_block_other_training_config',
              ('receipt_binding', 'cl308_config.json new seed block does not name the TRAIN_CONFIG entry of cl308_common.py'))
    mut_file2('cl308_config.json', lambda t: t.replace('\n "batch_size"', '\n  "batch_size"', 1),
              'accept_wave2_config_reformatted', 'pass')

    # ------------------------------------------------------------------ supplement 05: sandbox.sh
    bad = ('receipt_binding',
           'sandbox.sh adds a line other than a binding of the new seed ledger, checkpoint or training configuration')
    code_line = '   --ro-bind "$T/code" "$T/code" --bind "$T/work" "$T/work"'
    led8_line = '   --ro-bind "$LEDGER/ledger_20261008" "$LEDGER/ledger_20261008"'
    ck8_line = '   --ro-bind "$CK8" "$CK8" --ro-bind "$CF8" "$CF8"'

    def before(anchor, line):
        return lambda t: t.replace(anchor, line + '\n' + anchor, 1)
    mut_file2('sandbox.sh', before(code_line, '   --ro-bind /etc/hostname /etc/hostname'),
              'refuse_wave2_sandbox_unrelated_bind', bad)
    mut_file2('sandbox.sh', lambda t: t.replace('(synthetic stand-in of the pinned sandbox.sh layout)',
                                                '(three seeds)', 1),
              'refuse_wave2_sandbox_earlier_line_changed',
              ('receipt_binding', 'sandbox.sh changes, removes or reorders an earlier line'))
    mut_file2('sandbox.sh', before('A=(--unshare-all', 'LEDGER=/elsewhere'), 'refuse_wave2_sandbox_redefines_variable',
              bad)
    mut_file2('sandbox.sh', before('A=(--unshare-all', 'X8=/etc'), 'refuse_wave2_sandbox_variable_elsewhere', bad)
    mut_file2('sandbox.sh', before('A=(--unshare-all', '# seed 20261008 bindings'), 'refuse_wave2_sandbox_comment_line',
              bad)
    mut_file2('sandbox.sh', lambda t: t.replace(ck8_line, '   --bind "$CK8" "$CK8" --ro-bind "$CF8" "$CF8"', 1),
              'refuse_wave2_sandbox_writable_bind', bad)
    mut_file2('sandbox.sh', before(code_line, '   --setenv CL308_SEED 20261008'), 'refuse_wave2_sandbox_extra_setenv',
              bad)
    mut_file2('sandbox.sh', lambda t: t.replace(ck8_line, '   --ro-bind "$CK8" /tmp/ck --ro-bind "$CF8" "$CF8"', 1),
              'refuse_wave2_sandbox_checkpoint_other_destination', bad)
    mut_file2('sandbox.sh', lambda t: t.replace(led8_line,
                                                '   --ro-bind "$LEDGER/ledger_20261007" "$LEDGER/ledger_20261008"', 1),
              'refuse_wave2_sandbox_ledger_other_source', bad)
    mut_file2('sandbox.sh', lambda t: t.replace('exec bwrap "${A[@]}" "$ENVD/bin/python" "$@"\n',
                                                'exec bwrap "${A[@]}" "$ENVD/bin/python" "$@"\n'
                                                '--ro-bind "$CK8" "$CK8"\n', 1),
              'refuse_wave2_sandbox_line_after_array', bad)
    # the likely real form: 20261008's ledger sits in another directory (phase_b_s3) and is bound onto the in-sandbox
    # location the producer reads (LEDGER_ROOT/ledger_<seed>, cl308_common.py:104, 423)
    other_led = '/elsewhere/phase_b_s3/ledger_20261008'

    def other_parent(cfg):
        cfg['ledgers']['20261008'] = dict(cfg['ledgers']['20261008'], dir=other_led)
    mut_file2('sandbox.sh', lambda t: before('A=(--unshare-all', 'LEDGER3=/elsewhere/phase_b_s3')(t).replace(
        led8_line, '   --ro-bind "$LEDGER3/ledger_20261008" "$LEDGER/ledger_20261008"', 1),
        'accept_wave2_sandbox_ledger_from_other_directory', 'pass', cfg_fn=other_parent)
    mut_file2('sandbox.sh', lambda t: t.replace(led8_line, '   --ro-bind %s "$LEDGER/ledger_20261008"' % other_led, 1),
              'accept_wave2_sandbox_ledger_literal_source', 'pass', cfg_fn=other_parent)
    mut_file2('sandbox.sh', lambda t: t.replace(led8_line, '   --ro-bind %s "$LEDGER/ledger_20261008"' % other_led, 1),
              'refuse_wave2_sandbox_ledger_not_the_configured_one', bad)
    with open(w1['sandbox_sh'][0], encoding='utf-8') as f:
        sb1_text = f.read()
    mut_file2('sandbox.sh', lambda t: sb1_text, 'accept_wave2_sandbox_unchanged', 'pass')
    cfg = copy.deepcopy(base)
    cfg['ledgers'].pop('20261008')
    chk['s05_refuse_new_seed_ledger_not_configured'] = outcome(cfg, SEEDS[0]) == \
        ('receipt_binding', 'the new seed formal ledger is not configured')
    return chk
