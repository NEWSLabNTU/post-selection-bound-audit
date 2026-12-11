"""CL968 supplement 05: scan scripts before sending for (a) the ssh_log.py DENY regex (copied from ssh_log.py, a921bbcc)
and (b) destructive commands (rm, rmdir, unlink, truncate, shred, mv as a command word).
usage: python -I -B scan_deny_s05.py <file>...   Prints per file the hits with line numbers (text cut to 80 chars).
Replaces an inline check run once at 19:01 (rule: every check is a script); same patterns.
"""
import re, sys

deny = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b')
destr = re.compile(r'(^|[\s;|&(])(rm|rmdir|unlink|truncate|shred|mv)\s')
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    dh = [(t.count('\n', 0, m.start()) + 1, m.group(0)) for m in deny.finditer(t)]
    xh = [(i + 1, l[:80]) for i, l in enumerate(t.splitlines()) if destr.search(l)]
    print('%s: deny hits %d %s; destructive-command hits %d %s' % (f.replace('\\', '/').rsplit('/', 1)[-1], len(dh), dh, len(xh), xh))
