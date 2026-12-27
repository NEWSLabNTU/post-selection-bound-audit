"""Edit 20: tests for what edit 19 changed. Expectations are written here before the first run."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
TODO = {
 'rehearsal/issue41.py': [
  ("""holds the data and folder. It signs nothing: the page called signature is made up like the rest, and mode is always made-up unless a
change says otherwise, which release41 refuses at the latest because no label source is attached.\"\"\"
""", """holds the data and folder. It signs nothing: the page called signature is made up like the rest, and mode is always made-up unless a
change says otherwise; the pages of a real release are pinned in release41, so a document made here is refused there.\"\"\"
""")],
 'records/A_store_release/test_release.py': [
  ("('access_log/path', 'relative.md', 'path_form')", "('access_log/path', 7, 'access_log')")],
 'rehearsal/labels_try42.py': [
  ("say(t.source.fit == dict(windows=len(scenes), to_the_bit=len(scenes), largest=0.),", "say(t.source.fit == dict(windows=len(scenes), to_the_bit=len(scenes), largest=0., future_off_the_grid=0, read_again=0),"),
  ("""case('one step of 0.2 s after the anchor', 'label_time')(one(0, lambda s, a: s['metadata'].update(ts=np.where(np.arange(91) > 20, s['metadata']['ts'] + .1, s['metadata']['ts']))))
""", ""),
  ("""    # a wrong program
""", """    # what the Wayformer route gives out is given out here too, and counted
    def steps(at, by):
        return one(0, lambda s, a: s['metadata'].update(ts=np.where(np.arange(91) > at, s['metadata']['ts'] + np.float32(by), s['metadata']['ts'])))
    for name, make in (('one step of 0.2 s right behind the anchor', steps(20, .1)), ('one step of 0.16 s at frame 45', steps(44, .06)), ('a time that is no number at frame 40', steps(39, np.nan))):
        k = name.replace(' ', '_')
        t = truth(folder / ('run_' + k), src, labels(folder / k, scenes, make(scenes))[0])
        got = outcome(t.take)
        say(not isinstance(got, str) and all(np.array_equal(a, b) for a, b in zip(got, y)) and t.source.fit['future_off_the_grid'] == 1, 'given out and counted: ' + name, t.source.fit)
    entry_k, _ = labels(folder / 'two_wrong', scenes, one(0, lambda s, a: (turned(s, 1), turned(a[3], 1), a[4]['metadata'].update(sdc_id='5')))(scenes))
    t = truth(folder / 'run_two_wrong', src, entry_k)
    got = outcome(t.take)
    say(got == 'label_frame' and t.scanned is None and sorted((w.split(',')[0], n) for w, n in t.source.wrong.items()) == [('label_frame', 2), ('label_scene', 1)] and 'line 0' not in str(t.source.wrong),
        'three windows refused: none given out, counted by word and line', t.source.wrong)

    # a fault of the disk on one file: n times, then gone
    def disk(n, word='file_unreadable', kind=Refused, pauses=None):
        t = truth(folder / ('run_disk_%s_%s_%s' % (n, word, pauses)), src, entry)
        L.Converted.PAUSE_S, left, get = 0., [n], src.files.get

        def broken(path, pin):
            if path.endswith('.pkl') and scenes[2]['id'] in path and left[0]:
                left[0] -= 1
                raise kind(word)
            return get(path, pin)
        src.files.get = broken
        try:
            if pauses is not None:
                init = L.Converted.__init__
                L.Converted.__init__ = lambda self, *a: (init(self, *a), setattr(self, 'pauses', pauses))[0]
            got = outcome(t.take)
        finally:
            del src.files.get
            L.Converted.PAUSE_S = 3.
            if pauses is not None:
                L.Converted.__init__ = init
        return got if isinstance(got, str) else all(np.array_equal(a, b) for a, b in zip(got, y)), t.source.fit['read_again'], left[0]
    for name, got, want in (('unreadable twice', disk(2), (True, 2, 0)), ('no memory once', disk(1, 'made-up', MemoryError), (True, 1, 0)), ('unreadable ten times', disk(10), ('file_unreadable', 9, 0)),
                            ('another digest once', disk(1, 'file_digest'), ('file_digest', 0, 0)), ('unreadable, no pause left', disk(5, pauses=3), ('file_unreadable', 3, 1))):
        say(got == want, 'a scene file: ' + name, got)

    # a wrong program
