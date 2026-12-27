"""My faults on top of hooks26 (read only). args['own'][<step>] names them.
  second:<record>:<n>  in the second stage the first n writes of that record raise
  second_ends          in the second stage the endpoint collection raises once, at its tenth window
  second_fit           the statistics of the second stage raise after its F was streamed
  second_C             C of the second stage breaks off at the tenth window
  die_seal:<n>:<b|a>   gone at the n-th seal of a record: b = file named, no line in the log; a = just behind the line
  watch                digest of the truth in memory at every take() and at the end of every stage; the label source is taken away after the first take
"""
import hashlib, importlib.util, json, os, sys
from pathlib import Path


def files(doc, step):
    a = doc['rehearsal']['args']
    spec = importlib.util.spec_from_file_location('hooks26', a['hooks26'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = m.files(doc, step)
    own = a['own'].get(step, [])
    if not own:
        return out
    import staged_r11 as staged, store41, common41, ledger41, endpoint40
    stages = [0]
    seed_stage = staged.seed_stage

    def counted(*x, **k):
        stages[0] += 1
        return seed_stage(*x, **k)
    staged.seed_stage = counted
    note = Path(a['note']).with_name('own.jsonl')

    def tell(**k):
        with note.open('a') as f:
            f.write(json.dumps(dict(k, stage=stages[0], step=step)) + '\n')
    for x in own:
        name, *p = x.split(':')
        if name == 'second':
            begin, left = store41.Sink.begin_exclusive, [int(p[1])]

            def begin_exclusive(self, seed, arm, begin=begin, left=left, what=p[0]):
                base = '_'.join(arm.split('_')[:2])
                if stages[0] == 2 and base == what and left[0]:
                    left[0] -= 1
                    raise OSError('made-up')
                return begin(self, seed, arm)
            store41.Sink.begin_exclusive = begin_exclusive
        elif name == 'second_ends':
            right, calls = endpoint40.window, []

            def window(*x, right=right, calls=calls):
                if stages[0] == 2:
                    calls.append(1)
                    if len(calls) == 10:
                        raise ValueError('made-up')
                return right(*x)
            endpoint40.window = window
        elif name == 'second_fit':
            one = staged.three.one

            def late(core, model, seed, ids, origin, cuts, table, draws, stream, *rest, one=one):
                if stages[0] == 2:
                    for _ in stream:
                        pass
                    raise MemoryError('made-up')
                return one(core, model, seed, ids, origin, cuts, table, draws, stream, *rest)
            staged.three.one = late
        elif name == 'die_seal':
            n, when, left = int(p[0]), p[1], [int(p[0])]
            line = common41.line

            def lines(path, line=line, left=left, when=when):
                right = line(path)

                def add(event):
                    if event.get('event') == 'sealed':
                        left[0] -= 1
                        if not left[0] and when == 'b':
                            os._exit(9)
                        right(event)
                        if not left[0]:
                            os._exit(9)
                    else:
                        right(event)
                return add
            common41.line = lines
        elif name == 'watch':
            main = sys.modules['__main__']
            take = main.Truth.take
            h = lambda t: hashlib.sha256(b''.join(v.tobytes() for v in t.y) + repr([sorted(s) if s is not None else None for s in t.selected]).encode()).hexdigest()[:16]

            def watched(self, take=take):
                y = take(self)
                tell(take=h(self), same_object=y is self.y, opened=self.opened)

                class Gone:
                    def __getattr__(self, k):
                        tell(asked_again=k)
                        raise RuntimeError('the source is gone')
                self.source = Gone()
                self.open = lambda: tell(open_again=True)
                return y
            main.Truth.take = watched
            stage = main.Seed.stage

            def st(self, stage=stage):
                try:
                    return stage(self)
                finally:
                    if self.truth.y is not None:
                        tell(end=h(self.truth), folder=self.folders[0].name)
            main.Seed.stage = st
    return out
