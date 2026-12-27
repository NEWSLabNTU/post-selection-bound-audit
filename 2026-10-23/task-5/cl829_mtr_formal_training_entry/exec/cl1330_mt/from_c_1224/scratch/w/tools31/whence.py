"""Where this session's own record names a file. Usage: whence.py <transcript> <word> [...]"""
import json, re, sys
seen = set()
for line in open(sys.argv[1], encoding='utf-8'):
    for w in sys.argv[2:]:
        for m in re.finditer(r'[A-Za-z0-9_:/\\\\.\-]{0,160}' + re.escape(w), line):
            s = m.group(0).replace('\\\\', '/').replace('//', '/')
            if s not in seen:
                seen.add(s)
                print(s[-190:])