"""),
  ("""    early('annotations of another digest',""", """    early('an object of a slot without a count', 'label_bindings', bound(lambda d: d['annotations']['track_id_counts'][first].pop(next(k for k in scenes[0]['tracks'] if k != scenes[0]['metadata']['sdc_id']))))
    for name, change in (('the ego as a number', lambda d: d['locators'][first].update(sdc_id=int(d['locators'][first]['sdc_id']))), ('a slash behind the folder of the program', lambda d: d['annotations'].update(proto_dir=d['annotations']['proto_dir'] + '/'))):
        t = truth(folder / ('run_form_' + name.replace(' ', '_')), src, bound(change)(json.loads(json.dumps(entry))))
        got = outcome(t.take)
        say(not isinstance(got, str), 'another form of the bindings is taken: ' + name, got if isinstance(got, str) else 'given out')
    early('annotations of another digest',"""),
 ],
 'rehearsal/hooks41.py': [
  ("""  C_breaks:<n>         the first n passes of C break off at the tenth window
""", """  C_breaks:<n>         the first n passes of C break off at the tenth window
  second_ends          in the stage given again the endpoint collection raises at the tenth window, once
  undecided            the three quantities per window cannot be taken, always
"""),
  ("""            elif name == 'moved_table':
""", """            elif name == 'second_ends':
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
            elif name == 'undecided':
                staged_r11.decision42.taken = raises(ValueError)
            elif name == 'moved_table':
"""),
 ],
 'rehearsal/run41.py': [
  ("""    'spent': ('ppp', {'seed_20261006': ['labels']}""", """    # 06: the fit fails when F is sealed, and the stage given again seals another F. 07: C breaks off once, and then one analysis of F in the stage given again
    'F_moved': ('ppp', {'seed_20261006': ['stage', 'moved_truth'], 'seed_20261007': ['write:C:1', 'second_ends']}, {'20261006': ['stage', 'accept'], '20261007': ['stage']}, 0,
                [0, 0, 0], [2, 1, 0], [1, 2, 1], (0, 2)),
    # as 'lasting', and the first acceptance refuses: 'check' runs the acceptance and does not ask about the open record again
    'let_once': ('ppp', {'seed_20261006': ['lasting', 'refuse:1']}, {'20261006': ['accept', 'check', 'accept']}, 1, [1, 0, 0], [3, 0, 0], [3, 1, 1], (1,)),
    'spent': ('ppp', {'seed_20261006': ['labels']}"""),
  ("""    if name in ('no_C', 'C_again', 'C_moved'):
""", """    if name in ('no_C', 'C_again', 'C_moved', 'F_moved'):
"""),
  ("""[('C_failed', 'C', []), ('C_failed', 'label_source_consumed', [])]])[name])
""", """[('C_failed', 'C', []), ('C_failed', 'label_source_consumed', [])]],
            F_moved=[[('stage_failed', 'none', []), ('F_differs', 'F_differs', ['F'])], [('C_failed', 'C', [])], []])[name])
        check('where C broke off is said', [(x['fault']['kind'], x['fault']['word'], bool(x['fault']['where'])) for x in asked if x['fault'].get('category') == 'C'],
              dict(no_C=[('Refused', 'file_digest', True)] * 2, F_moved=[('OSError', 'none', True)]).get(name, [('OSError', 'none', True)] * {'C_again': 4, 'C_moved': 3}.get(name, 0)))
"""),
  ("""            C_moved=[(['stage_01'], ['C'], True)] * 3)[name])
""", """            C_moved=[(['stage_01'], ['C'], True)] * 3, F_moved=[(['stage_02'], [], True), (['stage_02', 'finish_01_of_02'], [], False), (['stage_01'], [], False)])[name])
        check('what came out otherwise is named in the hand-over', [x['differs'] for x in handed], dict(C_moved=[sorted(ALL[:8], key=ARMS.index), ['F_statistics'], []], F_moved=[['F'], [], []]).get(name, [[]] * 3))
