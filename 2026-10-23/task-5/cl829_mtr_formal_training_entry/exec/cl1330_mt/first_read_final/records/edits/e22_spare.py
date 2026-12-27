"""Edit 22, from the check of the review (stops 3): the finish of a repeated stage takes turns between the root and the spare folder, as after a first stage;
and answer41.py puts a further 'stage' or 'check' at the same place when the owner's own words order it."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
TODO = {
 'code/seed41.py': [("""                    for _ in range(0 if new.failure else BY_ITSELF):
""", """                    for k in range(0 if new.failure else BY_ITSELF):
"""), ("""                                self.finish(new)
""", """                                self.finish(new, spare=bool(self.r.spare) and k % 2 == 1)
""")],
 'watch/answer41.py': [("""  <python> -B -s answer41.py <root> HOLD_<seed>_<k>.json accept|end owner <file with the owner's own words, naming the seed>
""", """  <python> -B -s answer41.py <root> HOLD_<seed>_<k>.json accept|end owner <file with the owner's own words, naming the seed>
                                                         stage|check owner <the same>    a second time at the same place, when the owner orders it
"""), ("""It refuses: a word the HOLD does not allow; stage or check a second time at the same place of a seed; accept""", """It refuses: a word the HOLD does not allow; stage or check a second time at the same place of a seed without the owner's words; accept"""),
 ("            if word in ('stage', 'check') and h.exists()", "            if who != 'owner' and word in ('stage', 'check') and h.exists()"),
 ("    if word in ('accept', 'end'):\n        need(who == 'owner' and words, 'only_the_owner')\n", "    need(word not in ('accept', 'end') or who == 'owner', 'only_the_owner')\n    if who == 'owner':\n        need(words, 'only_the_owner')\n")],
}
for name, pairs in TODO.items():
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:120])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
    print(name, len(pairs))
