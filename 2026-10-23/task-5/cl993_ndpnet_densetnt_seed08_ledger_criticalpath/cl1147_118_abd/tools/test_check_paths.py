"""Must-fail cases of check_paths.py: one line added to a copy of the code folder per case. Usage: python -B test_check_paths.py <work folder, new>"""
import shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; W = Path(sys.argv[1]); W.mkdir(); bad = 0
CASES = [('none', 'job.sh', '', 0), ('bash redirect to another folder', 'job.sh', 'echo x > /home/thsxw/other/file\n', 1), ('bash redirect through another variable', 'job.sh', 'echo x >> "$Z/job.log"\n', 1),
         ('mkdir elsewhere', 'waiter.sh', 'mkdir -p /home/thsxw/dense_n1zero118_20261213/new\n', 1), ('rm in the write folder', 'job.sh', 'rm -r "$J/runs"\n', 1), ('signal', 'waiter.sh', 'kill "$p1"\n', 1),
         ('J reassigned', 'waiter.sh', 'J=/home/thsxw\n', 1), ('output elsewhere', 'job.sh', 'one x 10 a --output "$Z/runs/x"\n', 1),
         ('python write', 'summary.py', "Path('/home/thsxw/x').write_text('x')\n", 1), ('python open for writing', 'dryrun_abd.py', "open('/home/thsxw/x', 'w').write('x')\n", 1), ('sqlite opened writable', 'compare_repeat.py', "sqlite3.connect('/home/thsxw/x')\n", 1),
         ('new python file', 'extra.py', 'x = 1\n', 1)]
for i, (name, f, line, want) in enumerate(CASES):
    d = W / str(i); shutil.copytree(H / 'code', d, ignore=shutil.ignore_patterns('expected.json'))
    with (d / f).open('ab') as g: g.write(line.encode())
    r = subprocess.run([sys.executable, '-B', str(H / 'tools/check_paths.py'), str(d)], capture_output=True, text=True); ok = r.returncode == want; bad += not ok
    print('PASS' if ok else 'FAIL', name, '| exit', r.returncode, 'expected', want, '|', [x for x in r.stdout.splitlines() if x.startswith('WRITE_')][:2])
print('RESULT', 'PASS' if not bad else 'FAIL'); sys.exit(bool(bad))
