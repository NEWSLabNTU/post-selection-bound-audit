"""Rebuild the readiness report from READINESS_template.md with the digests bound the way the gate needs.
Usage: python -B fix_bind_01.py   (writes ../READINESS_DENSE_NOISE_118_20261213.md)
Weights exist only on 118, so the table carries 12 digits and names the record line that holds the full digest."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent
CP = H.parent
P = 'T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\'
t = (H / 'READINESS_template.md').read_text(encoding='utf-8')


def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)


def sha(p):
    return hashlib.sha256((CP / p).read_bytes()).hexdigest()


sub('5,858 窗约有 7 窗不过', '5,858 窗里预计约 7.5 窗不过')
sub('噪声入口 r1 [C10] |', '噪声入口 r1 [C03][C10] |')
sub('12-11 的作业脚本 [C11] |', '12-11 的作业脚本 [C04][C11] |')
for seed, full in (('20261006', '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'),
                   ('20261007', '9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156'),
                   ('20261008', '205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d')):
    sub(f'| {seed} | {full} |', f'| {seed} | {full[:12]}… |')
sub('- 三份权重都与各自的完训回执一致 [C33][C34][C18]。',
    '- 三份权重都与各自的完训回执一致 [C33][C34][C18]。64 位全文在 `n0_entry\\records\\noise_ready118_01.txt` 第 167、171、175 行 [C05][C30][C31][C32]。')
new = [f'C03 | sha | {P}dense_x118\\code\\n0_ledger.py | {sha("dense_x118/code/n0_ledger.py")}',
       f'C04 | sha | {P}dense_x118\\code\\x118_job.sh | {sha("dense_x118/code/x118_job.sh")}',
       f'C05 | sha | {P}n0_entry\\records\\noise_ready118_01.txt | {sha("n0_entry/records/noise_ready118_01.txt")}',
       f'C06 | sha | {P}n0_entry\\records\\noise_ready118_02.txt | {sha("n0_entry/records/noise_ready118_02.txt")}',
       f'C07 | sha | {P}noise118_readiness\\hours118.py | {sha("noise118_readiness/hours118.py")}']
sub('\nC10 | line |', '\n' + '\n'.join(new) + '\nC10 | line |')
sub('同一个脚本先把 133 的旧结果逐字节重算了出来 [C44]', '同一个脚本先把 133 的旧结果逐字节重算了出来 [C07][C44]')
sub('共有的 2 窗、三臂 802 行全部逐位相同 [C65]', '共有的 2 窗、三臂 802 行全部逐位相同 [C06][C65]')
out = CP / 'READINESS_DENSE_NOISE_118_20261213.md'
out.write_bytes(t.encode('utf-8'))
print('WROTE', out.name, len(t))
