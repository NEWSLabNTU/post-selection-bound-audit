"""Local-only CL197 binding check. No data reads, imports of experiment tools, or SSH."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BINDINGS = {
    'cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md': '2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f',
    'cl197_womd_probe_stage1/PROMPT_CL197_SUPPLEMENT_01.md': 'f8e7aa9bb879db8dfe7dd32d17232392ef29f580a34bc1cc7ba6592c9dbc669d',
    'cl194_external_view_womd_probe/WOMD_PROBE_RULES_v1_0.md': 'dd82985c4d6b8d0b0dd2333028eec9b09fd196e51b2c6f3ace4c0988ce005fb8',
    'cl196_womd_probe_stage0/REPORT_CL196_FINAL.md': 'ac6088c98c446e424002223828bf2a4bfd4da117b69b9c5c3ec44707d89cd27e',
    'cl152_seed2_oracle_descriptives/cl152_desc.py': '072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59',
    'cl172_additivity_and_cheap_estimators/cl172_analysis.py': '60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f',
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    evidence_path = HERE / 'PREFLIGHT_BINDINGS.json'
    manifest_path = HERE / 'SHA256SUMS_CL197.txt'
    if evidence_path.exists() or manifest_path.exists():
        raise SystemExit('Existing preflight outputs preserved; no overwrite.')
    rows = []
    for name, expected in BINDINGS.items():
        actual = digest(ROOT / name)
        rows.append(dict(path=name, expected=expected, actual=actual, match=actual == expected))
    if not all(row['match'] for row in rows):
        raise SystemExit('STOP: local binding mismatch')
    evidence = dict(status='STOP_AMBIGUITY_H_ACTION_DOMAIN', local_bindings=rows,
                    remote_bindings_verified=False, ssh_calls=0, truth_reads=0,
                    report='REPORT_CL197_STOP_01.md')
    with evidence_path.open('x', encoding='utf-8', newline='\n') as f:
        json.dump(evidence, f, ensure_ascii=False, indent=2)
        f.write('\n')
    paths = sorted(p for p in HERE.iterdir() if p.is_file() and p != manifest_path)
    lines = ['%s  %s' % (digest(p), p.name) for p in paths]
    with manifest_path.open('x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    for line in lines:
        expected, name = line.split('  ', 1)
        if digest(HERE / name) != expected:
            raise SystemExit('Manifest verification failed: ' + name)
    print(json.dumps(dict(local_bindings_passed=len(rows), manifest_files=len(paths),
                          report_sha256=digest(HERE / 'REPORT_CL197_STOP_01.md'))))


if __name__ == '__main__':
    main()
