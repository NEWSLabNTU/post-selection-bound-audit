"""Reader release verification before seed one (spec 13, 19, 23-30, 35-43, 503; CL436 supplement 01 item 5;
supplement 02 findings 1-2).

Release file (JSON), verified in full before any protected lookup:
  run_root            absolute task-owned run root this release authorises (the launch --root must resolve to it)
  seed_order          [20261006, 20261007, 20261008] (registered order)
  label_free_roots    directories of the authenticated label-free inventory; every credential, evidence, ruling and
                      timestamp path must lie inside one of them and outside every protected location (source
                      locators, annotation file, stand-in truth). Paths are checked before any file is read.
  items               every REQUIRED_RELEASE_ITEMS name -> list of {path, sha256}; exactly one entry is the credential
                      envelope CREDENTIAL_<item>.json, the others are its evidence files
  user_release_ruling {path, sha256} of the lead's release ruling
  timestamp_record    {path, sha256} of the authenticated timestamp/push record; it must name push_commit and the
                      ruling's SHA-256
  push_commit         40-hex commit of that push
  locators / annotations  real mode only: source and annotation bindings (metadata validated before access; label
                      payloads are never read or hashed during preflight)
Credential envelope: {item, status: 'pass', date (ISO 8601 with offset, not in the future), seeds (all three for
per-seed items), evidence_sha256 (exactly the item's other files), identities (item-specific, checked here)}.
Item identities checked: checkpoints (registered digests, each named in an evidence file), scientific_freeze (registered
push commit, named in an evidence file), governing_specifications (reader spec and bound addendum), cl308_root_seal
(CL308_ROOT_30.json: 30 sets, bound seed seals), governing_specifications also binds the projection-sign freeze record,
reader spec amendment 01, the three core files and the adapters (supplement 10), final_code_freeze (files / inputs / versions manifest, compared with the
loaded code by `match_manifest`), standin_pass / independent_recomputation / scorer_equivalence (result 'pass', zero
failed checks, evidence digest among the item's files), release_for_this_read / fresh_run_state (this run root).
"""
import datetime
import json
import os
import re
import sys

from . import projection_bindings as PB
from .common import SEEDS, ReleaseRefused, Stop, now, sha256_file

REQUIRED_RELEASE_ITEMS = (
    'cl250_label_free_controls_rows_001_004', 'stage_a_census_and_exception_manifest', 'cl429_tables_bound',
    'training_completion', 'checkpoints', 'scientific_freeze', 'governing_specifications', 'cl308_gates_all_seeds',
    'cl308_root_seal', 'final_code_freeze', 'standin_pass', 'independent_recomputation', 'scorer_equivalence',
    'release_for_this_read', 'fresh_run_state')
PER_SEED_ITEMS = ('cl250_label_free_controls_rows_001_004', 'training_completion', 'checkpoints', 'cl308_gates_all_seeds',
                  'cl308_root_seal', 'scorer_equivalence')
# registered identities (spec 24, 37, 3)
REGISTERED_CHECKPOINTS = {20261006: '6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567',
                          20261007: '980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d',
                          20261008: '240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5'}
SCIENTIFIC_FREEZE_COMMIT = '25271c869a931aa5211a3e80c96396ef4d191af5'
READER_SPEC_SHA256 = '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'
COMMIT_RE = re.compile(r'[0-9a-f]{40}')
SHA_RE = re.compile(r'[0-9a-f]{64}')
CL308_PARTITIONS = [(m, a) for m in ('N1', 'N1b', 'N2') for a in range(4 if m != 'N2' else 2)]
_TOKEN = object()


class VerifiedRelease:
    """Only verify_release constructs this; RealProvider accepts nothing else."""

    def __init__(self, token, summary, run_root, locators, annotations, root30, code_manifest, existence_check=None):
        if token is not _TOKEN:
            raise ReleaseRefused('release state not produced by verify_release')
        self.summary, self.run_root, self.root30, self.code_manifest = summary, run_root, root30, code_manifest
        self._locators, self._annotations = locators, annotations
        self.existence_check = existence_check

    def record(self):
        """Administrative copy for run/RELEASE.json: identities, hashes and time only."""
        return dict(self.summary)


