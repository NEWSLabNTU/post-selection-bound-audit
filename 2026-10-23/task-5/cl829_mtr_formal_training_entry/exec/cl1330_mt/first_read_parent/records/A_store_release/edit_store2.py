from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'code/store41.py'
t = p.read_text('utf-8')
a = """exist (POSIX is False: rehearsal only). When put() raises, the name is free again and what was written stands beside it
as <name>.unfinished_<k>; only a killed process can leave a part under the name itself.
"""
b = """exist (POSIX is False: rehearsal only). When put() cannot finish a file, the name is free again and what was written stands
beside it as <name>.unfinished_<k>; only a killed process, or a rename that fails too, leaves a part under the name itself.
"""
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')
print('done')
