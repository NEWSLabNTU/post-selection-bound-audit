"""Package the scoped preparation delta against the original serial draft."""
import difflib
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.with_name('cl875_a_prep')
NEW = ('extract_a_s0.py', 'a_control.py', 'a_output_review.py', 'revision_fixtures.py', 'scan_prior_codex_turn.py')


def lines(p):
    return p.read_bytes().decode('utf-8').splitlines(keepends=True)


if __name__ == '__main__':
    with (HERE / 'A_LOCAL_PREPARATION_r2.diff').open('x', encoding='utf-8', newline='\n') as f:
        f.writelines(difflib.unified_diff(lines(BASE / 'A_SERIAL_LAUNCH_DRAFT.md'),
                                          lines(HERE / 'A_SERIAL_LAUNCH_DRAFT_r2.md'),
                                          'a/A_SERIAL_LAUNCH_DRAFT.md', 'b/A_SERIAL_LAUNCH_DRAFT_r2.md'))
        for name in NEW:
            f.writelines(difflib.unified_diff([], lines(HERE / name), '/dev/null', 'b/' + name))
