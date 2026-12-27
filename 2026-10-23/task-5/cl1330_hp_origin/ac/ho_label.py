"""Label process of the held-out multi-object analysis (design 20dcab0f..., dispatch CL1183).  One process, one opening.

  A  no label: code, config, seals, release, ledgers, forward child compared with the ledger, a full dry pass of the
     scoring path on an invented future.
  B  ho_reader.LabelReader.heldout with its own order of checks; the access records are made where it begins its log entry.
  C  first S - N6 and N6 - C-med against the registered table, field by field (Q-5); then S_k - N6 and S_k - S from the
     sealed trajectories -> RESULTS_MAIN.json, sealed by MAIN_SEAL.json.  No forward is needed for this.
  D  H_k, H'_k, deletions -> RESULTS_DESCRIPTIVE.json.  A failure here leaves C's files as sealed.
  E  in-memory single-swap analysis after descriptive output. All-action export disabled.
Labels and per-frame errors stay in this process's memory; the child receives action indices only.  A failure after B ends
the run: exit 4, the same run root refuses a second start, nothing reopens the labels.  Result files hold point values,
bands and where 0 and Delta lie; no window, recording, vehicle or day names, no verdict words.
Authenticated site_entry.enter_reader only. No direct CLI.
"""
import argparse
import gc
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ho_common as U  # noqa: E402

LOG_NAME = 'ACCESS_LOG_HO7B_MULTI.jsonl'
REAL_H5 = '/home/thsxw/cl999_heldout_build/h5/0.h5'
RELEASE_LINES = ('purpose', 'mode', 'run_root', 'config_sha256', 'owner_ruling', 'owner_ruling_sha256', 'seal_manifest_sha256', 'heldout_h5_sha256')


class Injected(RuntimeError):
    pass


class Run:
    def __init__(self, a, cfg):
        self.a, self.cfg, self.root, self.t0, self.stage = a, cfg, a.root, time.time(), 'start'
        self.reserved = self.opened = self.main_sealed = False
        self.registration_attempted = False
        self.windows_read = 0
        self.server_log = os.path.join(os.path.dirname(a.root), LOG_NAME)
        self.test = cfg.get('test') or {}
        if self.test and a.mode != 'standin':
            raise U.Refused('test switches exist only in stand-in mode')

    def event(self, name, **k):
        U.append_line(os.path.join(self.root, 'run', 'EVENTS.jsonl'), dict(k, event=name, time=U.now(), seconds=round(time.time() - self.t0, 1)))
        print(U.now(), name, json.dumps(U.plain(k)), flush=True)

    def at(self, name):
        self.stage = name
        self.event('stage', stage=name)
        if self.test.get('fail_at') == name:
            raise Injected('injected failure')


# ---------------------------------------------------------------------------------------------------- release and access records
def release_lines(raw):
    d = {}
    for line in raw.decode('utf-8').splitlines():
        k, sep, v = line.partition(': ')
        if sep and k in RELEASE_LINES:
            U.need(k not in d, 'release states %s twice' % k)
            d[k] = v.strip()
    U.need(sorted(d) == sorted(RELEASE_LINES), 'release lines')
    return d


def verify_release(a, cfg, reader):
    """Purpose, mode, run root, config and the owner's record, before anything is loaded; the reader checks its own lines again."""
    for f in (a.release, a.release + '.start_line'):
        U.need(os.path.isfile(f), 'release or start line file absent')
    U.need(U.sha_file(a.release) == a.release_sha, 'release digest')
    with open(a.release + '.start_line', 'rb') as f:
        U.need(U.sha_bytes(f.read().rstrip(b'\n')) == a.shared_line, 'start line digest')
    with open(a.release, 'rb') as f:
        d = release_lines(f.read())
    U.need(d['purpose'] == reader.PURPOSE_HELDOUT and d['mode'] == a.mode, 'release purpose or mode')
    U.need(os.path.realpath(d['run_root']) == os.path.realpath(a.root) and d['config_sha256'] == a.config_sha, 'release run root or config')
    U.need(d['seal_manifest_sha256'] == cfg['prelabel']['manifest_sha256'], 'release names another seal')
    U.bound([d['owner_ruling'], d['owner_ruling_sha256']])


