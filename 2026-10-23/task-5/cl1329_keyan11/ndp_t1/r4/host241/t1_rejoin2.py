"""NDPNet T1 post-read joint recovery (research 11, 2026-12-23; dispatch DISPATCH_NDP_T1_PREP_20261223.md fac015c0,
section 4 item 2, "读后补合并": three seeds on disk, the joint or the main table failed; redo from the three on-disk seeds
only, never reading a label; after the DenseTNT projection supplement, joinx_r2.py).

Why it is possible.  main.execute (p01 package, cl1257_main/main.py 400-427) already builds everything after the seed
loop from disk: once the three reservations have closed, main.accepted() reads restricted/<seed>/seed.json at the
receipt, and actions.jsonl and components.npz at the digests recorded in seed.json; main.joint, paper1309.build, the
two JSON files, the PaperSummary sink, tables29.t1 and the receipt chain use nothing else.  So a failure there leaves
everything the step needs on disk, and the same functions can run again in a new process.

What rejoin() does, in main.execute's and same_pass.k31's order and with their functions, byte for byte the calls:
  main.accepted x3 (receipts = the 'accepted-<seed>' records of the original journal) -> main.joint ->
  paper1309.build -> joint.json and restricted_summary.json (main.encode, main.disclosure) -> sink(pin, paper) ->
  tables29.t1 (same exception list) -> same_pass.k31 118-121 checks -> receive30/paper29 chain (receipt_args.arguments
  with accept30.Receipt.first/.extra) -> the consumers; then fde33.together over the three endpoint seed records on
  disk (the ordered list taken from the accepted seed 1, as fde33.attached takes it from seed 1's scoring).
The acted flags are already in actions.jsonl (written during scoring); nothing here rewrites them.

Where it writes.  Never into the original root: a NEW sibling root <original root>_rejoin_rNN with admin/, journal/
(its first record names the original journal head) and restricted/ (joint.json, restricted_summary.json,
endpoint_aggregates/joint.json).  The original root is only read.  A record in admin/ says that this is a step added
after the first read, which step failed and under which order it ran.

Truth.  There is no reservation and no truth source in this process; t1_site.LabelGuard is active for the whole process
in both modes and refuses every truth path and truth word.  Spends nothing.

usage (241): python -I -B <new root>/t1r/t1_rejoin2.py <rejoin session json> <its sha256> [--dry]
Exit codes: 0 done (or dry ok); 1 fault after the new journal's 'begin'; 2 refused before it.
Version 2 of t1_rejoin.py (1448c9a1): its PC test stopped at import (the Linux-only module 'resource' at top level);
'resource' is now imported only where the 241 driver reads the peak memory, and the program name is t1_rejoin2.py.
No other change."""
import functools
import hashlib
import json
import os
import re
import sys
import time
import traceback
from pathlib import Path
from types import SimpleNamespace as NS

SEEDS = (20261006, 20261007, 20261008)
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
TABLES29_ERRORS = (ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError)   # main.py 422


