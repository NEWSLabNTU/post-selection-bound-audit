"""Edit 1 on the copied program: an error of C holds the seed and asks a person. Usage: e01_c_stop.py"""
from pathlib import Path
R = Path(__file__).resolve().parents[2]


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:70])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


change('code/seed41.py',
 ("""this process. staged_r10.seed_stage() makes F first and C after it.
""", """this process. staged_r10.seed_stage() makes F first and C after it. An error while C is computed holds the seed (certificate_failed) once the
records of F are complete: C is never given up without a person.
"""),
 ("""  stage   the whole stage once more in a new folder with the truth still in memory; only where the stage itself failed
""", """  stage   the whole stage once more in a new folder with the truth still in memory; only where the stage itself failed or C did. After an
          error of C every record of F made again must be, byte for byte, the one already sealed; if one is not, or C fails again, the first
          stage stays what it was and the process holds again, in the first case without 'stage'. No label source is called
"""),
 ("""  accept  a person has judged. Where a record stays open for good""", """  accept  a person has judged. Where C failed: the seed goes on without its C. Where a record stays open for good"""),
 ("""from the files themselves; F_product must be among them, whole. Where something is open there, or damaged""", """from the files themselves; F_product must be among them, whole. Where something is open there, a C that failed and that nobody gave up included, or damaged"""),
 ("""        self.notes, self.owed = 0, None
""", """        self.notes, self.owed, self.without_C = 0, None, 'none'          # the order of the person who gave C up
"""),
 ("""        new = fresh(base, '%s_%02d' % (kind, k))
""", """        new = fresh(base, '%s_%02d' % (kind, k) + ('_of_' + self.folders[0].name.split('_')[1] if kind == 'finish' else ''))     # the stage it completes
"""),
 ("""    def state(self, out):
""", """    def once_more(self, out):
        \"\"\"The whole stage again after an error of C, labels from memory. (new, which records of F differ, fault): new is None unless F came out
        byte for byte as it was sealed and C is there. Nothing of the first stage is touched.\"\"\"
        before, differs = self.folders, []

        def sealed(x):
            return {a: x.receipts[staged.kept(x.receipts, a)] for a in F_RECORDS if a not in staged.unfinished(x) and staged.kept(x.receipts, a)}
        try:
            new = self.stage()
            for _ in range(BY_ITSELF):
                if staged.unfinished(new):
                    self.finish(new)
            a, b = sealed(out), sealed(new)
            differs = sorted(k for k in set(a) & set(b) if a[k] != b[k])
            need(not differs, 'F_differs')
            need('F_product' in b, 'F_product_open')
            need(not lost(new), 'C_failed_again')
            return new, differs, 'none'
        except BaseException as e:
            self.folders = before
            return None, differs, c.fault(e)

    def state(self, out):
"""),
 ("""folders=[str(f) for f in self.folders], unannotated=self.truth.unannotated,
                    open=staged.unfinished(out))
""", """folders=[str(f) for f in self.folders], unannotated=self.truth.unannotated,
                    without_C=self.without_C, open=staged.unfinished(out) + (['C'] if lost(out) and self.without_C == 'none' else []))
"""),
 ("""        self.note(out)
        tries = 0
        while True:
""", """        self.note(out)
        tries, differs, again = 0, [], 'none'
        while True:
"""),
 ("""                    if x['action'] == 'accept':
                        break
            self.note(out)
""", """                    if x['action'] == 'accept':
                        break
            if lost(out) and self.without_C == 'none':
                x = self.wait('certificate_failed', ('accept', 'end') if differs else ('stage', 'accept', 'end'), failure=out.failure, F_differs=differs, fault=again)
                if x['action'] == 'end':
                    return 20
                if x['action'] == 'stage':
                    new, differs, again = self.once_more(out)
                    c.say(step='seed', seed=self.seed, state='stage given again', C='sealed, F as it was' if new else 'not taken', F_differs=differs)
                    if new:
                        out, tries = new, 0
                        self.note(out)
                    continue
                self.without_C = judged = sha(wire(x))
            self.note(out)
"""),
 ("""def number_of(state):
""", """F_RECORDS = ('F', 'F_product', 'F_statistics', 'F_acted') + staged.THREE


def lost(out):
    \"\"\"C was to be computed and its journal is not sealed.\"\"\"
    return out.product.gate['pass'] and 'C' not in out.receipts


def number_of(state):
"""),
 ("""    later = sorted((f for b in homes for f in b.glob('finish_*')), key=number)          # made only after the last stage had returned
""", """    later = sorted((f for b in homes for f in b.glob('finish_*')), key=number)          # each names the stage it completes
"""),
 ("""    for i, where in enumerate(stages):
        folders, at = [where] + (later if i == 0 else []), {}
""", """    for where in stages:
        folders, at = [where] + [f for f in later if int(f.name.split('_')[3]) == number(where)], {}
"""),
 ("""    got, changed = dict(x['handed']['receipts']) if x else {}, []
""", """    unannotated = x['unannotated'] if x else 'not known'
    if x and 'C' in x['open']:                           # after an error of C the stage was given again, and the process died before it could say so
        for f, s in found:
            both = [(staged.kept(s, a), staged.kept(seen, a)) for a in F_RECORDS]
            if number(f[0]) > number(folders[0]) and staged.kept(s, 'C_product') and all(s[a] == seen[b] for a, b in both if a and b):
                x, folders, seen = None, f, s
                break
    got, changed = dict(x['handed']['receipts']) if x else {}, []
"""),
 ("""folders=[str(f) for f in folders], unannotated=x['unannotated'] if x else 'not known',
                open=still + (['C'] if lost and (not x or 'C' in x['open']) and 'C' not in failed else []), changed=changed, spare=spare,
""", """folders=[str(f) for f in folders], unannotated=unannotated, without_C=x.get('without_C', 'none') if x else 'none',
                open=still + (['C'] if gone and (not x or 'C' in x['open']) else []), changed=changed, spare=spare,
"""),
 ("""    lost = head('F_product')['gate']['pass'] and 'C' not in got
    spare = 'absent' if away and (still or changed or lost) else 'there or not needed'
""", """    gone = head('F_product')['gate']['pass'] and 'C' not in got
    spare = 'absent' if away and (still or changed or gone) else 'there or not needed'
"""),
 ("""    ended = None if not lost or staged.kept""", """    ended = None if not gone or staged.kept"""),
)
print('done')
