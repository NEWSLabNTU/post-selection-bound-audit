"""Third look: the state is written as soon as the stage is over and after every finish(), and tried again while the process waits; a hand-over
that is there ends the process; the rehearsal compares what each hold allows. Usage: edit20.py <folder with code/ and rehearsal/>"""
import os, sys
from pathlib import Path
R = Path(sys.argv[1])


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)


change('code/seed41.py',
       ("STATE_<seed>_<k>.json is written before a person is asked about open records and before every acceptance, HANDED_<seed>.json last. If\n",
        "STATE_<seed>_<k>.json is written when the stage is over, after every finish() and before every acceptance, HANDED_<seed>.json last. If\n"),
       ("        self.notes = 0\n", "        self.notes, self.owed = 0, None\n"),
       ("        self.notes += 1\n", "        self.notes, self.owed = self.notes + 1, None\n"),
       ("        except OSError:                                  # no room: the process still has it all\n            pass\n",
        "        except OSError:                                  # no room: wait() tries it again beside HOLD\n            self.owed = out\n"),
       ("            if not kept and time.time() - tried > 60:    # a full disk must not end the wait, nor fill with parts of this file\n                tried = time.time()\n",
        "            if (not kept or self.owed) and time.time() - tried > 60:         # a full disk must not end the wait, nor fill with parts\n                tried = time.time()\n"
        "                if self.owed:\n                    self.note(self.owed)\n"),
       ("C='sealed' if 'C' in out.receipts else 'absent')\n        tries = 0\n", "C='sealed' if 'C' in out.receipts else 'absent')\n        self.note(out)\n        tries = 0\n"),
       ("                tries += 1\n                if staged.unfinished(out) and tries >= BY_ITSELF:\n                    self.note(out)\n",
        "                tries += 1\n                self.note(out)\n                if staged.unfinished(out) and tries >= BY_ITSELF:\n"),
       ("            except OSError as e:\n                self.wait('receipt_not_written',",
        "            except OSError as e:\n                if self.r.path('HANDED', self.seed).exists():        # whole and in place, only the folder could not be synced\n                    break\n"
        "                self.wait('receipt_not_written',"))
change('rehearsal/hooks41.py',
       ("            elif name == 'refuse':\n                run = subprocess.run\n                fake = lambda *a, **k: subprocess.CompletedProcess(a[0], 1, b'F REFUSED, C accepted\\n', b'')\n",
        "            elif name in ('refuse', 'silent'):\n                run, text = subprocess.run, b'F REFUSED, C accepted\\n' if name == 'refuse' else b''\n                fake = lambda *a, text=text, **k: subprocess.CompletedProcess(a[0], 1, text, b'')\n"))
t = (R / 'rehearsal/hooks41.py').read_text('utf-8')
line, = [x for x in t.split('\n') if x.startswith('  refuse')]
change('rehearsal/hooks41.py', (line, line + '\n  silent:<n>           the same, without a word: no verdict'))
change('rehearsal/run41.py',
       ("{'seed_20261006': ['absent', 'refuse:1']}", "{'seed_20261006': ['absent', 'silent:1']}"),
       ("'CHECK*', 'ACCESS*')", "'CHECK*', 'ACCESS*', 'STATE*')"),
       ("    def until(name, seconds=60):", "    def until(name, seconds=400):                        # the label-free pass alone takes a minute on the PC"),
       ("(code, (a / 'HANDED_20261006.json').exists(), len(list(a.glob('STATE_20261006_*.json')))), (rc, False, 2))",
        "(code, (a / 'HANDED_20261006.json').exists(), len(list(a.glob('STATE_20261006_*.json')))), (rc, False, 4))"),
       ("    if not accepted:\n",
        "    may = {('records_open', None): ['finish', 'accept', 'end'], ('acceptance_refused', 1): ['check', 'accept', 'end'], ('acceptance_refused', -1): ['check', 'end'],\n"
        "           ('stage_failed', None): ['end'] if name == 'spent' else ['stage', 'end'], ('receipt_not_written', None): ['finish']}\n"
        "    asked = [J(p) for p in sorted((root / 'admin').glob('HOLD_*'))]\n"
        "    check('what each hold allows', [x['allowed'] for x in asked], [may[x['state'], x.get('rc')] for x in asked])\n"
        "    check('states of the holds without a verdict', sum(x.get('rc') == -1 for x in asked), int(name == 'expires'))\n"
        "    if not accepted:\n"))
print('ok')
