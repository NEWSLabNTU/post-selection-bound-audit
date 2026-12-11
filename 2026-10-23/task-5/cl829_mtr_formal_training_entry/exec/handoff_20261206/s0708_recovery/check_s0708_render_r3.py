"""Local checks of one rendered seed-07/08 recovery folder (r3, 2026-12-07 21:1x: r1/r2 gave the bash found by Python a drive path it cannot open; r3 runs bash -n on the bare file name inside the folder). Reads only.

usage: python -B check_s0708_render.py FOLDER
  1 prepare_<tag>.py and run_seeds_<tag>.py compile.
  2 run_seeds_<tag>.py differs from recovery16/run_three_seeds_nas.py (1945c760) only in the PACKAGE, WORK, seed-order
    and completed_seeds lines (unified diff printed).
  3 stage_<tag>.sh passes bash -n, and the two files embedded in it decode to the exact bytes in the folder.
  4 if launch_verify_<tag>.sh exists: bash -n.
Prints CHECK <n> PASS|FAIL lines and RESULT.
"""
import base64
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / 'recovery16' / 'run_three_seeds_nas.py'


def main():
    folder = Path(sys.argv[1]).resolve()
    tag = folder.name
    prepare, driver, stage = folder / ('prepare_%s.py' % tag), folder / ('run_seeds_%s.py' % tag), folder / ('stage_%s.sh' % tag)
    ok = []
    try:
        compile(prepare.read_text(encoding='utf-8'), prepare.name, 'exec')
        compile(driver.read_text(encoding='utf-8'), driver.name, 'exec')
        ok.append(True)
    except SyntaxError as exc:
        print('compile error', exc)
        ok.append(False)
    print('CHECK 1 compile', 'PASS' if ok[-1] else 'FAIL')
    diff = list(difflib.unified_diff(ORIGINAL.read_text(encoding='utf-8').splitlines(), driver.read_text(encoding='utf-8').splitlines(),
                                     'run_three_seeds_nas.py', driver.name, lineterm='', n=0))
    print('\n'.join(diff))
    changed = [l for l in diff if l[:1] in '+-' and not l.startswith(('+++', '---'))]
    allowed = re.compile(r"^[+-](PACKAGE = ROOT / |WORK = ROOT / |    if \[job\['seed'\] for job in jobs\] != |    save\(WORK / 'serial_exit.json', \{'observed_utc': utc\(\), 'exit_code': 0, 'completed_seeds': )")
    ok.append(len(changed) == 8 and all(allowed.match(l) for l in changed))
    print('CHECK 2 driver diff only in the four bound lines', 'PASS' if ok[-1] else 'FAIL')
    syntax = subprocess.run(['bash', '-n', stage.name], cwd=str(folder)).returncode == 0
    text = stage.read_text(encoding='utf-8')
    m = re.search(r'^files=(\{.*\})$', text, re.M)
    embedded = json.loads(m.group(1)) if m else {}
    same = sorted(embedded) == sorted([prepare.name, driver.name]) and all(
        base64.b64decode(embedded[n]['base64']) == (folder / n).read_bytes() for n in embedded)
    ok.append(syntax and same)
    print('CHECK 3 stage syntax and embedded bytes', 'PASS' if ok[-1] else 'FAIL', 'syntax=%s same=%s' % (syntax, same))
    launch = folder / ('launch_verify_%s.sh' % tag)
    if launch.exists():
        ok.append(subprocess.run(['bash', '-n', launch.name], cwd=str(folder)).returncode == 0)
        print('CHECK 4 launch syntax', 'PASS' if ok[-1] else 'FAIL')
    print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))


if __name__ == '__main__':
    main()
