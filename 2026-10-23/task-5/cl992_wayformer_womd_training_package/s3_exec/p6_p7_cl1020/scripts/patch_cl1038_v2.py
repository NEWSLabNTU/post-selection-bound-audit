"""Second version after rehearsal 01 (kept in code/superseded/cl1038_v1):
card_step.py    times to the millisecond (rehearsal 01, c_M1: the rename at 21:33:24.x was written as 21:33:24 and so lay before the start of the segment it fell into);
                a missing preflight record is named as such instead of a FileNotFoundError.
stub.py, rehearse_cl1038.py    in control j the stand-ins show on the card 3 s after their start, as a real program does only after loading; before they showed at once."""
from pathlib import Path
D = Path(__file__).resolve().parents[1]
def patch(name, *pairs):
    f = D / name
    t = f.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, a, t.count(a))
        t = t.replace(a, b)
    f.write_bytes(t.encode())
patch('code/cl1038/card_step.py', ("isoformat(timespec='seconds')", "isoformat(timespec='milliseconds')"),
      ("        text = Path(c['preflight_console']).read_text()\n", "        need(Path(c['preflight_console']).is_file(), 'no record of the CPU preflight')\n        text = Path(c['preflight_console']).read_text()\n"))
patch('code/cl1038_rehearsal/stub.py', ("(root / 'card' / str(os.getpid())).write_text('')\nname = out.name\nhow = json.loads((root / 'how.json').read_text())\n",
                                        "name = out.name\nhow = json.loads((root / 'how.json').read_text())\ntime.sleep(how['show'])\n(root / 'card' / str(os.getpid())).write_text('')\n"))
patch('code/cl1038_rehearsal/rehearse_cl1038.py', ("poll=.5, fail=(), **special):", "poll=.5, fail=(), show=0, **special):"),
      ("        self.tag, self.r = tag, ROOT / tag\n", "        self.tag, self.r, self.show = tag, ROOT / tag, show\n"),
      ("json.dumps(dict(seconds=seconds, special", "json.dumps(dict(show=self.show, seconds=seconds, special"),
      ("s = Scene('j', ledger=3)", "s = Scene('j', ledger=3, show=3)"))