def registered_reader(R,ctor,**kwargs):
    U.need(not R.registration_attempted, 'one evaluation only')
    R.registration_attempted=True
    U.need(R.accounting.start(R.site.identity,R.session.plan,R.session.messages) is None
           and R.accounting.phase=='registered','uncertain registration')
    return ctor(**kwargs)

def prepared_log(R, reader):
    """The reader's access log.  The first half of entry 2 is written to the PC log before the start and arrives as the
    file RELEASE.start_line; begin() checks it and makes the server-side records, durable, before the reader goes on to
    the label file."""
    class Log(reader.AccessLog):
        def begin(self, pc_time, release_sha256, reader_sha256, manifest_sha256):
            with open(self.path, encoding='utf-8') as f:
                line = f.read().rstrip('\n')
            g = self.FIRST.match(line)
            U.need(self.entry is None and g is not None and U.sha_bytes(line.encode('utf-8')) == R.a.shared_line, 'start line digest or form')
            U.need(g.group(1) == '2' and line.endswith('目的 ' + reader.PURPOSE_HELDOUT), 'start line number or purpose')
            U.need(g.groups()[1] == pc_time and g.groups()[3:6] == (release_sha256, reader_sha256, manifest_sha256), 'start line content')
            rec = {'event': 'reserved_before_open', 'purpose': reader.PURPOSE_HELDOUT, 'mode': R.a.mode, 'run_root': R.root, 'config_sha256': R.a.config_sha,
                   'release_sha256': release_sha256, 'shared_log_start_line_sha256': R.a.shared_line, 'reader_sha256': reader_sha256,
                   'seal_manifest_sha256': manifest_sha256, 'pid': os.getpid(), 'time': U.now()}
            U.need(R.registration_attempted and R.accounting.phase=='registered', 'not registered')
            rec['binding_sha256']=R.site.binding.fingerprint()
            U.append_line(R.server_log, rec)
            R.reserved = True
            R.at('start_line_written')
            U.put(os.path.join(R.root, 'run', 'ACCESS_HO7B.jsonl'), (json.dumps(dict(rec, attempt=1), ensure_ascii=False) + '\n').encode('utf-8'))
            U.need(R.accounting.link_reader(rec) is None, 'reader linkage uncertain')
            R.opened = True
            R.at('labels_opening')
            self.entry = 2
            return 2
    return Log(R.a.release + '.start_line')


def load_prelabel(cfg, pop, proof=None):
    root = cfg['prelabel']['root']
    with open(os.path.join(root, 'MANIFEST.json'), 'rb') as f:
        raw = f.read()
    U.need(U.sha_bytes(raw) == cfg['prelabel']['manifest_sha256'], 'prelabel seal manifest')
    man = json.loads(raw)
    if proof is not None: proof['man']=man
    U.need(man['all_checks_pass'] is True and man['keys_sha256'] == U.keys_sha(pop.keys) and
           man['a1_seal_manifest_sha256'] == cfg['a1']['seal_manifest_sha256'], 'prelabel seal content')
    U.need(all(U.sha_file(os.path.join(root, f)) == d for f, d in man['files'].items()), 'prelabel sealed file')
    out = {}
    for s in U.SYSTEMS:
        U.need('prelabel_%d.npz'%s in man['files'],'unsealed prelabel')
        with np.load(os.path.join(root, 'prelabel_%d.npz' % s), allow_pickle=False) as z:
            out[s] = {k: z[k] for k in z.files}
    return out


# ---------------------------------------------------------------------------------------------------- step C
def registered_tables(m, pop, sealed, pre, y):
    """Window errors of every arm from sealed trajectories, and the two registered contrasts."""
    W = m.W
    loss = {}
    for s in U.SYSTEMS:
        a = sealed[s]['actions']
        arms = {'S0': a['S0'], 'C-med': a['C_med'], 'N6': a['N6']['output'], 'S': a['S']['output']}
        arms.update({'S_%d' % k: pre[s]['output_%d' % k] for k in W.KS})
        loss[s] = W.losses(pop, y, arms)
    tab = W.Tables(pop, m)
    reg = tab.bands({'S-N6': tab.series(arm(loss, 'N6'), arm(loss, 'S')), 'N6-C-med': tab.series(arm(loss, 'C-med'), arm(loss, 'N6'))})
    return loss, tab, reg