class Refused(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Refused(why)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rejoin(main, cfg, pin, header, orig_out, receipts, new_out, consumers, log):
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
    return dict(primary='accepted', supplement=receipt.side, side21_error=getattr(sink, 'side21_error', None),
                files=sorted(p.relative_to(new_out).as_posix() for p in new_out.rglob('*') if p.is_file()))


# --------------------------------------------------------------------------------------------- 241 driver
KEYS = {'attempt', 'mode', 'original_root', 'root', 'cpu', 'end_ns', 'reason', 'order_sha256'}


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
    need(Path(__file__).resolve() == root / 't1r/t1_rejoin2.py', 'program place')
    need(time.time_ns() < s['end_ns'], 'expired')
    t1, code, out = orig / 't1', orig / 'code', orig / 'restricted'
    sys.path[:0] = [str(t1), str(code / ENTRY), str(code)]
    import t1_run as w
    import t1_site as site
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
    # Settings as the run (S5, entry5.py 125-143), then the configuration as t1_run built it.
    need(s['cpu'] in os.sched_getaffinity(0), 'cpu')
    os.sched_setaffinity(0, {s['cpu']})
    import numpy as np
    import torch
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    import entry32 as t
    code_map, header = t.version()
    import main, bind_pc, env_link_pc
    cfg = configure(w, main, bind_pc, env_link_pc, np, torch, os_, t1, code, code_map, t)
    need(main.identity(cfg) == pin, 'configuration differs from the original begin record')
    log = w.Log(None if dry else root / 'admin/log.jsonl')
    log('accepted', attempt=s['attempt'], mode=s['mode'], rejoin=digest, failed=failed, original_head=head)
    if dry:
        print(json.dumps(dict(dry='ok', attempt=s['attempt'], pin=pin, failed=failed, journal=order,
                              outside_opened=sorted(guard.outside), refused=guard.refused), sort_keys=True), flush=True)
        return 0
    journal = site.Journal(root / 'journal', s['attempt'] + '-rejoin', digest)
    journal.commit('begin', dict(pin=pin, original_root=str(orig), original_session=osha, original_head=head,
                                 original_stages=order, failed=failed, reason=s['reason'], order=s['order_sha256']))
    takers = site.Consumers(journal, log)
    result = dict(attempt=s['attempt'], mode=s['mode'], status='fault', failed=failed, original_head=head)
    try:
        done = rejoin(main, cfg, pin, header, out, receipts, root / 'restricted', takers, log)
        journal.commit('complete', dict(result=done))
        result.update(status='complete', done=done)
    except BaseException as exc:
        result.update(error=type(exc).__name__, error_text=str(exc)[:200], trace=traceback.format_exc().splitlines()[-4:])
    result.update(journal=list(journal.stages), consumers=list(takers.taken),
                  peak_bytes=__import__('resource').getrusage(__import__('resource').RUSAGE_SELF).ru_maxrss * 1024,
                  label_guard=dict(refused=guard.refused, outside_opened=sorted(guard.outside)))
    for name in ('joint.json', 'restricted_summary.json', 'endpoint_aggregates/joint.json'):
        a, b = out / name, root / 'restricted' / name
        result.setdefault('same_bytes_as_original', {})[name] = (
            None if not (a.is_file() and b.is_file()) else sha(a.read_bytes()) == sha(b.read_bytes()))
    with open(root / 'admin/result.json', 'x', encoding='utf-8') as f:
        json.dump(result, f, sort_keys=True, indent=1, default=str)
    return 0 if result['status'] == 'complete' else 1


def configure(w, main, bind_pc, env_link_pc, np, torch, s, t1, code, code_map, t):
    """t1_run.body lines 250-275, unchanged in substance: the configuration whose identity the 'begin' record pinned."""
    records = t1 / 'records'
    bind_pc.CODE = code
    bind_pc.PC = t1 / 'ndp'
    cfg, _ = bind_pc.fields()
    source = (records / 'numeric_sources_ndp_r2.json').read_bytes()
    reader = json.dumps(code_map, sort_keys=True, separators=(',', ':')).encode() + b'\n'
    envdoc = dict(host='241', python=sys.version.split()[0], numpy=np.__version__, torch=torch.__version__,
                  interpreter=w.PY, interpreter_sha256=w.PY_SHA, package=s['package_sha256'], reader=t.READER,
                  torch_threads=1, interop_threads=1, policy_threads=1, blas_threads=1,
                  kernel_memory_bytes=s['worker_bytes'], device='cpu')
    envbytes = (json.dumps(envdoc, sort_keys=True, separators=(',', ':')) + '\n').encode()
    record = dict(host='241', versions='python %s; numpy %s; torch %s' % (envdoc['python'], envdoc['numpy'],
                                                                         envdoc['torch']),
                  precision='bound code defaults on CPU, no GPU', layout='p01 package %s; one pinned core; 1 thread'
                  % s['package_sha256'][:8], record_sha256=sha(envbytes), record_lines='admin/environment.json line 1')
    inv = env_link_pc.prepare(source, reader, record)
    links = dict(s['external'], numeric_inventory_sha256=sha(inv))
    cfg.update(links, training_status={str(x): 'available' for x in SEEDS}, review_only=False)
    return cfg


if __name__ == '__main__':
    a = sys.argv[1:]
    dry = a[2:] == ['--dry']
    if len(a) not in (2, 3) or (len(a) == 3 and not dry):
        print('usage: t1_rejoin.py <rejoin session json> <sha256> [--dry]')
        sys.exit(2)
    try:
        rc = run(a[0], a[1], dry)
    except Refused as exc:
        print(json.dumps(dict(refused=str(exc), at_ns=time.time_ns())), flush=True)
        rc = 2
    sys.exit(rc)
