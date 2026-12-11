"""Write ERRATA_CL308_ADDENDUM_01.md from real files (CL308 wave-2 supplement 01, decision 1).

Comparisons, all fixed before the run; any difference -> exit 1 and nothing is written:
  1. the pushed blob SHA256SUMS_push58.txt (commit named by PUSH58_DONE.md) == the staging file the gate record cites;
  2. line 6 of that blob names cl308_womd_noise_controls_presealing/wave2_plan/WAVE2_RUN_PLAN.md;
  3. its digest == sha256 of the pushed plan blob;
  4. its digest == sha256 of the local plan;
  5. the errata file still starts with the digest the supplement names (ab66dfbd).
"""
import datetime
import hashlib
import pathlib
import re
import subprocess
import sys

T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
D = T5 / 'cl308_womd_noise_controls_presealing'
REC = D / 'wave2' / 'records'
REPO = T5 / 'cl141_timestamp_repo' / 'repo'
SUMS = 'push58_2026-11-22/SHA256SUMS_push58.txt'
PLAN = 'cl308_womd_noise_controls_presealing/wave2_plan/WAVE2_RUN_PLAN.md'


def h(b):
    return hashlib.sha256(b).hexdigest()


def blob(commit, path):
    return subprocess.run(['git', '-C', str(REPO), 'cat-file', 'blob', '%s:%s' % (commit, path)],
                          stdout=subprocess.PIPE, check=True).stdout


done = (T5 / 'cl477_cl308_wave2' / 'PUSH58_DONE.md').read_bytes()
commit = re.findall(r'(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])', done.decode('utf-8'))[0]
pushed = blob(commit, SUMS)
staged = (T5 / 'cl479_push58' / 'staging' / SUMS).read_bytes()
line = pushed.decode('utf-8').split('\n')[5]
digest, path = line.split('  ', 1)
plan_blob = h(blob(commit, 'push58_2026-11-22/' + PLAN))
plan_local = h((D / 'wave2_plan' / 'WAVE2_RUN_PLAN.md').read_bytes())
errata = h((REC / 'ERRATA_CL308_RECORDS_2026-11-22.md').read_bytes())
checks = [('1 pushed sums blob == staging file', pushed == staged),
          ('2 line 6 names the plan', path == PLAN),
          ('3 line 6 digest == pushed plan blob', digest == plan_blob),
          ('4 line 6 digest == local plan', digest == plan_local),
          ('5 errata digest prefix as named by the supplement', errata.startswith('ab66dfbd'))]
for name, ok in checks:
    print('PASS' if ok else 'DIFFERENT', name)
print('commit', commit)
print('line 6', line)
if not all(ok for _, ok in checks):
    print('STOP: nothing written')
    sys.exit(1)

dev = (REC / 'DEVIATION_WAVE2.md').read_bytes()
wrong = re.findall(r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])', dev.decode('utf-8').split('\n')[5])[0]
now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
body = '''# CL308 勘误补充 01：计划的正确摘要已在第 58 次推送里公开

写于 %(now)s（+08:00，由脚本读时钟写入）。依据 `cl492_cl308_errata\\PROMPT_CL308_W2_SUPPLEMENT_01.md`（`%(supp)s`）决定 1。

本文件补在 `ERRATA_CL308_RECORDS_2026-11-22.md`（`%(errata)s`）第 1 节之后，**不取代、不修改**该文件，也不改任何已交付文件。偏离记录不重出、不重新绑定。

计划 `wave2_plan\\WAVE2_RUN_PLAN.md` 本身已在第 58 次推送里以正确摘要公开：提交 `%(commit)s`，文件 `%(sums)s`（`%(sums_sha)s`）第 6 行，原文：

```
%(line)s
```

偏离记录 `DEVIATION_WAVE2.md`（`%(dev)s`）第 6 行误写的值：

```
%(wrong)s
```

以上摘要、提交号与该行原文都由 `wave2\\launcher\\make_addendum_01.py`（`%(me)s`）从真实文件读出或计算，没有手抄。

**核对范围（5 项，全部相同）：**

1. 提交里的摘要清单与 `cl479_push58\\staging\\` 里的同名文件逐字节相同。
2. 第 6 行指的是本计划。
3. 该行摘要等于提交里计划文件的摘要。
4. 该行摘要等于本机计划文件的摘要。
5. 勘误文件的摘要以补充 01 所写的 `ab66dfbd` 开头。

**没有核的：** 远端仓库（没有 fetch，只读本机提交对象）；该清单的其余各行。

原始输出：`wave2\\records\\ADDENDUM_01_CHECK_OUTPUT.txt`。
''' % dict(now=now, errata=errata, commit=commit, sums=SUMS, sums_sha=h(pushed), line=line, wrong=wrong, dev=h(dev),
           supp=h((T5 / 'cl492_cl308_errata' / 'PROMPT_CL308_W2_SUPPLEMENT_01.md').read_bytes()),
           me=h(pathlib.Path(__file__).read_bytes()))
with open(REC / 'ERRATA_CL308_ADDENDUM_01.md', 'xb') as f:
    f.write(body.encode('utf-8'))
print('written', h(body.encode('utf-8')))
