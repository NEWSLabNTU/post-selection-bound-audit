"""Preserve the dispatch and bound source lines governing WOMD writes."""

from pathlib import Path


TASK = Path(__file__).resolve().parent.parent
DISPATCH = TASK / "DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md"
SCRIPT = TASK.parent / "cl722_mtr_trial_dispatch" / "supp06_womd_train_extra_keys_241.py"


def show(path, markers):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    print(path)
    for marker in markers:
        matches = [(number, line) for number, line in enumerate(lines, start=1)
                   if marker in line]
        if len(matches) != 1:
            raise ValueError(f"Marker {marker!r} matched {len(matches)} lines")
        number, line = matches[0]
        print(f"{number}: {line}")


show(DISPATCH, (
    "照它原样在 241 上跑",
    "写在新建的 `/home/thsxw/mtr_formal_241/`",
    "写到点名目录之外；",
    "命令记录里出现写到点名目录之外的命令",
))
show(SCRIPT, (
    "ROOT = Path(",
    "Path.cwd() != ROOT",
    "out = ROOT / 'training_identity_disclosure'",
    "out.mkdir(",
    "target = out /",
    "with target.open(",
    "with (out / 'summary.json').open(",
))