def check_mode(root, mode):
    """(c) A stand-in launch is refused in a root with a release record not written in stand-in mode (fails closed)."""
    p = os.path.join(root, 'run', 'RELEASE.json')
    if mode not in ('real', 'standin'):
        raise Stop('provider_mode', 'unknown mode')
    if mode == 'standin' and os.path.lexists(p):
        try:
            if not os.path.islink(p):
                with open(p, encoding='utf-8') as f:
                    record = json.load(f)
                if isinstance(record, dict) and record.get('mode') == 'standin':
                    return
        except (OSError, ValueError):
            pass
        raise Stop('standin_in_released_root', 'stand-in launch in the root of a real release')


def _inside(path, root):
    p, r = (os.path.normcase(os.path.abspath(q)) for q in (path, root))
    return p == r or p.startswith(r.rstrip(os.sep) + os.sep)


def protected_locations(rel, cfg, mode):
    prot = list(cfg.get('protected_roots') or [])
    if mode == 'standin' and cfg.get('standin_truth'):
        prot.append(os.path.dirname(cfg['standin_truth'][0]))
    for v in (rel.get('locators') or {}).values():
        if isinstance(v, dict) and isinstance(v.get('path'), str):
            prot.append(os.path.dirname(v['path']))
    ann = rel.get('annotations') or {}
    if isinstance(ann.get('path'), str):
        prot.append(os.path.dirname(ann['path']))
    return sorted(set(prot))


def _entries(v):
    if isinstance(v, dict):
        v = [v]
    if not isinstance(v, list) or not v:
        return None
    out = []
    for e in v:
        if not isinstance(e, dict) or not isinstance(e.get('path'), str) or not isinstance(e.get('sha256'), str) or \
                not SHA_RE.fullmatch(e['sha256']):
            return None
        out.append((e['path'], e['sha256']))
    return out


def _parse_date(s):
    try:
        d = datetime.datetime.fromisoformat(s)
    except (TypeError, ValueError):
        return None
    return d if d.tzinfo is not None else None


def configured_digests(cfg, seed):
    """Digests of the inputs a seed binds, per release item (each must be listed by that item)."""
    out = {}
    rc = ((cfg.get('receipts') or {}).get(str(seed)) or {})
    out['cl250_label_free_controls_rows_001_004'] = [v[1] for v in rc.values()]
    ng = ((cfg.get('noise_gates') or {}).get(str(seed)) or {})
    out['cl308_gates_all_seeds'] = [v[1] for v in ng.values() if isinstance(v, list)] + \
        [e[1] for w in ((cfg.get('noise') or {}).get('waves') or []) for k, e in sorted(w.items())
         if isinstance(e, list) and len(e) == 2]          # supplement 04: both common files, pins, maps, records
    ns = ((cfg.get('noise') or {}).get('seal_sha256') or {}).get(str(seed))
    out['cl308_root_seal'] = [ns] if ns else []
    pop = cfg.get('population') or {}
    out['stage_a_census_and_exception_manifest'] = [pop[k][1] for k in ('eval_conversion', 'eval_input') if k in pop] + \
        ([cfg['excluded'][1]] if cfg.get('excluded') else [])
    out['training_completion'] = [pop[k][1] for k in ('training_summary', 'training_aggregate') if k in pop] + \
        ([pop['training_config'][str(seed)][1]] if str(seed) in (pop.get('training_config') or {}) else [])
    out['cl429_tables_bound'] = [(cfg.get('cl429') or {}).get('list_sha256')] if cfg.get('cl429') else []
    return out


