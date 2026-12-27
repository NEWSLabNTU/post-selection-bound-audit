"""NDPNet T1 post-read joint, version 3: the r5 kit and the isolated extension (research 11, 2026-12-25).

Order: owner ruling 2026-12-25 10:24, ORDER_OWNER_T1_REJOIN_20261225.md: "在旁目录、不读真值，从盘上三颗私表补做 NDPNet
WOMD T1 的合并 ... 不读真值；原目录只读，写到新旁目录；主表那段计算不变 ... CL176 那一停接住，只记在它那一对上，主表、
K3a、K3b、第 11 项、S5 照常出"; recommendation RECOMMENDATION_NDP_T1_CL176_STOP_20261225.md (9b416fa3...) section 2.
The first read NDPNet-CL1330-T1-a01 stopped at 2026-12-25 08:32:39 inside main.joint's extension (CL176
'cl176_positive_tie', wrappers.py line 422) after the three seeds had been accepted and closed; joint.json and
restricted_summary.json were never written (main.py lines 416-417 follow main.joint).

Copies t1_rejoin2.py (bbdd5774..., ndp_t1/r4/host241) and changes only:
  1. the entry of the deployed kit: entry37 (kit05) in place of entry32; configure() is t1_run r7's construction
     (t1_run.py body lines 294-320 of kit05) with the original session's values, and in a formal session the numeric
     inventory digest must equal the original session's;
  2. before rejoin(), t1_iso.install(projected) replaces projected.joint by the isolated extension (t1_iso.py, beside
     this program in t1r/).  main.py, projected.py, wrappers.py and every main-table line run unchanged from the
     original root's code directory (inventory-checked against the package digest);
  3. after the registered outputs and the receipt chain, t1_iso.posthoc() (post-hoc, not registered) writes
     restricted/posthoc_cl176.json in the new root; its failure costs only that file;
  4. result.json carries the per-pair block states, the projection status, the judge lines of t1_judge_r2 on the new
     joint.json, the post-hoc counts and the digests and sizes of the files written; the session names an optional
     label-free duplicate-group file (launch/dup_groups.json) by digest;
  5. t1r/ is put on sys.path (isolated mode adds no script directory); the program and t1_iso places are checked.
Truth: no reservation, no truth source; t1_site.LabelGuard is active for the whole process in both modes.
usage (241): python -I -B <new root>/t1r/t1_rejoin3.py <rejoin session json> <its sha256> [--dry]
Exit codes: 0 done (or dry ok); 1 fault after the new journal's 'begin'; 2 refused before it."""
import hashlib
import json
import os
import re
import sys
import time
import traceback
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace as NS

SEEDS = (20261006, 20261007, 20261008)
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
PROJ = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection/projected.py'
TABLES29_ERRORS = (ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError)   # main.py 422


