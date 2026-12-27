"""Turns claims31.tsv into claims30.tsv's format with the second version's names, then prints the claim lines.
Uses claims30.py unchanged. Usage: claims31.py"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = [l for l in (HERE / 'claims30.tsv').read_text('utf-8').splitlines() if l.strip()]
swap = [('F:fields30.py', 'F:fields31.py'), ('F:staged_r2.py', 'F:staged_r3.py'), ('F:mtr_sink30.py', 'F:mtr_sink31.py'),
        ('F:check_statistics30.py', 'F:check_statistics31.py'), ('F:records/PLAN_DIGEST.txt\tACCEPTANCE_PLAN.md', 'F:records/PLAN_DIGEST_r2.txt\tACCEPTANCE_PLAN_r2.md'),
        ('F:ACCEPTANCE_PLAN.md', 'F:ACCEPTANCE_PLAN_r2.md')] + [
        ('F:records/%s.txt' % k, 'F:records/r2/%s.txt' % k) for k in ('jointA', 'jointB', 'cases', 'collect', 'code')]
out = []
for l in rows:
    for a, b in swap:
        l = l.replace(a, b)
    if l.startswith('C43\t'):
        l = l.split('\t')[0] + '\tline\t' + l.split('\t')[2] + '\tfor each loss an error radius given by a bound derived from the registered scoring code'
    out.append(l)
out += (HERE / 'claims31_more.tsv').read_text('utf-8').splitlines()
(HERE / 'claims31.tsv').write_text('\n'.join(out) + '\n', 'utf-8', newline='\n')
sys.exit(subprocess.run([sys.executable, '-B', str(HERE / 'claims30.py'), str(HERE / 'claims31.tsv')]).returncode)
