"""Emit the local r3 overlay against the accepted r2 and original release source."""
import difflib
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREP = HERE.with_name('cl875_a_prep')
R2 = HERE.with_name('cl875_a_prep_r2')
BASE = {'build_a_release.py': PREP, 'extract_a_s0.py': R2, 'a_control.py': R2}
ADDED = ('A_SERIAL_BINDING_NOTES_r3.md', 'closure_fixtures.py', 'closure_fixtures_r2.py')


if __name__ == '__main__':
    with (HERE / 'A_LOCAL_PREPARATION_r3.diff').open('x', encoding='utf-8', newline='\n') as f:
        for name in (*BASE, *ADDED):
            original = (BASE[name] / name).read_text(encoding='utf-8').splitlines(keepends=True) if name in BASE else []
            revision = (HERE / name).read_text(encoding='utf-8').splitlines(keepends=True)
            f.writelines(difflib.unified_diff(original, revision, 'a/' + name if name in BASE else '/dev/null', 'b/' + name))
    before, after = ('closure_fixtures.py', 'closure_fixtures_r2.py')
    with (HERE / 'FIXTURE_SETUP_r2.diff').open('x', encoding='utf-8', newline='\n') as f:
        f.writelines(difflib.unified_diff((HERE / before).read_text(encoding='utf-8').splitlines(keepends=True),
                                         (HERE / after).read_text(encoding='utf-8').splitlines(keepends=True),
                                         'a/' + before, 'b/' + after))
