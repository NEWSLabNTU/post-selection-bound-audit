"""CL v0.83.1: the three directories this task must not change, each against its bound record:
  cl75_driver_v4  -- the full SHA snapshot taken at the start of the CL v0.83 session (138 files, the CL v0.84 erratum
                     ad8b49f5... among them) -> identical;
  cl83_driver_v4_1 -- every file in STAGE_A_REPORT_v4_1.md §4 plus the report (d23c8e2f), prompt and note; no other
                      file except empty *.stderr.txt;
  cl81_c2_resume  -- every file of CL81_REPORT.md §2 P2; no other file except empty *.stderr.txt.
argv: <path of the CL v0.83 start snapshot (sha256sum format)>"""
import hashlib
import json
import re
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
EMPTY = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def snap(root):
    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(root.rglob('*')) if p.is_file()}


def table(text, start, end):
    sec = text[text.index(start):text.index(end)]
    return {p.replace('\\', '/'): s for p, s in re.findall(r'^\| `([^`]+)`[^|]*\| `([0-9a-f]{64})` \|', sec, re.M)}


def compare(root, want):
    now = snap(root)
    empty = {k for k, v in now.items() if k.endswith('.stderr.txt') and v == EMPTY}
    return {'files_now': len(now), 'listed': len(want), 'mismatch': sorted(k for k in want if now.get(k) != want[k]),
            'unlisted_other_than_empty_stderr': sorted(set(now) - set(want) - empty), 'pycache': [k for k in now if '__pycache__' in k]}


def main(argv):
    out = {}
    old = {}
    for line in Path(argv[1]).read_text().splitlines():
        h, p = line.split(' *', 1)
        old[p.strip()[len('cl75_driver_v4/'):]] = h
    now = snap(T5 / 'cl75_driver_v4')
    out['cl75_driver_v4'] = {'files_now': len(now), 'files_in_cl83_start_snapshot': len(old), 'identical': now == old,
                             'erratum_sha256': now.get('ERRATUM_SERIAL_RUN_REPORT_v4_r1.md'),
                             'erratum_is_known': now.get('ERRATUM_SERIAL_RUN_REPORT_v4_r1.md') == 'ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016',
                             'pycache': [k for k in now if '__pycache__' in k]}
    d41 = T5 / 'cl83_driver_v4_1'
    want = table((d41 / 'STAGE_A_REPORT_v4_1.md').read_text(encoding='utf-8'), '## 4. ', '## 5. C-2')
    want.update({'STAGE_A_REPORT_v4_1.md': 'd23c8e2fcf2817efce3e986137557d8ae597d9bd0b212ef5bd243441628abd70',
                 'PROMPT_CL_v0_83_driver_v4_1_local.md': 'de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152',
                 'APPROVAL_NOTE_CL_v0_83.md': '6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8'})
    out['cl83_driver_v4_1'] = compare(d41, want)
    out['cl81_c2_resume'] = compare(T5 / 'cl81_c2_resume', table((T5 / 'cl81_local_prep/CL81_REPORT.md').read_text(encoding='utf-8'), '### P2', '### P3'))
    # v0.83.2: cl83_1_c2_tools against the full snapshot taken at the start of CL v0.83.2 (argv[2]), and its REPORT §3
    old1 = {}
    for line in Path(argv[2]).read_text().splitlines():
        h, p = line.split(' *', 1)
        old1[p.strip()[len('cl83_1_c2_tools/'):]] = h
    d1 = T5 / 'cl83_1_c2_tools'
    now1 = snap(d1)
    rep1 = table((d1 / 'REPORT.md').read_text(encoding='utf-8'), '## 3. ', '## 4. ')
    rep1 = {k.split('（')[0]: v for k, v in rep1.items()}
    out['cl83_1_c2_tools'] = {'files_now': len(now1), 'files_in_v0832_start_snapshot': len(old1), 'identical_to_snapshot': now1 == old1,
                              'report_sha256': now1.get('REPORT.md'), 'report_is_29e6b165': now1.get('REPORT.md') == '29e6b165bbf28a46a2fc765dc659ccf235476c541bfcfccbe2f85279ea472f2f',
                              'report_section3_rows': len(rep1), 'report_section3_mismatch': sorted(k for k in rep1 if now1.get(k) != rep1[k]),
                              'pycache': [k for k in now1 if '__pycache__' in k]}
    out['ok'] = (out['cl75_driver_v4']['identical'] and out['cl75_driver_v4']['erratum_is_known']
                 and all(not out[k]['mismatch'] and not out[k]['unlisted_other_than_empty_stderr'] and not out[k]['pycache']
                         for k in ('cl83_driver_v4_1', 'cl81_c2_resume'))
                 and out['cl83_1_c2_tools']['identical_to_snapshot'] and out['cl83_1_c2_tools']['report_is_29e6b165']
                 and not out['cl83_1_c2_tools']['report_section3_mismatch'] and not out['cl83_1_c2_tools']['pycache'])
    print(json.dumps(out, indent=1))
    return 0 if out['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