def arm(loss, nm):
    return {s: loss[s][nm] for s in U.SYSTEMS}


def new_tables(m, tab, loss):
    return tab.bands({'S_%d-%s' % (k, b): tab.series(arm(loss, b), arm(loss, 'S_%d' % k)) for b in ('N6', 'S', 'C-med') for k in m.W.KS})


def differing_fields(W, reg, want):
    """Q-5: places where a recomputed entry is not the registered one (exact text of every number); no values."""
    def text(v):
        return json.dumps(U.plain(v), sort_keys=True, ensure_ascii=False)
    return ['%s / %s / %s' % (c, s, k) for c, systems in want.items() for s, e in systems.items() for k in e
            if text(W.registered_part(reg[c][s])[k]) != text(e[k])]


# ---------------------------------------------------------------------------------------------------- step D
def descriptive(m, pop, sealed, pre, acts, pool, y, windows):
    """H_k, H'_k and the deletions on the given replaceable windows."""
    W, C, M, n = m.W, m.C, m.M, pop.n
    tr, SC, h1, hp1 = {}, {}, {}, {}
    for si, s in enumerate(U.SYSTEMS):
        S0 = sealed[s]['actions']['S0']
        tr[s], SC[s] = W.Truth(si, pop, S0, y, W.losses(pop, y, {'S0': S0})['S0']), W.Scores(n)
        h1[s], hp1[s] = np.zeros(n), np.where(tr[s].pool, 0.0, np.nan)
    wait = {}

    def jobs():
        for e in windows:
            js = {}
            for s in U.SYSTEMS:
                Y, sw, swr, der, kind = acts[s][e]
                h1[s][e], hp1[s][e], js[s] = W.hindsight(tr[s], e, Y, sw, swr, der, int(pop.L[e]), kind)
                for k in W.KS:
                    slots = [int(o) for o in pre[s]['random_slots_%d' % k][e]]
                    key = M.combo_key(slots, ())
                    SC[s].score(tr[s], e, Y, [('DEL_random_%d' % k, 0, key, [int(der[o - 1]) for o in slots])], {key: pre[s]['random_top1_%d' % k][e]})
            need = {s: W.need_keys(js[s]) for s in U.SYSTEMS}
            wait[e] = (js, need)
            yield e, e, need

    def deliver(_tag, e, res):
        js, need = wait.pop(e)
        for s in U.SYSTEMS:
            got = dict(zip(need[s], C.top1_xy(*res[str(s)])[0])) if need[s] else {}
            SC[s].score(tr[s], e, acts[s][e][0], js[s], got)
    t, i0 = time.time(), pool.items
    pool.run(jobs(), deliver)
    return tr, SC, h1, hp1, {'forwards': pool.items - i0, 'seconds': round(time.time() - t, 1)}


