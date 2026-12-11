"""CL800 tool: turns the NEWEND lines of one judge output into "读后登记" lines for the access log (dispatch r2 section
3 step 4): group, try, start and end time, outcome, GPU, and that the try read the real table once through the unlock.
usage: python -I -B make_after_lines.py JUDGE_OUT SSH_NUMBER > TEXT"""
import datetime
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
jo, n = sys.argv[1:3]
now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
out = []
for ln in open(jo, encoding='utf-8'):
    m = re.match(r'NEWEND (\S+) (\S+) start (\S+) end (\S+) outcome (\S+) gpu (\S+) rc (\S+)', ln.strip())
    if m:
        g, t, st, en, oc, gpu, rc = m.groups()
        out.append('- %s | CL800 读后登记 | 组 `%s` 尝试 `%s` | 开始 %s，结束 %s（241 时钟，取自 STATUS.json） | outcome `%s` | 显卡 %s | '
                   '本次尝试经解锁读真实表一次 | 轮询 ssh_log #%s\n' % (now, g, t, st, en, oc, gpu, n))
sys.stdout.write(''.join(out))