def verify_release(path, expected_sha256, cfg, run_root, mode, *, autobot_mechanism=False):
    """Fail closed. Returns VerifiedRelease; any absence, mismatch or out-of-inventory path refuses."""
    if not path or not expected_sha256:
        raise ReleaseRefused('no release supplied')
    old_s0 = os.path.abspath(cfg['s0_features'][str(SEEDS[-1])][0]) if autobot_mechanism else None
    if old_s0 is not None and (os.path.abspath(path) == old_s0 or os.path.realpath(path) == old_s0):
        raise ReleaseRefused('old third-seed S0 is outside the mechanism read scope')
    if not os.path.isfile(path):
        raise ReleaseRefused('release file absent')
    if sha256_file(path) != expected_sha256:
        raise ReleaseRefused('release digest mismatch')
    with open(path, encoding='utf-8') as f:
        rel = json.load(f)
    if rel.get('mode', mode) != mode:
        raise ReleaseRefused('release does not authorise this mode')
    if not isinstance(rel.get('run_root'), str) or os.path.realpath(rel['run_root']) != os.path.realpath(run_root):
        raise ReleaseRefused('release does not authorise this run root')
    if rel.get('seed_order') != list(SEEDS):
        raise ReleaseRefused('release seed order differs from the registered order')
    roots = rel.get('label_free_roots')
    if not isinstance(roots, list) or not roots or not all(isinstance(r, str) and os.path.isabs(r) for r in roots):
        raise ReleaseRefused('label-free inventory absent')
    if old_s0 is not None and any(os.path.abspath(r) == old_s0 for r in roots):
        raise ReleaseRefused('old third-seed S0 is outside the mechanism read scope')
    prot = protected_locations(rel, cfg, mode)
    if any(_inside(p, r) or _inside(r, p) for p in prot for r in roots):
        raise ReleaseRefused('label-free inventory overlaps a protected location')

    resolved_roots = [os.path.realpath(r) for r in roots]
    if old_s0 in resolved_roots:
        raise ReleaseRefused('old third-seed S0 is outside the mechanism read scope')
    if any(_inside(p, r) or _inside(r, p) for p in prot for r in resolved_roots):
        raise ReleaseRefused('resolved inventory overlaps a protected location')

    def admitted(p):
        if old_s0 is not None and os.path.abspath(p) == old_s0:
            return False
        if not os.path.isabs(p) or not any(_inside(p, r) for r in roots) or any(_inside(p, q) for q in prot):
            return False
        resolved = os.path.realpath(p)
        return (resolved != old_s0 and any(_inside(resolved, r) for r in resolved_roots)
                and not any(_inside(resolved, q) for q in prot))
    items = rel.get('items') or {}
    listed = {}
    for name in REQUIRED_RELEASE_ITEMS:
        ent = _entries(items.get(name))
        if ent is None:
            raise ReleaseRefused('required item absent: %s' % name)
        if not all(admitted(p) for p, _ in ent):
            raise ReleaseRefused('item path outside the label-free inventory: %s' % name)
        listed[name] = ent
    rul, ts = _entries(rel.get('user_release_ruling')), _entries(rel.get('timestamp_record'))
    if rul is None or len(rul) != 1:
        raise ReleaseRefused('user release ruling absent')
    if ts is None or len(ts) != 1:
        raise ReleaseRefused('timestamp record absent')
    if not admitted(rul[0][0]) or not admitted(ts[0][0]):
        raise ReleaseRefused('ruling or timestamp outside the label-free inventory')
    # all paths admitted: now hash
    verified, envelopes = {}, {}
    for name, ent in listed.items():
        for p, want in ent:
            if not os.path.isfile(p) or sha256_file(p) != want:
                raise ReleaseRefused('item file absent or digest mismatch: %s' % name)
        env = [(p, w) for p, w in ent if os.path.basename(p) == 'CREDENTIAL_%s.json' % name]
        if len(env) != 1:
            raise ReleaseRefused('credential envelope absent: %s' % name)
        with open(env[0][0], encoding='utf-8') as f:
            e = json.load(f)
        evid = sorted(w for p, w in ent if (p, w) != env[0])
        when = _parse_date(e.get('date'))
        if e.get('item') != name or e.get('status') != 'pass' or when is None or \
                when > datetime.datetime.now().astimezone() or not evid or sorted(e.get('evidence_sha256') or []) != evid:
            raise ReleaseRefused('credential content, status, date or evidence: %s' % name)
        if name in PER_SEED_ITEMS and sorted(int(s) for s in (e.get('seeds') or [])) != list(SEEDS):
            raise ReleaseRefused('credential does not cover all three seeds: %s' % name)
        verified[name] = sorted(w for _, w in ent)
        envelopes[name] = (e, [p for p, w in ent if (p, w) != env[0]])
    for p, want in rul + ts:
        if not os.path.isfile(p) or sha256_file(p) != want:
            raise ReleaseRefused('ruling or timestamp digest mismatch')
    commit = rel.get('push_commit')
    if not isinstance(commit, str) or not COMMIT_RE.fullmatch(commit):
        raise ReleaseRefused('timestamp push commit absent or malformed')
    with open(ts[0][0], encoding='utf-8', errors='replace') as f:
        ts_text = f.read()
    if commit not in ts_text or rul[0][1] not in ts_text:
        raise ReleaseRefused('timestamp record does not name the push commit and the ruling')
    # item-specific identities
    ident = {k: v[0].get('identities') or {} for k, v in envelopes.items()}
    ck = {int(k): v for k, v in (ident['checkpoints'].get('final_checkpoint_sha256') or {}).items()}
    if ck != REGISTERED_CHECKPOINTS:
        raise ReleaseRefused('checkpoint identities differ from the registered final checkpoints')
    ck_text = ''.join(open(p, encoding='utf-8', errors='replace').read() for p in envelopes['checkpoints'][1])
    if not all(d in ck_text for d in REGISTERED_CHECKPOINTS.values()):
        raise ReleaseRefused('checkpoint evidence does not name the registered digests')
    for name in ('standin_pass', 'independent_recomputation', 'scorer_equivalence'):
        e = ident[name]
        ev = {w for p, w in listed[name] if os.path.basename(p) != 'CREDENTIAL_%s.json' % name}
        if e.get('result') != 'pass' or e.get('checks_failed') != 0 or not isinstance(e.get('checks_total'), int) or \
                e['checks_total'] <= 0 or e.get('evidence_sha256') not in ev:
            raise ReleaseRefused('evidence result, counts or digest: %s' % name)
    if ident['scientific_freeze'].get('push_commit') != SCIENTIFIC_FREEZE_COMMIT or not any(
            SCIENTIFIC_FREEZE_COMMIT in open(p, encoding='utf-8', errors='replace').read()
            for p in envelopes['scientific_freeze'][1]):
        raise ReleaseRefused('scientific freeze is not the registered push')
    gv = ident['governing_specifications']
    if gv.get('reader_spec_sha256') != READER_SPEC_SHA256 or gv.get('addendum_sha256') != (cfg.get('addendum') or [None, None])[1]:
        raise ReleaseRefused('governing specification identities')
    if gv.get('projection_sign') != PB.release_identity():
        raise ReleaseRefused('projection-sign binding identities')
    if any(d not in verified['governing_specifications'] for _, d in PB.evidence_files()):
        raise ReleaseRefused('projection-sign freeze record or amendment not bound')
    for name in ('release_for_this_read', 'fresh_run_state'):
        if os.path.realpath(ident[name].get('run_root') or '') != os.path.realpath(run_root):
            raise ReleaseRefused('credential names another run root: %s' % name)
    root30 = None
    for p in envelopes['cl308_root_seal'][1]:
        if os.path.basename(p) == 'CL308_ROOT_30.json':
            with open(p, encoding='utf-8') as f:
                root30 = json.load(f)
    if not isinstance(root30, dict):
        raise ReleaseRefused('CL308 30-set root record absent')
    sets = root30.get('sets') or []
    keys = sorted((int(x['seed']), x['method'], int(x['a'])) for x in sets)
    if keys != sorted((s, m, a) for s in SEEDS for m, a in CL308_PARTITIONS) or \
            not all(SHA_RE.fullmatch(str(x.get('index_sha256'))) and SHA_RE.fullmatch(str(x.get('header_sha256')))
                    for x in sets):
        raise ReleaseRefused('CL308 root does not list the 30 sets')
    seals = {int(k): v for k, v in (root30.get('seed_seals') or {}).items()}
    if seals != {s: ((cfg.get('noise') or {}).get('seal_sha256') or {}).get(str(s)) for s in SEEDS}:
        raise ReleaseRefused('CL308 root seed seals differ from the bound seals')
    code_manifest = ident['final_code_freeze']
    if not isinstance(code_manifest.get('files'), dict) or not isinstance(code_manifest.get('inputs'), dict) or \
            not isinstance(code_manifest.get('versions'), dict):
        raise ReleaseRefused('final code manifest incomplete')
    for s in SEEDS:
        for name, digests in configured_digests(cfg, s).items():
            if any(d not in verified[name] for d in digests):
                raise ReleaseRefused('release does not bind the configured input: %s' % name)
    summary = {'release_sha256': expected_sha256, 'run_root': os.path.realpath(run_root), 'seed_order': list(SEEDS),
               'code_manifest_sha256': envelopes['final_code_freeze'][0].get('identities', {}).get('manifest_sha256'),
               'items': verified, 'user_release_ruling_sha256': rul[0][1], 'timestamp_record_sha256': ts[0][1],
               'push_commit': commit, 'verified': now()}
    return VerifiedRelease(_TOKEN, summary, os.path.realpath(run_root), rel.get('locators'), rel.get('annotations'),
                           root30, code_manifest, rel.get('existence_check'))


