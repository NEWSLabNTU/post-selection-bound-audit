"""CL436 supplement 10: create the four delivery files at the task root, each exclusively; never overwrites.

Values that would otherwise be copied by hand (release identity, digests, script tables, diffs, the scan) are read from
the files themselves.
"""
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
REC = S / 'records'
AMD = 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md'
AMD_SHA = '322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c'
OUT = {k: R / k for k in (AMD, 'CODE_SHA256SUMS_CL436_dev32.txt', 'FREEZE_CANDIDATE_CL436_dev32.md',
                          'REPORT_CL436_SUPPLEMENT_10.md')}
FENCE = '~~~~~~'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def read(p):
    return p.read_text(encoding='utf-8', errors='replace')


def fill(text, values):
    for k, v in values.items():
        need(text.count('{{%s}}' % k) == 1, 'placeholder ' + k)
        text = text.replace('{{%s}}' % k, v)
    need('{{' not in text, 'placeholder left over')
    return text


def block(title, body, kind='text'):
    need(FENCE not in body, 'fence inside ' + title)
    return '\n## %s\n\n%s%s\n%s\n%s\n' % (title, FENCE, kind, body.rstrip('\n'), FENCE)


def part(text, start, end):
    m = re.search(re.escape(start) + r'.*?(?=' + re.escape(end) + r')', text, re.S)
    need(m is not None, 'section ' + start)
    return m.group(0)


need(not any(p.exists() for p in OUT.values()), 'an output exists')
amendment = (S / 'src' / AMD).read_bytes()
need(sha(amendment) == AMD_SHA, 'amendment digest')
need((S / 'stage/dev32/governing/projection_sign' / AMD).read_bytes() == amendment, 'packaged amendment differs')

sums = ('# CL436 per-file SHA-256 (freeze candidate dev32.tar, supplement 10; not frozen; supersedes CODE_SHA256SUMS.txt of '
        'dev29). Deploy tar and its members (paths inside the tar):\n' + read(S / 'stage/dev32.tar.sha256')).encode('utf-8')

spec = importlib.util.spec_from_file_location('projection_bindings', str(S / 'stage/dev32/womdr/projection_bindings.py'))
PB = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PB)
identity = json.dumps(PB.release_identity(), indent=1, sort_keys=True, ensure_ascii=False)

candidate = fill(read(S / 'report/FREEZE_CANDIDATE_BODY_dev32_r2.md'),
                 {'SUMS_SHA': sha(sums), 'RELEASE_IDENTITY': identity}).encode('utf-8')
report = fill(read(S / 'report/REPORT_BODY_10_r2.md'), {'SUMS_SHA': sha(sums), 'CANDIDATE_SHA': sha(candidate)})

summary = read(REC / 'S25_summary.txt')
fetched = read(REC / 'F01_fetch_r32.txt')
runner = part(summary, '## A runner records', '## B remote scripts').rstrip('\n')
for name in ('S25_summary.txt', 'S26_real_paths.txt', 'S30_body_r2.txt', 'S32_scan_10_final.txt'):
    t = read(REC / name)
    a = re.search(r'^script (\S+) sha256 before (\w+)', t, re.M)
    b = re.findall(r'^script sha256 after (\w+)', t, re.M)
    rc = re.findall(r'^===== end rc (\d+) (.*)$', t, re.M)
    runner += '\n%s | %s | %s | %s | rc %s | %s' % (name, a.group(1), a.group(2),
                                                   'same after' if b[-1] == a.group(2) else 'DIFFERENT after', rc[-1][0], rc[-1][1])
    need(b[-1] == a.group(2) and rc[-1][0] == '0', name)
me = pathlib.Path(__file__).resolve()
runner += '\nS33_assemble_10.txt | %s | %s | (this script; its record is written by the runner)' % (me.name, sha(me.read_bytes()))
scripts = '\n\n'.join([runner, part(summary, '## B remote scripts', '## C step outputs').rstrip('\n'),
                       '## C test scripts on 241 after the runs\n' +
                       part(fetched, 'test scripts on 241 after the runs', '71e3adef').rstrip('\n')])
report += block('附一：脚本与运行前后 SHA（取自 `records\\S25_summary.txt`、`records\\F01_fetch_r32.txt`）', scripts)
report += block('附二：两份构建脚本的 diff（10C 第 1 条，`records\\D01_build_dev32_vs_r2.diff`）',
                read(REC / 'D01_build_dev32_vs_r2.diff'), 'diff')
report += block('附三：核对脚本的 diff（`records\\D02_t_check_vs_r2.diff`）', read(REC / 'D02_t_check_vs_r2.diff'), 'diff')
report += block('附四：dev31 对 dev30（10A，`stage\\dev31_vs_dev30.diff`）', read(S / 'stage/dev31_vs_dev30.diff'), 'diff')
report += block('附五：dev32 对 dev31（10B，`stage\\dev32_vs_dev31.diff`）', read(S / 'stage/dev32_vs_dev31.diff'), 'diff')
report += block('附六：扫描原始输出（`records\\S32_scan_10_final.txt`）', read(REC / 'S32_scan_10_final.txt'))

data = {AMD: amendment, 'CODE_SHA256SUMS_CL436_dev32.txt': sums, 'FREEZE_CANDIDATE_CL436_dev32.md': candidate,
        'REPORT_CL436_SUPPLEMENT_10.md': report.encode('utf-8')}
for name, b in data.items():
    with open(str(OUT[name]), 'xb') as f:
        f.write(b)
for name in data:
    got = OUT[name].read_bytes()
    need(got == data[name], 'written bytes differ: ' + name)
    print(sha(got), len(got), name)