def descriptive_tables(m, pop, tab, tr, SC, h1, hp1):
    W, n = m.W, pop.n

    def val(nm):
        return {s: SC[s].arm(nm)[0] for s in U.SYSTEMS}
    H, Hp = {1: h1, **{k: val('H_%d' % k) for k in W.KS}}, {1: hp1, **{k: val('Hp_%d' % k) for k in W.KS}}
    nil = {s: np.zeros(n) for s in U.SYSTEMS}
    groups = {'H_%d' % k: tab.series(H[k], nil) for k in W.KALL}
    if all(tr[s].pool.all() for s in U.SYSTEMS):
        groups.update({'Hp_%d' % k: tab.series(Hp[k], nil) for k in W.KALL})
        groups.update({'H_%d-Hp_%d' % (k, k): tab.series(H[k], Hp[k]) for k in W.KALL})
    groups.update({'DEL_%s_%d' % (nm, k): tab.series(val('DEL_%s_%d' % (nm, k)), nil) for nm in ('true', 'donor', 'random') for k in W.KS})
    rep, every = np.asarray(pop.repl), np.ones(n, bool)
    return {'gains': tab.bands(groups),
            'donor_ratio': {str(k): {str(s): W.ratio(tab, m.AGG, Hp[k][s], H[k][s], tr[s].pool) for s in U.SYSTEMS} for k in W.KALL},
            'ratio_to_one_swap': {str(k): {str(s): W.ratio(tab, m.AGG, H[k][s], H[1][s], every) for s in U.SYSTEMS} for k in W.KS},
            'windows_without_donor': {str(s): int((~tr[s].pool).sum()) for s in U.SYSTEMS},
            'additive_approximation': {str(s): {nm: W.approx_summary(x) for nm, x in sorted(SC[s].approx.items())} for s in U.SYSTEMS},
            'new_forwards_per_replaceable_window': {str(s): float(SC[s].nf[rep].mean()) for s in U.SYSTEMS}}


