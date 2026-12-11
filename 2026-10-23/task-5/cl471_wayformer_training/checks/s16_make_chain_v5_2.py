"""CL543 R2: the chain driver with only the imported watcher's file name changed (v5.1 -> v5.2), for one run of freeze_fails (25 items).
Asserts that the two files are equal once that one name is mapped back, and that the probe's bytes and the ssh command of the two watchers
are equal."""
import ast
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
old = (H / 'checks/s15_rehearse_chain_v1.py').read_bytes().decode('utf-8')
assert 'watch_v5_2' not in old
new = old.replace('watch_v5_1', 'watch_v5_2')
assert new.replace('watch_v5_2', 'watch_v5_1') == old
ast.parse(new)


def command(rel):
    text = (H / rel).read_bytes().decode('utf-8')
    for n in ast.parse(text).body:
        if isinstance(n, ast.Assign) and n.targets[0].id == 'COMMAND':
            return ast.get_source_segment(text, n)


def probe_name(rel):
    return [x.strip() for x in (H / rel).read_bytes().decode('utf-8').split('\n') if "HERE / 'watch_probe" in x]


assert command('remote/watch_v5_1.py') and command('remote/watch_v5_1.py') == command('remote/watch_v5_2.py')
assert probe_name('remote/watch_v5_1.py') == probe_name('remote/watch_v5_2.py') != []
with open(H / 'checks/s16_rehearse_chain_v2.py', 'xb') as f:
    f.write(new.encode('utf-8'))
d = list(difflib.unified_diff(old.splitlines(), new.splitlines(), 'checks/s15_rehearse_chain_v1.py', 'checks/s16_rehearse_chain_v2.py', lineterm='', n=0))
with open(H / 'records/s16_rehearse_chain_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(d) + '\n')
print('GENERATED %s checks/s16_rehearse_chain_v2.py lines_changed=%d ssh_command_equal=True probe_equal=True'
      % (hashlib.sha256(new.encode('utf-8')).hexdigest(), sum(x.startswith('+') for x in d[2:])))
