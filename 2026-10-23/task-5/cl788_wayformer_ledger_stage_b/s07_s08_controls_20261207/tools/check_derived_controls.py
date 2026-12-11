"""Row D1: the derived control files differ from seed 06's only in seed constants, roots and run-bound pins.

Usage: check_derived_controls.py 07|08 template|final <diff_out>
Each side is normalized with its own values to the same placeholders (longest value first); the normalized texts
must be byte-identical. The derived side's pins are @@tokens@@ (template) or the digests of the seed's own files
(final). A built-in negative changes one character outside every placeholder and must be refused.
"""
from pathlib import Path
from hashlib import sha256
import difflib, json, re, sys

T5 = Path(__file__).resolve().parents[3]
S06 = T5 / 'cl788_wayformer_ledger_stage_b/s06_controls_20261205'
BASE = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207'
SUPP01 = 'SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md'
NAMES = ['controls_s06.py', 'build_package.py', 'make_deployment.py', 'finalize_requests.py', 'build_gpu_launch.py',
         'run_controls_parent.py', 'read_control_outputs_142.sh', 'parse_readback.py', 'make_final_readback.py',
         'verify_final_records.py', 'check_raw_controls.py', 'check_port_mechanics.py']
PINNED = {'make_deployment.py', 'finalize_requests.py', 'build_gpu_launch.py'}


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_bytes())


def one(pattern, text):
    v = set(re.findall(pattern, text))
    if len(v) != 1:
        raise ValueError('pin not unique: ' + pattern)
    return v.pop()


def normalize(text, mapping):
    for value, ph in sorted(mapping.items(), key=lambda kv: -len(kv[0])):
        text = text.replace(value, ph)
    return text


def main(seed2, stage, diff_out):
    seed = '202610' + seed2
    d = BASE / ('s' + seed2)
    req6 = load(S06 / 'PREPARE_REQUEST.json')
    t6 = {n: (S06 / n).read_bytes().decode('utf-8') for n in NAMES}
    if seed2 == '07':
        b_rel = 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'
        dl = load(T5 / 'cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json')
    else:
        b_rel = 'cl807_wayformer_noise_production/PRODUCTION_BINDINGS_CL788_S08_20261206.json'
        dl = load(T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json')
    ck, mc = load(T5 / b_rel)['checkpoints'][seed], dl['artefacts']['model_check']
    m6 = {'controls_s06_20261205_01': '<ROOT>', 'controls_s06': '<MOD>', 'cl788-s06-label-free': '<SCHEMA>', 'S06_': '<TAG>',
          'formal seed06': '<MSG>', req6['checkpoint']['path']: '<CKPT_PATH>', req6['checkpoint']['sha256']: '<CKPT_SHA>',
          req6['original_control']['path']: '<MC_PATH>', req6['original_control']['sha256']: '<MC_SHA>',
          req6['authorization']['dispatch']: '<AUTH_NAME>', req6['authorization']['sha256']: '<AUTH_SHA>',
          'HERE.parents[1]': '<DEPTH>', '20261006': '<SEED>',
          one(r"wanted='([0-9a-f]{64})'", t6['make_deployment.py']): '<PIN_REQ>',
          one(r"sha\(P/'BINDING.json'\)=='([0-9a-f]{64})'", t6['finalize_requests.py']): '<PIN_BIND>',
          one(r"\('EXECUTION_REQUEST.json','([0-9a-f]{64})'\)", t6['build_gpu_launch.py']): '<PIN_EXEC>',
          one(r"\('run_controls_parent.py','([0-9a-f]{64})'\)", t6['build_gpu_launch.py']): '<PIN_PARENT>'}
    ms = {f'controls_s{seed2}_20261207_01': '<ROOT>', f'controls_s{seed2}': '<MOD>', f'cl788-s{seed2}-label-free': '<SCHEMA>',
          f'S{seed2}_': '<TAG>', f'formal seed{seed2}': '<MSG>', ck['path']: '<CKPT_PATH>', ck['sha256']: '<CKPT_SHA>',
          mc['path']: '<MC_PATH>', mc['sha256']: '<MC_SHA>', SUPP01: '<AUTH_NAME>', sha(T5 / 'cl807_wayformer_noise_production' / SUPP01): '<AUTH_SHA>',
          'HERE.parents[2]': '<DEPTH>', seed: '<SEED>'}
    if seed2 == '08':
        m6["'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json'"] = '<BIND>'
        ms["'" + b_rel + "'"] = '<BIND>'
    if stage == 'template':
        ms.update({'@@PREPARE_REQUEST_SHA256@@': '<PIN_REQ>', '@@PREPARED_BINDING_SHA256@@': '<PIN_BIND>',
                   '@@EXECUTION_REQUEST_SHA256@@': '<PIN_EXEC>', '@@PARENT_SHA256@@': '<PIN_PARENT>'})
    else:
        ms.update({sha(d / 'PREPARE_REQUEST.json'): '<PIN_REQ>', sha(d / 'records/prepared_01/BINDING.json'): '<PIN_BIND>',
                   sha(d / 'EXECUTION_REQUEST.json'): '<PIN_EXEC>', sha(d / 'run_controls_parent.py'): '<PIN_PARENT>'})
    results, diffs = [], []
    for n in NAMES:
        dn = n.replace('controls_s06', 'controls_s' + seed2) + ('.template' if stage == 'template' and n in PINNED else '')
        td = (d / dn).read_bytes().decode('utf-8')
        equal = normalize(t6[n], m6) == normalize(td, ms)
        changed = sum(a != b for a, b in zip(t6[n].split('\n'), td.split('\n')))
        results.append(dict(file=dn, source_sha256=sha(S06 / n), derived_sha256=sha(d / dn), changed_lines=changed,
                            same_line_count=t6[n].count('\n') == td.count('\n'), normalized_equal=equal))
        diffs.extend(difflib.unified_diff(t6[n].splitlines(True), td.splitlines(True), 's06/' + n, 's' + seed2 + '/' + dn))
    # built-in negative: one character outside every placeholder
    td = (d / ('controls_s' + seed2 + '.py')).read_bytes().decode('utf-8')
    bad = td.replace("KINDS=('P1','P2','P3')", "KINDS=('P1','P2','P4')")
    negative_refused = bad != td and normalize(t6['controls_s06.py'], m6) != normalize(bad, ms)
    with Path(diff_out).open('x', encoding='utf-8', newline='') as f:
        f.writelines(diffs)
    ok = all(r['normalized_equal'] and r['same_line_count'] for r in results) and negative_refused
    print(json.dumps(dict(seed=seed, stage=stage, files=results, negative_one_char_refused=negative_refused,
                          diff=dict(path=str(diff_out), sha256=sha(diff_out))), indent=1))
    print('RESULT:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(*sys.argv[1:4])