"""),
  ("    if name in ('lasting', 'judged'):\n        check('what the last", "    if name in ('lasting', 'judged', 'let_once'):\n        check('what the last"),
  ("""('stage_failed', None): ['end'] if name == 'spent' else ['stage', 'end'],""", """('stage_failed', None): ['end'] if name == 'spent' else ['stage', 'end'],"""),
 ],
 'records/hooks26.py': [
  ("""  late                in the second stage F_profile cannot be written, under neither of its names\"\"\"
""", """  late                in the second stage F_profile cannot be written, under neither of its names
  second_fit          in the second stage the fit fails when its F is sealed\"\"\"
"""),
  ("""    if 'die_at_state' in mine:
""", """    if 'second_fit' in mine:
        import staged_r11
        one, fits = staged_r11.three.one, []

        def late(core, model, seed, ids, origin, cuts, table, draws, stream, *rest):
            fits.append(1)
            if len(fits) == 2:
                for _ in stream:
                    pass
                raise MemoryError('made-up')
            return one(core, model, seed, ids, origin, cuts, table, draws, stream, *rest)
        staged_r11.three.one = late
    if 'die_at_state' in mine:
"""),
 ],
 'records/state26.py': [
  ("""  no_state    as differs, and every STATE is gone: still the first stage
""", """  no_state    as differs, and every STATE is gone: still the first stage
  broken      given again, another F, and then its fit fails; gone while it waits: the first stage counts, C and F are named
"""),
  ("""    differs=(['write:C:1', 'moved_table'], ['die_waiting:2'], ['stage'], 2, 1), no_state=""", """    broken=(['write:C:1', 'moved_truth'], ['second_fit', 'die_waiting:2'], ['stage'], 2, 1),
    differs=(['write:C:1', 'moved_table'], ['die_waiting:2'], ['stage'], 2, 1), no_state="""),
  ("""          ['C_failed', [], 'F_not_whole'] if case == 'not_whole' else ['F_differs', ['F_statistics'], 'F_differs'])
""", """          dict(not_whole=['C_failed', [], 'F_not_whole'], broken=['F_differs', ['F'], 'none']).get(case, ['F_differs', ['F_statistics'], 'F_differs']))
if case == 'not_whole':
    check('the record that is missing', J(sorted(admin.glob('HOLD_*'))[-1])['fault']['records'], ['F_profile'])
"""),
  ("['F_statistics'] if case in ('differs', 'no_state') else [], False, 1))", "dict(differs=['F_statistics'], no_state=['F_statistics'], broken=['F']).get(case, []), False, 1))"),
 ],
 'rehearsal/dress42.py': [
  ("""are made around the truth the native route of Wayformer gives (route B). The set""", """are made around the truth the native route of Wayformer gives (route B), close enough in 06 and 07 that their gate passes and C is read, not in 08. The set"""),
  ("""        z.fixed = sha(z.world.tobytes() + z.centre.tobytes() + struct.pack('<q', z.number))
        return z
""", """        z.fixed = sha(z.world.tobytes() + z.centre.tobytes() + struct.pack('<q', z.number))
        return z

    def _paths(self, seed, i):
        p, y = super()._paths(seed, i), self.scene(i).y
        if i < self.n and seed != SEEDS[-1]:
            p.base = (y + .1 * (p.base - y)).astype(np.float32)
        return p

    def get(self, path, pin):
        \"\"\"The label files come through the reader of the real run.\"\"\"
        if not Path(path).is_relative_to(self.root / 'labels'):
            return super().get(path, pin)
        import ledger41
        return ledger41.Files().get(path, pin)
"""),
  ("""    arms = ['F', *('F_' + k for k in ('acted', 'decision', 'endpoint', 'product', 'profile', 'projection', 'statistics'))]
    say('the same names of records, each seed with these', (sorted(a) == sorted(b), [sorted(k[9:] for k in a if k.startswith(str(s))) for s in SEEDS]), (True, [arms] * 3))
""", """    arms = ['F', *('F_' + k for k in ('acted', 'decision', 'endpoint', 'product', 'profile', 'projection', 'statistics'))]
    both = ['C', 'C_product', 'C_profile', *arms]
    say('the same names of records, each seed with these', (sorted(a) == sorted(b), [sorted(k[9:] for k in a if k.startswith(str(s))) for s in SEEDS]), (True, [both, both, arms]))
"""),
 ],
}
for name, pairs in TODO.items():
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:120])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
    print(name, len(pairs))
