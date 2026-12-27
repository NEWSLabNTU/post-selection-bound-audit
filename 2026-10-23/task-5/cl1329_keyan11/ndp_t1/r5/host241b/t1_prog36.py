"""NDPNet T1 progress lines, per-seed memory peaks and the policy step timing (research 11, 2026-12-23).  Original side
only (241 kit, not pinned by the entry); supplement SUPP01_NDP_T1_RUNTIME_20261223.md (b26f3df4...) section 2 item 3.

Progress(main, policies, kernel, log, ...) installs, for one T1 call, pass-through wrappers that call the original
function first or last and only add a log line (stage name, counters, seconds, resident memory; never a value of a
window, a label, a score or a path):
  main.scoring    'seed start' (resets the process's peak resident size, /proc/self/clear_refs 5) and 'seed scored';
  main.private    'seed private' and 'seed written' (with VmHWM: the seed's own peak since 'seed start');
  main.joint      'joint start' and 'joint end';
  kernel.score_ext  'fit start' / 'fit end' with the call's number inside the seed (1, 2: the two views of the main
                  table; 3: the policy adapter's geometry fit);
  kernel.rss_check  'fit stage' with the reader's own stage tag (after_tables, after_C_CG, pass2, after_S, N_N6_a3,
                  end, ...), after the original check has run;
  policies.run    'policies start' and 'policies end'; afterwards torch.set_num_threads(1) again, the setting the
                  main-table fits of the next seed ran under before (the policy core sets 8 threads in every fit);
  policies.core.nested  'policy start' / 'policy end' (policy name, number of fits);
  policies.core.train   'policy fit' (policy, steps trained, seconds), one line per fit.
Timing (rehearsal only, timing_steps > 0, first seed only): before that seed's policy training, with the same tables the
policy adapter builds, one fit per learned policy (outer fold 0, inner fold 1, the registered derived seed) trained for 1
step and for timing_steps steps with core.Config(budgets=(steps,)) and the core's default thread count; the line
'timing' gives seconds and (t_steps - t_1) / (steps - 1) per policy.  Its fits are thrown away; each fit draws its own
generator streams (core.make_net forks the torch generator), so the policy training that follows is unchanged.
Every wrapper's own failure is caught and logged; the original call's exception passes unchanged.  uninstall() restores
every original.
t1_prog36 supersedes t1_prog35 (099a2e22..., run once, in the PC walk r10q): the timing first trains one discarded 1-step
fit (in r10q the first measured fit, 1 step of G_direct, took 2.5 s of first-call set-up, which made its per-step figure
negative).  No other change."""
import os
import time

STAGES = []


def _status():
    out = {}
    try:
        with open('/proc/self/status') as f:
            for line in f:
                k = line.split(':')[0]
                if k in ('VmHWM', 'VmRSS'):
                    out[k] = int(line.split()[1]) * 1024
    except OSError:
        pass
    return out


def _reset_peak():
    try:
        with open('/proc/self/clear_refs', 'w') as f:
            f.write('5')
        return True
    except OSError:
        return False


