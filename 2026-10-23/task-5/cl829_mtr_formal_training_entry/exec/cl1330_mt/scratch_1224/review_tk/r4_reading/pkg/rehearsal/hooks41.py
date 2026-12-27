"""Faults for rehearsals of the first read. A release can name this module only in made-up mode; common41.reader() calls files(doc, step)
in every step. args = {"faults": {"<step>": [fault, ...]}, "generated": null or the arguments of generated41.Generated}.
Every fault strikes a fixed number of times and is then gone, as a full disk or a passing I/O error would be.
  write:<record>:<n>   the first n writes of that record (any suffix) raise
  <x>_stream           x = paths, bias, ends, cert: the collection of projection, 12b, endpoints, 12b on C raises at the tenth window, once
  stage                the statistics raise after the whole of F was streamed, once
  after_records        the first stage breaks off behind the last record of F, once
  unlisted:<n>         the folder of a stage that broke off cannot be listed when it is compared with the one given again, the first n times
  labels               the label source breaks off after ten windows
  marks                the annotations raise, once
  numbers              the annotations name objects by number, always
  unkept               the gains and winners of kept43 cannot be worked out, always
  supplement           the function behind the supplement of the joint step raises, always (step joint)
  executed             the one that adds the executed share to it raises, always (step joint)
  moved_gain           the stage given again forms one gain of F_gain off by a millionth of a millimetre, all else as before
  moved_decision       the same for one projection in F_decision
  no_gain_again        F_gain cannot be worked out in the stage given again
  types                the stage list says TYPE_VEHICLE where it says VEHICLE
  lasting              the endpoint table raises at every window, always
  absent               the label source is not there when it is asked before the access record, once in the whole run
  die                  the process is gone when the acceptance would start
  root_records         below the root no record but F and C can be made, and the log there takes only their lines
  C_shard, F_later     a byte of one C shard differs in the seed step; a byte of one F shard differs from its third opening on, twice
  refuse:<n>           the first n acceptances end with 1
  silent:<n>           the same, without a word: no verdict
  asks, opens          in a run without a label source the tenth window asks for one, or opens a file below a closed place, and swallows any Exception
  receipt:<n>          the first n writes of HANDED raise
  moved_truth          the stage given again finds one coordinate of one window in memory moved by a millionth of a millimetre
  moved_table          the stage given again forms one gain of one window in F_statistics off by the same, all else as before
  forget               the stage given again finds no truth in memory
  C_breaks:<n>         the first n passes of C break off at the tenth window
  second_ends          in the stage given again the endpoint collection raises at the tenth window, once
  undecided            the three quantities per window cannot be taken, always
It also keeps a list of the label files opened, in args["note"]. args["maker"]: the module that makes the generated set, generated41 if not named.
args["measure"], a file: how far the two separately written fits of a seed are apart, in mm, and the largest feature difference; nothing is
changed. The comparison itself stays the one of fit29/independent.py."""
import json
import os
import subprocess
import sys
from pathlib import Path


def times(n, act, right):
    left = [n]

    def inner(*a, **k):
        if left[0]:
            left[0] -= 1
            return act(*a, **k)
        return right(*a, **k)
    return inner


def raises(kind):
    def act(*a, **k):
        raise kind('made-up')
    return act


