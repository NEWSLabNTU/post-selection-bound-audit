"""CL968 supplement 08 acceptance check P1: both H5 builds read the same scene files and used the same writer (651d3030).
usage: python -I -B s08_p1check.py SUMS PULLSUM_A TABLE_B_PRE TABLE_B_POST RECEIPT_A RECEIPT_B PLAN_A PLAN_B WRITER_SHA
  SUMS          s07_pull_sums.txt: the 243 source digests of the 57 files ('<sha>  <relative path>')
  PULLSUM_A     run/pullsum.out of supplement 07: sha256sum -c of scenes/ against SUMS just before build 1
  TABLE_B_PRE   sha256sum of every file under scenes/, taken by the supplement 08 job just before build 2
  TABLE_B_POST  the same, taken just after build 2
  RECEIPT_A/_B  build_receipt.json of build 1 (h5/) and build 2 (h5_b/), written by run_cl133_b1.py
  PLAN_A/_B     plan_s07.json and plan_s08.json
PASS iff all hold:
  scene table of build 1: PULLSUM_A has one ': OK' line for every SUMS path, no other result line, rc 0;
  scene table of build 2: TABLE_B_PRE and TABLE_B_POST each equal SUMS (same paths, same digests);
  both receipts: status BUILT, scenes 55, scene_reads_verified 55 (each scene SHA-checked against the plan's manifest
    before the read), provenance_base_sha256 == WRITER_SHA, the same modules['unitraj.datasets.base_dataset'] path equal
    to the plan's provenance_base_dataset.path, the same entry / cl61 entry / writer digests;
  the plans differ only in output_root and work_dir (the manifest binding, with its per-scene digests, is the same).
Must fail when build 2 reads a replaced scene file (TABLE_B_PRE or TABLE_B_POST differs from SUMS).
Prints counts, the facts and the verdict; no file names of scenes.
"""
import json, sys

sums_p, pa_p, tb_pre_p, tb_post_p, ra_p, rb_p, pla_p, plb_p, wsha = sys.argv[1:10]


def table(p):
    d = {}
    for line in open(p, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line:
            continue
        h, n = line.split(None, 1)
        n = n.lstrip('*')
        n = n[2:] if n.startswith('./') else n
        if n in d:
            raise SystemExit('duplicate path in %s' % p)
        d[n] = h
    return d


S = table(sums_p)
fails = []
print('SUMS entries %d' % len(S))
ok_lines, other, rc_a = set(), 0, None
pa = open(pa_p, encoding='utf-8').read().splitlines()
for line in pa:
    if line.endswith(': OK'):
        ok_lines.add(line[:-4])
    elif line.startswith('sha256sum -c rc '):
        rc_a = line.split(';')[0].split()[-1]
    elif line.strip():
        other += 1
print('build 1 scene check: OK lines %d, other result lines %d, rc %s' % (len(ok_lines), other, rc_a))
if ok_lines != set(S) or other or rc_a != '0':
    fails.append('build 1 scene check')
for lab, p in (('build 2 before', tb_pre_p), ('build 2 after', tb_post_p)):
    T = table(p)
    same = sum(1 for k in S if T.get(k) == S[k])
    print('%s: entries %d, equal to SUMS %d, missing %d, extra %d' % (lab, len(T), same, len(set(S) - set(T)),
                                                                     len(set(T) - set(S))))
    if T != S:
        fails.append(lab + ' table')
RA, RB = json.load(open(ra_p, encoding='utf-8')), json.load(open(rb_p, encoding='utf-8'))
PA, PB = json.load(open(pla_p, encoding='utf-8')), json.load(open(plb_p, encoding='utf-8'))
for lab, R, P in (('build 1', RA, PA), ('build 2', RB, PB)):
    mod = R.get('modules', {}).get('unitraj.datasets.base_dataset')
    print('%s receipt: status %s; scenes %s; scene reads verified %s; provenance base %s; base_dataset module %s'
          % (lab, R.get('status'), R.get('scenes'), R.get('scene_reads_verified'), str(R.get('provenance_base_sha256'))[:8], mod))
    if not (R.get('status') == 'BUILT' and R.get('scenes') == 55 and R.get('scene_reads_verified') == 55
            and R.get('provenance_base_sha256') == wsha and mod == P['provenance_base_dataset']['path']):
        fails.append(lab + ' receipt')
for k in ('entry_sha256', 'cl61_entry_sha256', 'writer_sha256'):
    print('%s equal in both receipts: %s' % (k, RA.get(k) == RB.get(k)))
    if RA.get(k) != RB.get(k):
        fails.append(k)
if RA.get('modules') != RB.get('modules'):
    fails.append('module paths')
print('module paths equal in both receipts: %s' % (RA.get('modules') == RB.get('modules')))
diff = sorted(k for k in set(PA) | set(PB) if PA.get(k) != PB.get(k))
print('plan keys differing: %s' % ', '.join(diff))
if diff != ['output_root', 'work_dir']:
    fails.append('plan keys')
print('P1 VERDICT: %s%s' % ('PASS' if not fails else 'FAIL', '' if not fails else ' (' + '; '.join(fails) + ')'))
sys.exit(0 if not fails else 1)