class Progress:
    def __init__(self, main, policies, kernel, log, *, timing_steps=0):
        self.main, self.policies, self.kernel, self.log = main, policies, kernel, log
        self.timing_steps = int(timing_steps)
        self.seed = None
        self.fit = 0
        self.timed = None
        self.peaks = {}
        self.orig = None

    def line(self, stage, **kw):
        try:
            kw.update(_status())
            kw.setdefault('seed', self.seed)
            self.log(stage, **kw)
        except Exception:
            pass

    def install(self):
        m, pol, k = self.main, self.policies, self.kernel
        core = pol.core
        o = dict(scoring=m.scoring, private=m.private, joint=m.joint, score_ext=k.score_ext, rss_check=k.rss_check,
                 run=pol.run, nested=core.nested, train=core.train)
        self.orig = o
        me = self

        def scoring(*a, **kw):
            me.seed, me.fit = (a[1] if len(a) > 1 else None), 0
            me.line('seed start', peak_reset=_reset_peak())
            t0 = time.monotonic()
            out = o['scoring'](*a, **kw)
            me.line('seed scored', seconds=round(time.monotonic() - t0, 1))
            return out

        def private(out, p, parts):
            me.line('seed private')
            r = o['private'](out, p, parts)
            st = _status()
            me.peaks[str(me.seed)] = st.get('VmHWM')
            me.line('seed written')
            return r

        def joint(*a, **kw):
            me.seed = None
            me.line('joint start')
            r = o['joint'](*a, **kw)
            me.line('joint end')
            return r

        def score_ext(*a, **kw):
            me.fit += 1
            n = me.fit
            me.line('fit start', fit=n)
            t0 = time.monotonic()
            r = o['score_ext'](*a, **kw)
            me.line('fit end', fit=n, seconds=round(time.monotonic() - t0, 1))
            return r

        def rss_check(tag, chk):
            r = o['rss_check'](tag, chk)
            me.line('fit stage', fit=me.fit, tag=str(tag))
            return r

        def run(scenes, actions, targets, speeds, design, fit, history, *, seed, geometry_result=None):
            if me.timing_steps > 0 and me.timed is None:
                me.timed = {}
                try:
                    me.timing(scenes, targets, speeds, history, seed)
                except Exception as e:
                    me.timed['error'] = type(e).__name__ + ': ' + str(e)[:160]
                me.line('timing', **{'timing': me.timed})
            me.line('policies start')
            t0 = time.monotonic()
            try:
                return o['run'](scenes, actions, targets, speeds, design, fit, history, seed=seed,
                                geometry_result=geometry_result)
            finally:
                me.line('policies end', seconds=round(time.monotonic() - t0, 1))
                try:
                    import torch
                    torch.set_num_threads(1)
                except Exception as e:
                    me.line('threads reset failed', error=type(e).__name__)

        def nested(dev, lab, s, policy, cfg, log, variant='own'):
            me.line('policy start', policy=policy, threads=cfg.threads, budgets=list(cfg.budgets))
            t0 = time.monotonic()
            r = o['nested'](dev, lab, s, policy, cfg, log, variant)
            me.line('policy end', policy=policy, fits=len(log), seconds=round(time.monotonic() - t0, 1))
            return r

        def train(dev, lab, s, policy, train_days, seed, cfg, max_step, log, variant='own'):
            t0 = time.monotonic()
            r = o['train'](dev, lab, s, policy, train_days, seed, cfg, max_step, log, variant)
            me.line('policy fit', policy=policy, steps=int(max_step), seconds=round(time.monotonic() - t0, 2))
            return r

        m.scoring, m.private, m.joint = scoring, private, joint
        k.score_ext, k.rss_check = score_ext, rss_check
        pol.run, core.nested, core.train = run, nested, train
        return self

    def timing(self, scenes, targets, speeds, history, seed):
        import numpy as np
        import torch
        pol = self.policies
        core = pol.core
        train = self.orig['train']
        d, lab, _, _ = pol.tables(scenes, history, seed)
        d.v0 = np.asarray(speeds)
        si = core.SYSTEMS.index(seed)
        days = set(range(len(d.day_names))) - d.fold_days(0)
        fit_days = days - d.fold_days(1)
        sd = core.derived_seed(core.SYSTEMS[si], 0, 1)
        steps = self.timing_steps
        train(d, lab, si, core.LEARNED[0], fit_days, sd, core.Config(budgets=(1,)), 1, [])   # discarded warm-up
        for policy in core.LEARNED:
            got = {}
            for n in (1, steps):
                cfg = core.Config(budgets=(n,))
                t0 = time.perf_counter()
                train(d, lab, si, policy, fit_days, sd, cfg, n, [])
                got[n] = time.perf_counter() - t0
                got['threads'] = cfg.threads
                got['torch_threads'] = torch.get_num_threads()
            self.timed[policy] = dict(seconds_1=round(got[1], 3), seconds_n=round(got[steps], 3), steps=steps,
                                      per_step=round((got[steps] - got[1]) / (steps - 1), 5),
                                      threads=got['threads'], torch_threads=got['torch_threads'])

    def uninstall(self):
        if not self.orig:
            return
        o = self.orig
        m, pol, k = self.main, self.policies, self.kernel
        m.scoring, m.private, m.joint = o['scoring'], o['private'], o['joint']
        k.score_ext, k.rss_check = o['score_ext'], o['rss_check']
        pol.run, pol.core.nested, pol.core.train = o['run'], o['nested'], o['train']
        self.orig = None
