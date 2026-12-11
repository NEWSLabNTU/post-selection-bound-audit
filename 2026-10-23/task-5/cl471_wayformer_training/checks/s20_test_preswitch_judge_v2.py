"""CL580 section 3: test judge v2 on saved and constructed records.  Expectations fixed here before the run.
  a  records/s19_preswitch_look_142_1.txt (taken at 12:12): rc 1, and the only difference is the freshness item;
  b  records/s20_preswitch_look_142_1.txt (a new read-only look, taken just before this test): rc 0;
  c  b's lines plus one line "PRESENT directory thsxw 700 /tmp3/thsxw_wf/formal_tmp" (written to records/s20_judge_tests/dup.txt):
     rc 1, with differences on that path's single-line item and on "no PRESENT line at all", and no other.
Prints one line per case and JUDGE_V2_TEST cases=3 differences=K."""
import pathlib
import re
import subprocess
import sys

H = pathlib.Path(__file__).resolve().parent.parent
J = H / 'checks/s20_preswitch_judge_v2.py'
out = H / 'records/s20_judge_tests'
out.mkdir()
fresh = (H / 'records/s20_preswitch_look_142_1.txt').read_text(encoding='utf-8')
dup = out / 'dup.txt'
with open(dup, 'x', encoding='utf-8', newline='\n') as f:
    f.write(fresh.rstrip('\n') + '\nPRESENT directory thsxw 700 /tmp3/thsxw_wf/formal_tmp\n')
bad = []


def judge(path):
    p = subprocess.run([sys.executable, '-B', str(J), str(path)], stdout=subprocess.PIPE)
    text = p.stdout.decode('utf-8', 'replace')
    return p.returncode, sorted(re.findall(r'^DIFF (.*?) \| observed', text, re.M)), text


for name, path, rc_want, diffs_want in (
        ('a stale 12:12 record', H / 'records/s19_preswitch_look_142_1.txt', 1, ['one NOW line, at most 15 minutes old and not in the future']),
        ('b fresh look', H / 'records/s20_preswitch_look_142_1.txt', 0, []),
        ('c duplicate with PRESENT', dup, 1, sorted(['absent, exactly one line: /tmp3/thsxw_wf/formal_tmp', 'no PRESENT line at all']))):
    rc, diffs, text = judge(path)
    with open(out / (name.split()[0] + '.judge.txt'), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    ok = rc == rc_want and diffs == diffs_want
    print('%s %s rc=%d diffs=%s' % ('OK  ' if ok else 'DIFF', name, rc, diffs))
    if not ok:
        bad.append(name)
print('JUDGE_V2_TEST cases=3 differences=%d %s' % (len(bad), bad))
raise SystemExit(1 if bad else 0)
