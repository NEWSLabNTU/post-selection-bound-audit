"""Build checks/s20_verify_final_tables_v2.py from v1 (reason: checks/s20_verify_final_tables_v2.reason.txt).  One matcher changes."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
src, dst = 'checks/s20_verify_final_tables_v1.py', 'checks/s20_verify_final_tables_v2.py'
t = (H / src).read_text(encoding='utf-8')
before = t
old = ("        for mark in UNCHECKED:\n"
       "            if mark in line:\n"
       "                diff(where, 'mark of an unchecked item: %s' % mark)\n")
new = ("        for mark in UNCHECKED:\n"
       "            if re.search('(?<!等)' + mark, line):  # v2: 等待核对 / 等待与 are ordinary words, not the mark\n"
       "                diff(where, 'mark of an unchecked item: %s' % mark)\n")
assert t.count(old) == 1
t = t.replace(old, new)
compile(t, dst, 'exec')
with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
with open(H / 'records/s20_verify_final_tables_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(before.splitlines(), t.splitlines(), src, dst, lineterm='', n=0)) + '\n')
print('GENERATED %s %s' % (hashlib.sha256(t.encode('utf-8')).hexdigest(), dst))
