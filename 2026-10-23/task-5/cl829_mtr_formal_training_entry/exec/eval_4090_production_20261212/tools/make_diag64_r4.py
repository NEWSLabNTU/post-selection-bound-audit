"""run_diag64_r4.sh from run_diag64_r3.sh: the embedded judge is the registered judge_float64_r2.py again, and the folder is diag_64b.
r3 stopped at its own digest check (record prod_diag64_01): renaming the program r2 -> r3 over the whole launcher also changed the judge's
docstring.  Refuses unless that one word is the only difference.  usage: python -B tools/make_diag64_r4.py"""
import difflib
import hashlib
from pathlib import Path

H = Path(__file__).resolve().parent.parent
src = (H / 'remote/run_diag64_r3.sh').read_bytes()
assert hashlib.sha256(src).hexdigest() == 'dc2a958ca044a2e961dfa0b8a174ddef8638ed3cdb5306947d6f5e95ce01a26f'
text = src.decode('utf-8')
judge = (H / 'tools/judge_float64_r2.py').read_bytes()
assert hashlib.sha256(judge).hexdigest() == '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f'
judge = judge.decode('utf-8')
head, rest = text.split("cat > judge_float64_r2.py <<'EOF_1'\n")
inside, tail = rest.split('EOF_1\n', 1)
changed = [x for x in difflib.ndiff(judge.splitlines(), inside.splitlines()) if x[0] in '+-']
for x in changed:
    print('DIFF', x[:140])
assert len(changed) == 2 and inside.replace('diag_float64_r3.py', 'diag_float64_r2.py') == judge
out = head + "cat > judge_float64_r2.py <<'EOF_1'\n" + judge + 'EOF_1\n' + tail
for a, b in (('mkdir $P/diag_64\n', 'mkdir $P/diag_64b\n'), ('cd $P/diag_64\n', 'cd $P/diag_64b\n')):
    assert out.count(a) == 1
    out = out.replace(a, b)
(H / 'remote/run_diag64_r4.sh').open('xb').write(out.encode('utf-8'))
(H / 'remote/read_diag64.sh').open('xb').write(b'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader\ndate -Is\ncat /home/thsxw/mtr_eval_118_20261212/prod_r1/diag_64b/RUN.log\n')
for n in ('remote/run_diag64_r4.sh', 'remote/read_diag64.sh'):
    print(hashlib.sha256((H / n).read_bytes()).hexdigest(), n)