# ---------------------------------------------------------------------------------------------------- the run
def run(R):
    a, cfg = R.a, R.cfg
    # ======================================================================================== A: no label
    R.at('environment')
    U.harden()
    m = U.load_modules(cfg, label_side=True)
    from ho_pool import ForwardPool
    W, C = m.W, m.C
    if R.test.get('donor_stream'):
        W.DONOR_STREAM = tuple(R.test['donor_stream'])
    binding = m.READER.REAL
    if a.mode == 'standin':
        binding = m.READER.Binding(**cfg['standin_binding'])
        U.need(binding.standin_root is not None and binding.heldout_h5_sha256 != m.READER.REAL.heldout_h5_sha256 and
               os.path.realpath(cfg['reader']['h5']) != REAL_H5, 'stand-in mode must use a stand-in label file')
    else:
        U.need('standin_binding' not in cfg and cfg['reader']['h5'] == REAL_H5 and cfg['prelabel']['manifest_sha256'] == binding.a1_manifest_sha256, 'real mode binding')
    verify_release(a, cfg, m.READER)
    R.at('inputs')
    import config30
    U.need(cfg['a1']['seal_manifest_sha256']==config30.A1 and cfg['prelabel']['manifest_sha256']==config30.PRE,'original seals')
    import supply
    proof={}
    pop, sealed = U.population(cfg, m, proof)
    U.need(U.keys_sha(pop.keys)==cfg['child']['keys_sha256']==R.session.plan.order,'one sealed key order')
    import scene as extension
    from provider import Provider
    import audit
    provider=Provider.from_index(R.session,m.CB,cfg['reader']['cache_dir'],
                                 R.site.index_rows,R.site.stats,R.site.tokens,audit.found)
    U.need(m.READER.PURPOSE_HELDOUT == R.site.plan.purpose, 'release, reader and grant purpose')
    binding1220=provider.prepare(R,pop,R.site.plan.purpose,caller_run=R.caller_run)
    pre = load_prelabel(cfg, pop, proof)
    supply.schema(cfg['registered']['tables'])
    if a.mode=='real':
        supply.seals(cfg,proof['table'],proof['man'])
        supply.support(pop,sealed,pre,supply.ORDER)
    U.need(pop.n==len(set(pop.keys))==4817 and int(np.sum(pop.repl))==4081,'support')
    for s in U.SYSTEMS:
        for k in W.KS:
            x=pre[s]['output_%d'%k]
            U.need(x.shape==(4817,30,2) and np.isfinite(x).all(),'prelabel support')
    n = pop.n
    want, want_ratio = cfg['registered']['tables'], cfg['registered']['donor_ratio_H']
    acts, led = {}, {}
    for s in U.SYSTEMS:
        led[s] = m.JL.Ledger(m.LED, cfg['ledgers'][str(s)], sealed[s]['bindings']['ledger'], sealed[s]['action_identity'], pop.keys)
        acts[s] = {}
        for e, k in enumerate(pop.keys):
            arrays, _ = led[s].shard(k)
            acts[s][e] = W.menu(arrays, int(pop.L[e]), sealed[s]['actions']['S0'][e]) + (np.asarray(arrays['a_type']).astype(np.int64),)
        R.event('ledger_loaded', seed=s, actions=int(sum(len(x[0]) for x in acts[s].values())))
    r_idx = [int(e) for e in np.flatnonzero(pop.repl)]
    R.at('child')
    work = os.path.join(R.root, 'work')
    os.mkdir(work)
    pool = ForwardPool(U.child_configs(cfg, work, a.mode, R.test.get('child')), os.path.join(work, 'child.err'), max_restarts=0,
                       backoff=float(cfg['backoff_seconds']), on_event=R.event)
    try:
        pool.ensure()
        R.event('child_probe', result=pool.probe)
        warm, good = r_idx[::int(cfg['warmup_stride'])], []

        def warm_jobs():
            for e in warm:
                yield e, e, {s: W.all_keys(led[s].shard(pop.keys[e])[0]) for s in U.SYSTEMS}

        def warm_deliver(_tag, e, res):
            for s in U.SYSTEMS:
                good.append(W.compare(*res[str(s)], led[s].shard(pop.keys[e])[0])['bitwise'])
        pool.run(warm_jobs(), warm_deliver)
        R.event('warmup', windows=len(warm), compared=len(good), bitwise=sum(good), child_command=pool.at)
        U.need(all(good) and len(good) == 3 * len(warm) > 0, 'warm-up: forward differs from the ledger')
        R.at('dry_run')                                        # the same functions on an invented future, results thrown away
        t, c = (np.arange(1, 31) * 0.1)[None, :, None], np.arange(n, dtype=float)[:, None, None]
        fake = sealed[U.SYSTEMS[0]]['actions']['S0'] + np.sin(c) * t + 0.05 * np.cos(c) * t ** 2 * np.array([1.0, -1.0])
        loss, tab, reg = registered_tables(m, pop, sealed, pre, fake)
        U.need(len(differing_fields(W, reg, want)) > 0 and len(new_tables(m, tab, loss)) == 9, 'dry run')
        some = descriptive(m, pop, sealed, pre, acts, pool, fake, r_idx[:5])
        descriptive_tables(m, pop, tab, *some[:4])
        del fake, loss, tab, reg, some
        # ==================================================================================== B: the one opening
        R.at('before_access')
        log, rc = prepared_log(R, m.READER), cfg['reader']
        with open(log.path, encoding='utf-8') as f:
            first = log.FIRST.match(f.read().rstrip('\n'))
        U.need(first is not None, 'start line form')
        reader = registered_reader(R,m.READER.LabelReader.heldout,h5_path=rc['h5'], cache_dir=rc['cache_dir'], cache_windows_sha256=rc['cache_windows_sha256'], keys=pop.keys,
                                              approval_path=rc['approval_path'], approval_sha256=rc['approval_sha256'], release_path=a.release, release_sha256=a.release_sha,
                                              access_log=log, pc_time=first.group(2), binding=binding)
        with reader:
            try:
                traj, mask = reader.read(pop.keys)
            finally:
                R.windows_read = reader.windows_read
        R.at('labels_closed')
        y = np.asarray(traj[:, :30, :2], dtype=np.float64)
        valid = np.asarray(mask, dtype=bool).all(axis=1) & np.isfinite(y).all(axis=(1, 2))
        del traj, mask
        if R.windows_read != n or not valid.all():
            raise U.CheckStop('windows read or label masks differ from the registered read')
        # ==================================================================================== C: main result
        R.at('check_registered')
        loss, tab, reg = registered_tables(m, pop, sealed, pre, y)
        bad = differing_fields(W, reg, want)
        R.event('check_registered', fields=sum(len(e) for v in want.values() for e in v.values()), different=bad)
        if bad or sum(len(e) for v in want.values() for e in v.values()) != 24:
            raise U.CheckStop('the registered values are not reproduced; no multi-object result is made')
        import supplement30 as extra30
        U.need(supply.verify24(W,reg,want,differing_fields)==24,'independent registered comparison')
        extra30.gate(W,reg,want,differing_fields)
        R.at('main_scores')
        tables = new_tables(m, tab, loss)
        U.need(len(tables)==9,'complete contrasts')
        head = {'label': 'supplementary analysis; AutoBot only', 'mode': a.mode, 'design_sha256': cfg['design_sha256'], 'config_sha256': a.config_sha, 'units': 'mm',
                'windows': n, 'replaceable_windows': len(r_idx), 'vehicle_days': len(pop.day_names), 'delta_mm': m.PA.DELTA, 'band_label': 'nominal 98.75%',
                'prelabel_seal_manifest_sha256': cfg['prelabel']['manifest_sha256']}
        U.put_json(os.path.join(R.root, 'RESULTS_MAIN.json'), dict(
            head, auxiliary_note='看过 WOMD 与留出单对象结果后提出', sign='A-B = error(B) - error(A); above 0: A has the lower error', main={c_: v for c_, v in tables.items() if not c_.endswith('C-med')},
            against_C_med={c_: v for c_, v in tables.items() if c_.endswith('C-med')}, registered_reproduced=reg,
            acted={str(k): {str(s): int(pre[s]['acted_%d' % k].sum()) for s in U.SYSTEMS} for k in W.KS}, index_sha256=sorted({b.bundle.sha256 for b in tab.bound.values()})))
        receipt=provider.retain(loss,n,lambda ev:R.event('memory_names',audit=ev))
        import q6
        seal={f:U.sha_file(os.path.join(R.root,f)) for f in ('RESULTS_MAIN.json','WRITE_RECEIPT.json')}
        U.need(R.session.phase=='done' and seal['WRITE_RECEIPT.json']==q6.digest(q6.canonical(receipt)),
               'external receipt mismatch')
        U.put_json(os.path.join(R.root,'MAIN_SEAL.json'),seal)
        R.main_sealed = True
        R.event('main_sealed', sha256=U.sha_file(os.path.join(R.root, 'MAIN_SEAL.json')))
        # ==================================================================================== D: descriptive
        R.at('descriptive_forwards')
        tr, SC, h1, hp1, timing = descriptive(m, pop, sealed, pre, acts, pool, y, r_idx)
        R.at('descriptive_scores')
        identical = {str(s): W.ratio(tab, m.AGG, hp1[s], h1[s], tr[s].pool)['theta'] == want_ratio[str(s)] for s in U.SYSTEMS}
        R.event('check_donor_ratio', identical=identical)
        if not all(identical.values()):
            raise U.CheckStop('the donor placebo does not reproduce the registered ratio')
        U.need(R.main_sealed and R.session.phase=='done','seal before supplement')
        extra=extra30.optional(extra30.supplement,pop,loss,reg,sealed,acts)
        U.put_json(os.path.join(R.root, 'RESULTS_DESCRIPTIVE.json'), dict(
            head, **extra, sign='gain = error(S0) - error(arm), native outputs without calibration', timing=timing, child_failures=pool.failures, child_command_used=pool.at,
            **descriptive_tables(m, pop, tab, tr, SC, h1, hp1)))
        R.event('descriptive_written', sha256=U.sha_file(os.path.join(R.root, 'RESULTS_DESCRIPTIVE.json')))
        # ==================================================================================== E: optional
        info = {'child_failures': pool.failures, 'timing': timing}
        R.at('single_swap_exploratory')
        if R.site.disclosure=='A':
            results=extension.summarize(pop,binding1220,loss,provider.stats,
                                        extension.primary_adapter(tab,m,pop),registered=reg)
        elif R.site.disclosure=='C':
            keys,g=binding1220
            U.need(tuple(pop.keys)==keys and len(g)==n, 'coverage roster')
            U.need(np.isin(g,[0,1,2]).all(),'coverage support')
            results={'coverage':[dict(windows=int((g==j).sum()),
                recordings=len(set(np.asarray(pop.recording)[g==j])),
                days=len(set(np.asarray(pop.vday)[g==j]))) for j in range(3)]}
        else:
            U.need(R.site.disclosure=='OFF' and binding1220 is None, 'unsigned grouping')
            results=None
        if results is not None:
            U.put_json(os.path.join(R.root,'SCENE_AGGREGATES.json'),results)
        info['retention_write_sha256']=receipt['write_sha256']
        R.at('finish')
        return info
    finally:
        pool.close()


