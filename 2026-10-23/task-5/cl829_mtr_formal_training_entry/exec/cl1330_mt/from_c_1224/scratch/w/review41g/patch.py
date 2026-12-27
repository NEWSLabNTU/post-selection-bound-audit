"""My proposed repair, in my own copy only."""
from pathlib import Path
p = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/review41g/fix/code/seed41.py')
t = p.read_text('utf-8')
for a, b in ((
"        pins = [got[arm]] if arm in got else logged.get(arm, [h])\n",
"        pins = logged.get(arm, []) + [got[arm]] if arm in got else logged.get(arm, [h])\n"), (
"    changed = sorted(changed + [arm for arm in got if arm not in seen])\n",
"    got.update({arm: logged[arm][-1] for arm in ('F', 'C') if arm in logged and arm not in got and arm not in seen})\n    changed = sorted(changed + [arm for arm in got if arm not in seen])\n")):
    assert t.count(a) == 1
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
