"""test_release.py after the reviews: a real label kind is attached with a check of its form; the period is asked until the first label is
opened, so 'no time given' is refused while nothing was opened (before, None meant 'do not ask').
Usage: edit_test5.py <test_release.py>"""
import sys
from pathlib import Path
p = Path(sys.argv[1])
t = p.read_text('utf-8')
for a, b in (("r.ATTACHED['womd'] = True\n",
              "seen = []\nr.ATTACHED['womd'] = lambda entry, seeds: seen.append((entry, tuple(seeds)))\n"),
             ("ask(real), 'accepted')\nr.ATTACHED.clear()\n",
              "ask(real), 'accepted')\ncheck('the check of the form got the entry and the three seeds', seen, [(dict(kind='womd'), r.SEEDS)])\n\n\n"
              "def refuses(entry, seeds):\n    r.need(False, 'its_own_word')\n\n\nr.ATTACHED['womd'] = refuses\n"
              "check('a form that is not right ends the check', ask(real), 'its_own_word')\nr.ATTACHED.clear()\n"),
             ("['not_valid_now', 'accepted', 'accepted', 'not_valid_now', 'accepted', 'not_valid_now'])", "['not_valid_now', 'accepted', 'accepted', 'not_valid_now', 'not_valid_now', 'not_valid_now'])"),
             ("last ns, one after, not asked, text'", "last ns, one after, none given, text'")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