# ------------------------------------------------------------------------------------------------ loaded code vs manifest
MANDATORY_STAGES = ('arms', 'item12', 'noise', PB.STAGE)


def cfg_inputs(cfg, prefix=''):
    """Every bound [path, sha256] pair in the configuration, keyed by its configuration path."""
    out = {}
    if isinstance(cfg, dict):
        for k in sorted(cfg):
            out.update(cfg_inputs(cfg[k], '%s/%s' % (prefix, k)))
    elif isinstance(cfg, (list, tuple)):
        if len(cfg) == 2 and isinstance(cfg[0], str) and isinstance(cfg[1], str) and SHA_RE.fullmatch(cfg[1]):
            out[prefix] = cfg[1]
        else:
            for i, v in enumerate(cfg):
                out.update(cfg_inputs(v, '%s/%d' % (prefix, i)))
    return out


def _system_file(f):
    f = os.path.realpath(f)
    if os.sep + 'site-packages' + os.sep in f or os.sep + 'dist-packages' + os.sep in f:
        return True
    for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}:
        if f.startswith(os.path.realpath(p) + os.sep):
            return True
    return False


def code_tree(pkg_root):
    out = {}
    for d, _, files in os.walk(pkg_root):
        for f in files:
            if f.endswith(('.py', '.md', '.json')):
                p = os.path.join(d, f)
                out[os.path.relpath(p, pkg_root).replace(os.sep, '/')] = sha256_file(p)
    return out