def trace_lines(e):
    t, out = e.__traceback__, []
    while t is not None:
        out.append('%s:%d' % (os.path.basename(t.tb_frame.f_code.co_filename), t.tb_lineno))
        t = t.tb_next
    return out[-4:]


def main(argv=None, *, site=None, caller_run=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', required=True, choices=('standin', 'real'))
    for x in ('--config', '--config-sha', '--root', '--release', '--release-sha', '--shared-line'):
        ap.add_argument(x, required=True)
    a = ap.parse_args(argv)
    U.need(a.mode=='real' and site is not None,'trusted supervisor required')
    fields=site.binding.verify(site.identity,site.plan,caller_run)
    U.need(site.binding.pid==os.getpid() and site.accounting.binding==site.binding and
           (a.config,a.config_sha,a.root,a.release,a.release_sha,a.shared_line)==tuple(
           fields[k] for k in ('config','config_sha256','run_root','release','release_sha256',
                               'shared_log_start_line_sha256')), 'site execution differs')
    U.need(type(caller_run) is str and caller_run==site.plan.run,'trusted caller run mismatch')
    import q6
    U.need(U.sha_file(q6.__file__)=='c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9',
           'CL1252 source required')
    accounting=site.accounting
    authority=q6.PinnedAuthority(site.owner_key,site.counter_key,accounting,site.policy)
    session=q6.Session(site.plan,authority,site.signatures,site.storage)
    from isolation import Ordinary
    Ordinary(session.plan,session.auth).allow(a.root,a.config,a.release,a.release+'.start_line')
    os.umask(0o077)
    R = None
    try:
        cfg = U.load_config(a.config, a.config_sha)
        U.need(cfg['mode']==a.mode and cfg['disclosure']==site.disclosure==site.binding.disclosure,
               'configuration scope')
        U.need(not os.path.lexists(a.root), 'run root exists: a second start is not possible')
        os.makedirs(os.path.join(a.root, 'run'), mode=0o700)
        R = Run(a, cfg)
        R.accounting=accounting
        R.site=site
        R.session=session
        R.caller_run=caller_run
        out, rc = dict(run(R), outcome='complete', label_openings=1), 0
    except BaseException as e:  # noqa: BLE001  names only: an exception text could carry values
        known = type(e).__name__ in ('Refused', 'PoolStop', 'Injected', 'CheckStop')
        rc = 4 if R and R.opened else 3
        out = {'outcome': 'stopped', 'stage': R.stage if R else 'launch', 'category': type(e).__name__, 'detail': str(e)[:200] if known else 'withheld',
               'at_line': trace_lines(e), 'label_openings': ('unknown' if R and R.registration_attempted and not R.opened else int(rc == 4))}
    gc.collect()
    if R is not None:
        res = {f: U.sha_file(os.path.join(a.root, f)) for f in ('RESULTS_MAIN.json', 'MAIN_SEAL.json', 'RESULTS_DESCRIPTIVE.json','SCENE_AGGREGATES.json','WRITE_RECEIPT.json') if os.path.exists(os.path.join(a.root, f))}
        if R and R.main_sealed:
            out['retention_write_sha256'] = json.loads(open(os.path.join(a.root,'WRITE_RECEIPT.json'),encoding='utf8').read())['write_sha256']
        out = dict(out, binding_sha256=R.site.binding.fingerprint(), results=res, main_sealed=R.main_sealed, windows_read=R.windows_read, exit_code=rc, time=U.now(), seconds=round(time.time() - R.t0, 1))
        U.put_json(os.path.join(a.root, 'run', 'DONE.json' if rc == 0 else 'STOP.json'), out)
        if R.reserved:
            U.append_line(R.server_log, dict(out, event='closed', run_root=a.root))
    print(json.dumps(out), flush=True)
    return rc


if __name__ == '__main__':
    sys.exit(3)
