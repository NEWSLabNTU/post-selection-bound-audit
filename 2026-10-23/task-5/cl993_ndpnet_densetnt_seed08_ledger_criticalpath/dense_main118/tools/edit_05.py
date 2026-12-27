"""Own test harness: the job's output goes to a file that a case can read while the job runs; case 18 raises the free space after the LOW_SPACE line is there, not after 8 seconds."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'test_main_job.py'; t = p.read_text(encoding='utf-8')
for a, b in (("env=e, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)", "env=e, stdout=(C / 'now.txt').open('wb'), stderr=subprocess.STDOUT)"), ("o = p.communicate(timeout=900)[0].decode('utf-8', 'replace'); (C", "p.wait(timeout=900); o = (C / 'now.txt').read_bytes().decode('utf-8', 'replace'); (C"),
             ("until(lambda d: len(ent(d)) == 3, stop=False)(c); time.sleep(8); seen", "until(lambda d: b' LOW_SPACE 29999999999 before 20261008_s09' in (d / 'now.txt').read_bytes(), stop=False)(c); time.sleep(3); seen")):
    assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
p.write_bytes(t.encode())
