"""Run one test program of the folder (or a cut copy of mine) with altered copies of programs preloaded.
Usage: alt.py <alteration> <test program> <args ...>. The altered text is written to my folder as altered/<alteration>/<module>.py
and executed under the original file name, so that relative paths and self-digests are those of the original."""
import sys, types
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5'); F = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
ME = Path(__file__).resolve().parent
which, test = sys.argv[1], sys.argv[2]
sys.path[:0] = [str(F)]
from alterations import ALT
for module, changes in ALT[which]:
    text = (F / (module + '.py')).read_text(encoding='utf8')
    for old, new in changes:
        assert text.count(old) == 1, (module, old, text.count(old))
        text = text.replace(old, new)
    keep = ME / 'altered' / which
    keep.mkdir(parents=True, exist_ok=True)
    (keep / (module + '.py')).write_text(text, encoding='utf8')
    m = types.ModuleType(module)
    m.__file__ = str(F / (module + '.py'))
    sys.modules[module] = m
    exec(compile(text, m.__file__, 'exec'), m.__dict__)
path = Path(test) if Path(test).is_absolute() else F / test
sys.argv = [str(path), *sys.argv[3:]]
import runpy
runpy.run_path(str(path), run_name='__main__')
