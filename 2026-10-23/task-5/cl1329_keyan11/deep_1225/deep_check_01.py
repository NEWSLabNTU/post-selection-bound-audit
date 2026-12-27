"""PC check of a saved read of the deepen batch-1 run on 241 (research 11, 2026-12-25), plan supp01 62e33125 last section.
Checks line by line: selftest; rec (probes, matrix equal to the NDPNet records, line counts per model, 戊 checks, DT_FILE,
OPEN_CHECK, no DenseTNT number on stdout); every led chunk (rc 0, LED line with zero mismatches and violations, window
counts adding up to 5,858, probes, OPEN_CHECK); every merge (rc 0, MERGE line clean, unit ok, C_WINDOWS); DenseTNT
files (mode 600, digests equal to the DT_FILE lines), folder modes 700, chunk modes 600.  Prints one line per check and
a RESULT line.  usage: python -I -B deep_check_01.py <saved read output>"""
import re
import sys

MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
NW = 5858


def sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        if line.startswith('== '):
            cur = line[3:].strip()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def main(path):
    text = open(path, encoding='utf-8', errors='backslashreplace').read().replace('\r', '')
    S = sections(text)
    admin = dict(re.findall(r'^ADMIN (\S+) (.*)$', text, re.M))
    res = []

    def chk(name, ok, info=''):
        res.append(ok)
        print('CHECK', 'PASS' if ok else 'FAIL', name, '' if ok else info)
    chk('selftest rc 0 and 15/15', admin.get('selftest.rc') == '0' and 'SELFTEST 15/15 PASS' in '\n'.join(S.get('selftest', [])))
    rec = S.get('rec', [])
    cnt = lambda p: sum(1 for l in rec if l.startswith(p))
    chk('rec rc 0', admin.get('rec.rc') == '0', admin.get('rec.rc'))
    chk('rec three probes refused', cnt('PROBE refused') == 3)
    chk('rec matrix equal to the NDPNet records', any(re.match(r'^MATRIX rows=20000 n=5858 sha256=[0-9a-f]{64} equal_to_ndpnet_records=yes$', l) for l in rec))
    for m in ('NDPNet', 'AutoBot', 'Wayformer'):
        chk('rec %s A_MEAN 4 D_COL 10 D_MIN 1' % m, cnt('A_MEAN %s ' % m) == 4 and cnt('D_COL %s ' % m) == 10
            and cnt('D_MIN %s ' % m) == 1)
    chk('rec E_CHECK yes x3, E_BIN 15, E_MEAN 5', sum(1 for l in rec if l.startswith('E_CHECK NDPNet') and
                                                     'contributions_sum_to_W2_mean=yes' in l) == 3
        and cnt('E_BIN NDPNet') == 15 and cnt('E_MEAN NDPNet') == 5)
    leak = [l for l in rec if ' DenseTNT ' in (' ' + l + ' ') and not l.startswith(('DT_FILE', 'A_PAIR'))]
    chk('rec no DenseTNT number on stdout', not leak, len(leak))
    chk('rec DT_FILE line', cnt('DT_FILE rec ') == 1)
    chk('rec OPEN_CHECK truth_word_paths=0', any(re.match(r'^OPEN_CHECK opened=\d+ truth_word_paths=0$', l) for l in rec))
    chk('rec no STOP or ERROR', not any(l.startswith(('STOP', 'ERROR')) for l in rec))
    led = S.get('led status', [])
    blocks, cur = {}, None
    for l in led:
        if l.startswith('-- '):
            cur = l[3:].strip()
            blocks[cur] = []
        elif cur:
            blocks[cur].append(l)
    for m in MODELS:
        K = int(admin.get('K_' + m, '0'))
        chk('%s K recorded' % m, K in (4, 8), K)
        tot = 0
        for k in range(K):
            b = blocks.get('led_%s_%d.txt' % (m, k), [])
            mm = [re.match(r'^LED %s chunk %d/%d windows=(\d+) H_mismatch=0 bound_violations=0 common_gt_separate=0 '
                           r'seconds=[0-9.]+$' % (m, k, K), l) for l in b]
            mm = [x for x in mm if x]
            ok = (admin.get('led_%s_%d.rc' % (m, k)) == '0' and len(mm) == 1 and sum(1 for l in b if l == 'PROBE refused') == 3
                  and any(re.match(r'^OPEN_CHECK opened=\d+ truth_word_paths=0$', l) for l in b)
                  and not any(l.startswith(('STOP', 'ERROR')) for l in b))
            chk('%s chunk %d/%d clean' % (m, k, K), ok, b[-3:])
            tot += int(mm[0].group(1)) if mm else 0
        chk('%s chunk windows add up to %d' % (m, NW), tot == NW, tot)
        chk('%s merge rc 0' % m, admin.get('merge_%s.rc' % m) == '0', admin.get('merge_%s.rc' % m))
    for m in ('NDPNet', 'AutoBot', 'Wayformer'):
        g = S.get('merge %s' % m, [])
        chk('%s MERGE clean' % m, any(re.match(r'^MERGE %s windows=%d bound_violations=0 common_gt_separate=0 unit=ok$' % (m, NW), l)
                                      for l in g))
        chk('%s B_CHECK unit ok' % m, any(l.startswith('B_CHECK %s bound_violations=0 ' % m) and l.endswith('unit=ok') for l in g))
        cw = [re.match(r'^C_WINDOWS %s valid=(\d+) of=%d valid_repl=(\d+)$' % (m, NW), l) for l in g]
        cw = [x for x in cw if x]
        chk('%s C_WINDOWS 0 < valid <= %d (valid %s)' % (m, NW, cw[0].group(1) if cw else '?'),
            len(cw) == 1 and 0 < int(cw[0].group(1)) <= NW and int(cw[0].group(2)) <= int(cw[0].group(1)))
        chk('%s merge probes and OPEN_CHECK' % m, sum(1 for l in g if l == 'PROBE refused') == 3 and
            any(re.match(r'^OPEN_CHECK opened=\d+ truth_word_paths=0$', l) for l in g))
    g = S.get('merge DenseTNT (status only)', [])
    chk('DenseTNT MERGE clean', any(re.match(r'^MERGE DenseTNT windows=%d bound_violations=0 common_gt_separate=0 unit=ok$' % NW, l)
                                    for l in g))
    files = S.get('densetnt files', [])
    dtf = dict((m.group(1), (int(m.group(2)), m.group(3))) for m in
               (re.match(r'^DT_FILE (\S+) (\d+) ([0-9a-f]{64})$', l) for l in rec + g) if m)
    st = dict((m.group(1), (m.group(2), m.group(3), int(m.group(4)), m.group(5))) for m in
              (re.match(r'^DT (\S+)\.txt (\d+) (\S+) (\d+) ([0-9a-f]{64})$', l) for l in files) if m)
    for part in ('rec', 'merge_densetnt'):
        a, b = dtf.get(part), st.get(part)
        chk('DenseTNT %s file mode 600 and digest equal to DT_FILE' % part,
            a is not None and b is not None and b[0] == '600' and b[2] == a[0] and b[3] == a[1], (a, b))
    dirs = [l for l in files if l.startswith('DIR ')]
    chk('folders mode 700', len(dirs) == 3 and all(l.split()[1] == '700' for l in dirs), dirs)
    ch = [l for l in files if l.startswith('CHUNKS ')]
    chk('chunks 28 files, all mode 600', len(ch) == 1 and re.match(r'^CHUNKS 28 MODES +28 600 *$', ch[0]) is not None, ch)
    print('RESULT %s %d/%d' % ('PASS' if all(res) else 'FAIL', sum(res), len(res)))
    return 0 if all(res) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