def loaded_state(pkg_root):
    """(external code files {realpath: sha256}, third-party versions {module: version}) of this process."""
    ext, ver = {}, {'python': sys.version.split()[0]}
    for name, mod in sorted(sys.modules.items()):
        f = getattr(mod, '__file__', None)
        if not f or not os.path.isfile(f):
            continue
        if _system_file(f):
            v = getattr(mod, '__version__', None)
            if '.' not in name and isinstance(v, str) and ('site-packages' in f or 'dist-packages' in f):
                ver[name] = v
            continue
        rf = os.path.realpath(f)
        if not rf.startswith(os.path.realpath(pkg_root) + os.sep):
            ext[rf] = sha256_file(rf)
    return ext, ver


def match_manifest(verified, cfg, pkg_root):
    """Before any provider (supplement 02 finding 2): the deployed tree, every loaded module outside it, the third-party
    versions, the configured inputs and the mandatory stages equal the final code freeze manifest."""
    man = verified.code_manifest
    if sorted(cfg.get('stages') or []) != sorted(MANDATORY_STAGES):
        raise ReleaseRefused('mandatory stages absent from the launch')
    if not cfg.get('noise') or not ((cfg.get('noise') or {}).get('seal_sha256') or {}):
        raise ReleaseRefused('noise configuration or seal absent')
    tree = code_tree(pkg_root)
    if any(tree.get(rel) != d for rel, d in PB.package_files().items()):
        raise ReleaseRefused('projection-sign bound file differs')
    files = man['files']
    if {k: v for k, v in files.items() if not os.path.isabs(k)} != tree:
        raise ReleaseRefused('deployed code tree differs from the final code manifest')
    ext, ver = loaded_state(pkg_root)
    for p, h in ext.items():
        if files.get(p) != h:
            raise ReleaseRefused('loaded module outside the manifest')
    for name, v in ver.items():
        if man['versions'].get(name) != v:
            raise ReleaseRefused('dependency version differs from the manifest')
    if man['inputs'] != cfg_inputs(cfg):
        raise ReleaseRefused('configured inputs differ from the final code manifest')
    return {'files': len(tree), 'external': len(ext), 'versions': len(ver), 'inputs': len(man['inputs'])}