class Watched:
    """Another reader of the same signature in front of the real one."""

    def __init__(self, inner, doc, faults, step):
        self.inner, self.doc, self.faults, self.step, self.seen = inner, doc, faults, step, {}
        self.note = Path(doc['rehearsal']['args']['note'])

    files = property(lambda self: self.inner.files)
    bytes = property(lambda self: self.inner.bytes)
    seconds = property(lambda self: getattr(self.inner, 'seconds', None))

    def label_of(self, path):
        """The seed for which this label file is opened, or None if it is no label file."""
        x = self.doc['labels']
        if x['kind'] == 'womd-converted':
            return self.step.split('_')[-1] if str(path) == x['annotations']['path'] or Path(path).is_relative_to(x['converted_root']) else None
        return next((s for s, v in x.get('seeds', {}).items() if str(path) in [e['path'] for e in v.values()]), None)

    def damaged(self, path):
        p = Path(path)
        if p.parent.name != 'w' or p.parent.parent.name not in ('F', 'C'):
            return False
        arm = p.parent.parent.name
        k = self.seen[arm, p.name] = self.seen.get((arm, p.name), 0) + 1
        first = min(x for a, x in self.seen if a == arm) == p.name
        return first and ('C_shard' in self.faults and arm == 'C' or 'F_later' in self.faults and arm == 'F' and k in (3, 4))

    def get(self, path, pin):
        seed = self.label_of(path)
        if seed:
            recorded = (Path(self.doc['root']) / 'admin' / ('ACCESS_%s.jsonl' % seed)).exists()
            with self.note.open('a') as f:
                f.write('%s %s\n' % (path, 'recorded' if recorded else 'NOT RECORDED'))
        if self.damaged(path):
            import ledger41                              # one byte changed, given to the reader of the real files
            data = bytearray(self.inner.get(path, pin))
            data[len(data) // 2] ^= 1
            copy = self.note.with_name('damaged_%d_%s' % (len(self.seen), Path(path).name))
            copy.write_bytes(data)
            return ledger41.Files().get(copy, pin)
        data = self.inner.get(path, pin)
        return data.replace(b'"VEHICLE"', b'"TYPE_VEHICLE"') if 'types' in self.faults and str(path) == self.doc['inputs']['stage']['path'] else data


def measure(path, step):
    import numpy as np
    from fit29 import independent
    right, rebuild, seen = independent.compare_fold, independent.rebuild, []
    add = lambda **k: open(path, 'a').write(json.dumps(dict(k, step=step), sort_keys=True) + '\n')

    def compare_fold(observed, reference, eps):
        u, tau = observed.totals, []
        for arm, key in (('N6', 'N6|F0'), ('S', 'S|F0')):
            for a in range(5):
                x, y = observed.per_fold[key][a]['chosen']['tau'], reference['parameters'][arm, a][3]
                tau.append(0. if x == y else abs(x - y))
        far = {k: float(np.abs(v - reference[k]).max()) for k, v in (
            ('C', observed.baseline), ('W4', u['N6|F0'] - observed.baseline), ('W1', u['S|F0'] - observed.baseline), ('W2', u['S|F0'] - u['N6|F0']))}
        add(apart_mm=far, thresholds_mm=max(tau), tolerance_mm=eps, chosen=[[list(map(float, reference['parameters'][arm, a][:3])) for a in range(5)] for arm in ('N6', 'S')])
        return right(observed, reference, eps)
    independent.compare_fold = compare_fold


def files(doc, step):
    import ledger41
    args = doc['rehearsal']['args']
    faults = args['faults'].get(step, [])
    if args['generated'] != 'none':
        import importlib.util
        maker = args.get('maker', 'generated41')
        spec = importlib.util.spec_from_file_location(maker, Path(__file__).with_name(maker + '.py'))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        inner = m.Generated(**args['generated'])
    else:
        inner = ledger41.Files()
    main = sys.modules['__main__']
    if args.get('measure') and step.startswith('seed'):
        measure(args['measure'], step)
    if faults:
        import endpoint40, labels41, profile39, projection39, staged_r11, store41
        streams = dict(paths=(projection39, 'window'), bias=(profile39, 'window'), ends=(endpoint40, 'window'), cert=(profile39, 'again'))
        begin = store41.Sink.begin_exclusive
        counts = {f.split(':')[1]: int(f.split(':')[2]) for f in faults if f.startswith('write:')}

        def begin_exclusive(self, seed, arm):
            h = begin(self, seed, arm)
            base = '_'.join(arm.split('_')[:2])
            if counts.get(base, 0):
                counts[base] -= 1
                h.write = raises(OSError)
            return h
        store41.Sink.begin_exclusive = begin_exclusive
        for f in faults:
            name = f.split(':')[0]
            n = int(f.split(':')[-1]) if ':' in f else 1
            if name.endswith('_stream'):
                m, k = streams[name[:-7]]
                right, calls = getattr(m, k), []

                def tenth(*a, right=right, calls=calls):
                    calls.append(1)
                    if len(calls) == 10:
                        raise ValueError('made-up')
                    return right(*a)
                setattr(m, k, tenth)
            elif name == 'stage':
                right = staged_r11.three.one

                def late(core, model, seed, ids, origin, cuts, table, draws, stream, *rest):
                    for _ in stream:
                        pass
                    raise MemoryError('made-up, in window %s' % ids[10])     # a name that must not reach any administrative file
                staged_r11.three.one = times(1, late, right)
            elif name == 'after_records':
                staged_r11.certificate_rows = times(1, raises(MemoryError), staged_r11.certificate_rows)
            elif name == 'unlisted':
                main.sealed = times(n, raises(OSError), main.sealed)
            elif name == 'labels':
                scan = labels41.MadeUp.scan

                def broken(self, rows):
                    for i, x in enumerate(scan(self, rows)):
                        if i == 10:
                            raise OSError('made-up')
                        yield x
                labels41.MadeUp.scan = broken
            elif name == 'numbers':
                kind, named = labels41.MadeUp, labels41.MadeUp.annotations
                kind.annotations = lambda self, ids, named=named: {k: dict(v, selected={hash(x) for x in v['selected']}) for k, v in named(self, ids).items()}
            elif name in ('asks', 'opens'):
                context, asked = ledger41.context, []

                def nosy(m, context=context, asked=asked, name=name):
                    asked.append(1)
                    if len(asked) == 10:
                        try:
                            labels41.attach(None, None, 20261006) if name == 'asks' else open(doc['labels']['closed'][0], 'rb').read(1)
                        except Exception:
                            pass
                    return context(m)
                ledger41.context = nosy
            elif name == 'lasting':
                endpoint40.window = raises(ValueError)
            elif name == 'marks':
                labels41.MadeUp.annotations = times(1, raises(OSError), labels41.MadeUp.annotations)
            elif name == 'absent':
                flag, ready = Path(args['note']).with_name('was_absent'), labels41.MadeUp.ready

                def missing(self, flag=flag, ready=ready):
                    if not flag.exists():
                        flag.touch()
                        store41.need(False, 'label_source_absent')
                    return ready(self)
                labels41.MadeUp.ready = missing
            elif name == 'die':
                subprocess.run = lambda *a, **k: os._exit(9)
            elif name == 'root_records':
                import common41
                root, line, inner_begin = Path(doc['root']), common41.line, store41.Sink.begin_exclusive

                def full(self, seed, arm, root=root, inner_begin=inner_begin):
                    if self.folder.is_relative_to(root) and arm not in ('F', 'C'):
                        raise OSError(28, 'made-up')
                    return inner_begin(self, seed, arm)

                def lines(path, root=root, line=line):
                    right = line(path)
                    return right if not Path(path).is_relative_to(root) else (
                        lambda event: right(event) if event.get('arm') in ('F', 'C') else raises(OSError)())
                store41.Sink.begin_exclusive, common41.line = full, lines
            elif name in ('refuse', 'silent'):
                run, text = subprocess.run, b'F REFUSED, C accepted\n' if name == 'refuse' else b''
                fake = lambda *a, text=text, **k: subprocess.CompletedProcess(a[0], 1, text, b'')
                subprocess.run = times(n, fake, run)
            elif name == 'C_breaks':
                import ledger41
                right, passes = ledger41.Source.certificate, []

                def certificate(self, *a, right=right, passes=passes, n=n, **k):
                    passes.append(1)
                    for i, x in enumerate(right(self, *a, **k)):
                        if i == 10 and len(passes) <= n:
                            raise OSError('made-up')
                        yield x
                ledger41.Source.certificate = certificate
            elif name in ('moved_truth', 'forget'):
                take, taken = main.Truth.take, []

                def second(self, take=take, taken=taken, name=name):
                    taken.append(1)
                    if len(taken) == 2 and name == 'forget':
                        self.y = self.scanned = None
                    elif len(taken) == 2:
                        self.y[3] = self.y[3].copy()
                        self.y[3][7, 0] += 1e-9
                    return take(self)
                main.Truth.take = second
            elif name == 'second_ends':
                stage, window, stages, calls = staged_r11.seed_stage, endpoint40.window, [], []

                def counted(*a, stage=stage, stages=stages, **k):
                    stages.append(1)
                    return stage(*a, **k)

                def ends(*a, window=window, stages=stages, calls=calls):
                    if len(stages) == 2:
                        calls.append(1)
                        if len(calls) == 10:
                            raise ValueError('made-up')
                    return window(*a)
                staged_r11.seed_stage, endpoint40.window = counted, ends
            elif name == 'unkept':
                staged_r11.kept43.BUILD = dict.fromkeys(staged_r11.kept43.BUILD, raises(ValueError))
            elif name == 'supplement':
                staged_r11.fitted24.after_joint = raises(ValueError)
            elif name == 'executed':
                staged_r11.three.attach_executed = raises(ZeroDivisionError)
            elif name == 'moved_gain':
                right, made = staged_r11.kept43.BUILD['F_gain'], []

                def moved(*a, right=right, made=made):
                    made.append(1)
                    head, arrays = right(*a)
                    if len(made) == 2:
                        arrays['gain'][5] += 1e-6
                    return head, arrays
                staged_r11.kept43.BUILD = dict(staged_r11.kept43.BUILD, F_gain=moved)
            elif name == 'no_gain_again':
                first, stages = staged_r11.seed_stage, []

                def told(*a, first=first, stages=stages, **k):
                    stages.append(1)
                    if len(stages) == 2:
                        staged_r11.kept43.BUILD = dict(staged_r11.kept43.BUILD, F_gain=raises(ValueError))
                    return first(*a, **k)
                staged_r11.seed_stage = told
            elif name == 'moved_decision':
                taken_down, turns = staged_r11.decision42.record, []

                def other(*a, taken_down=taken_down, turns=turns):
                    turns.append(1)
                    head, arrays = taken_down(*a)
                    if len(turns) == 2:
                        arrays = dict(arrays, projection=arrays['projection'].copy())
                        arrays['projection'][5] += 1e-9
                    return head, arrays
                staged_r11.decision42.record = other
            elif name == 'undecided':
                staged_r11.decision42.taken = raises(ValueError)
            elif name == 'moved_table':
                right, made = staged_r11.statistics_record, []

                def off(out, z, right=right, made=made):
                    made.append(1)
                    head, arrays = right(out, z)
                    if len(made) == 2:
                        arrays['N3|F0'] = arrays['N3|F0'].copy()
                        arrays['N3|F0'][(arrays['N3|F0'] != arrays['baseline']).nonzero()[0][0]] += 1e-9      # where it acted: elsewhere the acceptance refuses a gain of its own
                    return head, arrays
                staged_r11.statistics_record = off
            elif name == 'late_gain':                            # from the second stage on one gain of F_gain is moved, and its first two writes and those of F_acted fail
                stage9, stages9, build9, begin9, left9 = staged_r11.seed_stage, [], staged_r11.kept43.BUILD['F_gain'], store41.Sink.begin_exclusive, {'F_gain': 2, 'F_acted': 2}

                def counted9(*a, **k):
                    stages9.append(1)
                    return stage9(*a, **k)

                def moved9(*a):
                    head, arrays = build9(*a)
                    if len(stages9) >= 2:
                        arrays['gain'][5] += 1e-6
                    return head, arrays

                def full9(self, seed, arm):
                    base = '_'.join(arm.split('_')[:2])
                    if len(stages9) >= 2 and left9.get(base):
                        left9[base] -= 1
                        raise OSError(28, 'made-up')
                    return begin9(self, seed, arm)
                staged_r11.seed_stage, store41.Sink.begin_exclusive = counted9, full9
                staged_r11.kept43.BUILD = dict(staged_r11.kept43.BUILD, F_gain=moved9)
            elif name == 'receipt':
                import common41
                put, left = common41.put, [n]

                def held(path, data, put=put, left=left):
                    if Path(path).name.startswith('HANDED') and left[0]:
                        left[0] -= 1
                        raise OSError('made-up')
                    return put(path, data)
                common41.put = held
    return Watched(inner, doc, faults, step)