class Refused(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Refused(why)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rejoin(main, cfg, pin, header, orig_out, receipts, new_out, consumers, log, iso=None, projected=None, dup=None):
    """The steps after main.execute's seed loop, from the three on-disk seeds.  new_out must not exist."""
    import paper1309, receipt_args, receive30, parent30, accept30, fde33
    need(main.identity(cfg) == pin and not os.path.lexists(new_out), 'rejoin input')
    need(set(receipts) == set(SEEDS) and all(type(v) is str and re.fullmatch('[0-9a-f]{64}', v) for v in receipts.values()),
         'receipts')
    sink = paper1309.PaperSummary(pin, 'NDPNet')
    runtime = NS(scope='T1', paper_summary=sink)
    receipt = accept30.Receipt(pin, sink, cfg['training_status'], header, consumers.primary, consumers.supplement)
    args, state = receipt_args.arguments(main, paper1309, receive30, cfg, pin, runtime, new_out,
                                         receipt.first, receipt.extra, parent30.require_refs(cfg))
    receive = args[-1]
    new_out.mkdir(mode=0o700)
    # main.execute 404-407
    products = []
    parts = {}
    for seed in SEEDS:
        p, parts[seed] = main.accepted(orig_out, seed, receipts[seed], pin)
        products.append(p)
    log('accepted', seeds=len(products))
    ref = (len(products[0]['scenes']), products[0].get('ordered_ids_sha256'))
    # main.execute 408-418
    j = main.joint(cfg['model'], products, parts)
    private_decomp = j.pop('_private_decomp')
    paper = paper1309.build(j, private_decomp)
    j['receipts'] = receipts
    (new_out / 'joint.json').write_bytes(main.encode(j))
    (new_out / 'restricted_summary.json').write_bytes(main.encode(main.disclosure(j)))
    log('joint', status=j.get('status'))
    need(sink(pin, paper) is True, 'paper summary not consumed')
    # main.execute 419-426
    import tables29
    try:
        sink.side21 = tables29.t1(products, j, 1e-9)
    except TABLES29_ERRORS as error:
        sink.side21 = None
        sink.side21_error = type(error).__name__
    # same_pass.k31 118-121
    need(runtime.paper_summary is sink and sink.table is not None and sink.rows is not None, 'sink')
    need(sink.table.view == 'F0-29' and sink.table.passing == tuple(j['passing']), 'sink view')
    need(len(sink.rows) == 8 * (len(j['passing']) + int(len(j['passing']) >= 2)), 'sink rows')
    need(receive(cfg['model'], sink.table.passing, sink.rows) is True, 'recipient')
    # entry32.once checks that apply here
    need(receipt.accepted and state.primary_accepted, 'primary')
    need(tuple(j['passing']) == sink.table.passing and len(j['gates']) == 3, 'passing')
    # endpoint aggregates: the joint from the three seed records on disk
    docs = {}
    for s in SEEDS:
        q = orig_out / fde33.FOLDER / ('%d.json' % s)
        docs[s] = json.loads(q.read_bytes()) if q.is_file() else None
    (new_out / fde33.FOLDER).mkdir(mode=0o700)
    fde33.write_new(new_out / fde33.FOLDER / 'joint.json', fde33.encode(fde33.together(docs, ref)))
    log('endpoint joint', records=sum(d is not None for d in docs.values()))
    post = None
    if iso is not None:
        # post-hoc, not registered: after every registered output; a failure here costs only this file
        try:
            printable, restricted = iso.posthoc(projected, dup)
            if printable['pairs']:
                raw = json.dumps(restricted, sort_keys=True, allow_nan=False).encode()
                with open(new_out / 'posthoc_cl176.json', 'xb') as f:
                    f.write(raw)
            post = printable
        except Exception as exc:
            post = dict(error=type(exc).__name__, code=iso.word(exc))
        log('posthoc', done=post is not None and 'error' not in post)
    return dict(primary='accepted', supplement=receipt.side, side21_error=getattr(sink, 'side21_error', None),
                files=sorted(p.relative_to(new_out).as_posix() for p in new_out.rglob('*') if p.is_file()),
                blocks=None if iso is None else iso.STATE['pairs'],
                projection=None if iso is None else iso.STATE.get('projection'), posthoc=post)


# --------------------------------------------------------------------------------------------- 241 driver
KEYS = {'attempt', 'mode', 'original_root', 'root', 'cpu', 'end_ns', 'reason', 'order_sha256', 'dup_sha256'}


def journal_state(jdir, attempt, session_sha):
    """Read the original journal: every record committed (.done), same attempt and session, chain intact."""
    names = sorted(p.name for p in jdir.iterdir() if not p.name.endswith('.done'))
    need(all((jdir / (n + '.done')).is_dir() for n in names), 'uncommitted record')
    recs = {}
    for n in names:
        raw = (jdir / n).read_bytes()
        r = json.loads(raw)
        need(r['attempt'] == attempt and r['session'] == session_sha and r['stage'] == n, 'record ' + n)
        recs[n] = (r, sha(raw))
    prev = session_sha
    order = []
    while True:
        nxt = [n for n, (r, _) in recs.items() if r['previous'] == prev]
        if not nxt:
            break
        need(len(nxt) == 1, 'chain fork')
        order.append(nxt[0])
        prev = recs[nxt[0]][1]
    need(set(order) == set(recs), 'chain')
    return order, {n: r for n, (r, _) in recs.items()}, prev


def run(path, digest, dry):
    raw = Path(path).read_bytes()
    need(sha(raw) == digest, 'rejoin session digest')
    s = json.loads(raw)
    need(set(s) == KEYS, 'rejoin session keys')
    orig, root = Path(s['original_root']), Path(s['root'])
    need(orig == Path('/home/thsxw/cl1330_ndp_t1_' + s['attempt']), 'original root')
    need(re.fullmatch(re.escape(str(orig)) + '_rejoin_r[0-9]{2}', str(root)) is not None, 'new root name')
    need(Path(path).resolve() == root / 'launch/rejoin.json', 'session place')
    need(Path(__file__).resolve() == root / 't1r/t1_rejoin3.py', 'program place')
    need(time.time_ns() < s['end_ns'], 'expired')
    t1, code, out = orig / 't1', orig / 'code', orig / 'restricted'
    sys.path[:0] = [str(root / 't1r'), str(t1), str(code / ENTRY), str(code)]
    import t1_run as w
    import t1_site as site
    import t1_iso as iso
    need(Path(iso.__file__).resolve() == root / 't1r/t1_iso.py', 'isolation place')
    need(Path(w.__file__).resolve() == t1 / 't1_run.py' and Path(site.__file__).resolve() == t1 / 't1_site.py', 'kit place')
    need(s['mode'] in ('formal', 'rehearsal'), 'mode')
    if s['mode'] == 'formal':
        need(w.FORMAL.fullmatch(s['attempt']) is not None, 'formal attempt')
    else:
        need(w.REHEARSAL.fullmatch(s['attempt']) is not None, 'rehearsal attempt')
    w.platform()
    guard = site.LabelGuard(root, sys.prefix)
    sys.addaudithook(guard.hook)
    guard.active = True
    for d in ('admin', 'launch', 't1r'):
        w.directory(root / d)
    w.directory(root / 'journal', empty=True)
    need(not os.path.lexists(root / 'restricted') and not os.path.lexists(root / 'admin/result.json'), 'fresh root')
    dup = None
    if s['dup_sha256'] is not None:
        draw = (root / 'launch/dup_groups.json').read_bytes()
        need(sha(draw) == s['dup_sha256'], 'duplicate-group file digest')
        dup = json.loads(draw)
    # The original attempt: its session, deployment and journal, read only.
    osraw = (orig / 'launch/session.json').read_bytes()
    osha = sha(osraw)
    os_ = json.loads(osraw)
    need(os_['attempt'] == s['attempt'] and os_['root'] == str(orig), 'original session')
    w.inventory(code, os_['package_sha256'], os_['absent'])
    w.inventory(t1, os_['kit_sha256'], [])
    order, recs, head = journal_state(orig / 'journal', s['attempt'], osha)
    for x in SEEDS:
        for st in ('reserve-', 'accepted-', 'closed-'):
            need(st + str(x) in recs, 'seed not closed ' + str(x))
    receipts = {x: recs['accepted-' + str(x)]['body']['private'] for x in SEEDS}
    pin = recs['begin']['body']['pin']
    failed = dict(primary='primary' not in recs, supplement='supplement' not in recs,
                  joint=not (out / 'joint.json').is_file(), summary=not (out / 'restricted_summary.json').is_file())
    # Formal: only after a failure.  Rehearsal: also on a complete root, to compare the recovery with the original bytes.
    need(any(failed.values()) or s['mode'] == 'rehearsal', 'nothing to recover')
    need(s['cpu'] in os.sched_getaffinity(0), 'cpu')
    os.sched_setaffinity(0, {s['cpu']})
    import numpy as np
    import torch
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    import entry37 as t
    code_map, header = t.version()
    import main, bind_pc, env_link_pc
    need(Path(main.__file__).resolve() == code / ENTRY / 'main.py', 'main place')
    cfg, inv = configure(w, main, bind_pc, env_link_pc, np, torch, os_, t1, code, code_map, t)
    if s['mode'] == 'formal':
        need(sha(inv) == os_['numeric_inventory_sha256'], 'numeric inventory')
    need(main.identity(cfg) == pin, 'configuration differs from the original begin record')
    import projected
    need(Path(projected.__file__).resolve() == code / PROJ, 'projected place')
    iso_sha = sha(Path(iso.__file__).read_bytes())
    log = w.Log(None if dry else root / 'admin/log.jsonl')
    log('accepted', attempt=s['attempt'], mode=s['mode'], rejoin=digest, failed=failed, original_head=head,
        isolation=iso_sha)
    if dry:
        print(json.dumps(dict(dry='ok', attempt=s['attempt'], pin=pin, failed=failed, journal=order, isolation=iso_sha,
                              dup_groups=None if dup is None else {k: len(v) for k, v in dup.items()},
                              outside_opened=sorted(guard.outside), refused=guard.refused), sort_keys=True), flush=True)
        return 0
    iso.install(projected)
    need(projected.joint is not iso.STATE['original'], 'isolation installed')
    journal = site.Journal(root / 'journal', s['attempt'] + '-rejoin', digest)
    journal.commit('begin', dict(pin=pin, original_root=str(orig), original_session=osha, original_head=head,
                                 original_stages=order, failed=failed, reason=s['reason'], order=s['order_sha256'],
                                 isolation=iso_sha, program=sha(Path(__file__).read_bytes()),
                                 dup_groups=s['dup_sha256']))
    takers = site.Consumers(journal, log)
    result = dict(attempt=s['attempt'], mode=s['mode'], status='fault', failed=failed, original_head=head,
                  isolation=iso_sha)
    new_out = root / 'restricted'
    try:
        done = rejoin(main, cfg, pin, header, out, receipts, new_out, takers, log, iso, projected, dup)
        journal.commit('complete', dict(result={k: v for k, v in done.items() if k != 'posthoc'}))
        result.update(status='complete', done=done)
    except BaseException as exc:
        result.update(error=type(exc).__name__, error_text=str(exc)[:200], trace=traceback.format_exc().splitlines()[-4:],
                      blocks=iso.STATE['pairs'])
    result.update(journal=list(journal.stages), consumers=list(takers.taken),
                  peak_bytes=__import__('resource').getrusage(__import__('resource').RUSAGE_SELF).ru_maxrss * 1024,
                  label_guard=dict(refused=guard.refused, outside_opened=sorted(guard.outside)))
    for name in ('joint.json', 'restricted_summary.json', 'endpoint_aggregates/joint.json'):
        a, b = out / name, new_out / name
        result.setdefault('same_bytes_as_original', {})[name] = (
            None if not (a.is_file() and b.is_file()) else sha(a.read_bytes()) == sha(b.read_bytes()))
    files = {}
    if new_out.is_dir():
        for p in sorted(new_out.rglob('*')):
            if p.is_file():
                files[p.relative_to(new_out).as_posix()] = [p.stat().st_size, sha(p.read_bytes())]
    result['files'] = files
    if (new_out / 'joint.json').is_file():
        try:
            import t1_judge_r2
            ok, lines = t1_judge_r2.judge(json.loads((new_out / 'joint.json').read_bytes()))
            result['judge'] = dict(ok=ok, lines=lines)
        except Exception as exc:
            result['judge'] = dict(ok=False, lines=['judge raised ' + type(exc).__name__])
    else:
        result['judge'] = dict(ok=False, lines=['no joint.json'])
    with open(root / 'admin/result.json', 'x', encoding='utf-8') as f:
        json.dump(result, f, sort_keys=True, indent=1, default=str)
    return 0 if result['status'] == 'complete' else 1


def configure(w, main, bind_pc, env_link_pc, np, torch, s, t1, code, code_map, t):
    """t1_run r7 (kit05) body lines 294-320, with the original session s: the configuration whose identity the
    'begin' record pinned.  Returns (cfg, numeric inventory bytes)."""
    records = t1 / 'records'
    bind_pc.CODE = code
    bind_pc.PC = t1 / 'ndp'
    cfg, _ = bind_pc.fields()
    source = (records / 'numeric_sources_ndp_r2.json').read_bytes()
    reader = json.dumps(code_map, sort_keys=True, separators=(',', ':')).encode() + b'\n'
    envdoc = dict(host='241', python=sys.version.split()[0], numpy=np.__version__, torch=torch.__version__,
                  interpreter=w.PY, interpreter_sha256=w.PY_SHA, package=s['package_sha256'], reader=t.READER,
                  torch_threads=1, interop_threads=1, policy_threads=w.POLICY_THREADS, blas_threads=1,
                  cpus=s['cpus'], kernel_memory_bytes=s['worker_bytes'], device='cpu')
    envbytes = (json.dumps(envdoc, sort_keys=True, separators=(',', ':')) + '\n').encode()
    record = dict(host='241', versions='python %s; numpy %s; torch %s' % (envdoc['python'], envdoc['numpy'],
                                                                         envdoc['torch']),
                  precision='bound code defaults on CPU, no GPU',
                  layout='p01 package %s; %d pinned cores; main-table fits 1 thread; policy training %d threads'
                  % (s['package_sha256'][:8], len(s['cpus']), w.POLICY_THREADS), record_sha256=sha(envbytes),
                  record_lines='admin/environment.json line 1')
    inv = env_link_pc.prepare(source, reader, record)
    links = dict(s['external'], numeric_inventory_sha256=sha(inv))
    cfg.update(links, training_status={str(x): 'available' for x in SEEDS}, review_only=False)
    return cfg, inv


if __name__ == '__main__':
    a = sys.argv[1:]
    dry = a[2:] == ['--dry']
    if len(a) not in (2, 3) or (len(a) == 3 and not dry):
        print('usage: t1_rejoin3.py <rejoin session json> <sha256> [--dry]')
        sys.exit(2)
    try:
        rc = run(a[0], a[1], dry)
    except Refused as exc:
        print(json.dumps(dict(refused=str(exc), at_ns=time.time_ns())), flush=True)
        rc = 2
    sys.exit(rc)
