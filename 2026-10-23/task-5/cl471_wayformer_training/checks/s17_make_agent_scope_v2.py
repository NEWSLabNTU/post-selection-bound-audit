"""Build checks/s17_agent_scope_v2.py from v1 (reason: checks/s17_agent_scope_v2.reason.txt)."""
import difflib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
old = (H / 'checks/s17_agent_scope_v1.py').read_bytes().decode('utf-8').replace('\r\n', '\n')
a = "            t = c if isinstance(c, str) else ''.join(x.get('text', '') for x in c or [] if x.get('type') == 'text')\n            if '\\nFiles:\\n' in t:\n"
b = ("            t = c if isinstance(c, str) else ''.join(x.get('text', '') for x in c or [] if x.get('type') == 'text')\n"
     "            t = re.sub(r'(?m)^  ', '', t)  # v2: the harness stores the prompt indented by two spaces\n            if '\\nFiles:\\n' in t:\n")
assert old.count(a) == 1
new = old.replace(a, b)
with open(H / 'checks/s17_agent_scope_v2.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(new)
with open(H / 'records/s17_agent_scope_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), 'v1', 'v2', lineterm='', n=0)) + '\n')
print('BUILT checks/s17_agent_scope_v2.py')
