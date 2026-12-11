"""CL739 supp 13 check, property 1 (ruling RULING_SUPP13_STOP_LINEREFS.md section 1 item 1).
For every `file.py:N` / `:N` reference in the r3 record outside the table:
  - the version is derived from the record text itself: inside a '## ' section by the section's own statement
    (r1 table: lists `run_planted.py` eccbdbde; '补充 05（r2 新增）'; '行号指 r3/r4/r5 字节'); before the first '## '
    (version-comparison sentences) by the last r1..r5 token before the reference on the same line;
  - the table row must name that version, the file's SHA-256 prefix in that version's package (and, where the section
    states a prefix for the file, that prefix), the stripped content of line N there, and the meaning anchor from
    lineref_spec.tsv must be on that line (otherwise the original reference itself is wrong);
  - final2: the same statement (same stripped text, same occurrence order) located in the final2 tar; the row's number
    and content must match; if the statement is gone, the row must say 'final2 中已无此语句' and name the unique
    successor line (successor anchor from the spec) with its content.
The spec's version column is NOT read.  Package digests are taken from the table preface and recomputed.
usage: python -I -B check_lineref_table.py DISPATCH_DIR RECORD_R3 SPEC_TSV"""
import hashlib
import os
import re
import sys
import tarfile

REF = re.compile(r'`((?:[\w./-]+\.py)?):(\d+)`')
VTOK = re.compile(r'(?<![A-Za-z0-9_])r([1-5])(?![0-9])')
SECTIONS = [('## 补充说明 05 第 7 节逐项', 'r1', '`run_planted.py` eccbdbde'),
            ('## 补充 05（r2 新增）', 'r2', '## 补充 05（r2 新增）'),
            ('## 补充 07（r3 新增）', 'r3', '行号指 r3 字节'),
            ('## 补充 08（r4 新增）', 'r4', '行号指 r4 字节'),
            ('## 补充 09（r5 新增）', 'r5', '行号指 r5 字节')]
STATED = re.compile(r'`([\w.]+\.py)` ([0-9a-f]{8})')
_tar_cache = {}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tar_files(path):
    if path not in _tar_cache:
        t = tarfile.open(path)
        _tar_cache[path] = {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
    return _tar_cache[path]


def split_row(row):
    cells = [c.strip() for c in re.split(r'(?<!\\)\|', row)]
    return cells[1:-1]


def uncode(cell):
    c = cell.strip()
    if c.startswith('``') and c.endswith('``'):
        c = c[2:-2]
    elif c.startswith('`') and c.endswith('`'):
        c = c[1:-1]
    return c.replace('\\|', '|')


def run(r3, D, spec_path):
    out, fails = [], []

    def check(name, obs, exp):
        ok = obs == exp
        out.append('CHECK %s observed=%r expected=%r %s' % (name, obs, exp, 'PASS' if ok else 'FAIL'))
        if not ok:
            fails.append(name)

    A2 = os.path.join(D, 'v1_3_final2', 'attempt2')
    f2 = tar_files(os.path.join(A2, 'V1_3_PACKAGE_CL739_final2.tar'))
    spec = []
    for ln in open(spec_path, encoding='utf-8'):
        if ln.startswith('#') or not ln.strip():
            continue
        r2line, col, fn, _version_not_read, anchor, succ, _note = ln.rstrip('\n').split('\t')
        spec.append((int(col), fn, anchor, succ))
    # table
    hdr = [i for i, x in enumerate(r3) if x.startswith('| 行 | 引用 | 所指版本 |')]
    check('table_header_count', len(hdr), 1)
    t0 = hdr[0] + 2
    t1 = t0
    while t1 < len(r3) and r3[t1].startswith('|'):
        t1 += 1
    table = [split_row(r3[i]) for i in range(t0, t1)]
    pre = r3[hdr[0] - 2]
    tars = {}
    for v, name, p8 in re.findall(r'(r[1-5]) `([^`]+\.tar)`（([0-9a-f]{8})…）', pre):
        path = os.path.join(D, name)
        check('package_%s_%s_sha8' % (v, name), sha(open(path, 'rb').read())[:8], p8)
        tars[v] = tar_files(path)
    check('packages_named', sorted(tars), ['r1', 'r2', 'r3', 'r4', 'r5'])
    # references outside the table, with the version derived from the record
    sec, sec_text, sec_ok = None, {}, {}
    starts = [i for i, x in enumerate(r3) if x.startswith('## ')] + [len(r3)]
    for a, b in zip(starts, starts[1:]):
        sec_text[a] = '\n'.join(r3[a:b])
    refs = []
    cur = None
    for i, line in enumerate(r3):
        if line.startswith('## '):
            cur = i
        if t0 <= i < t1:
            continue
        for m in REF.finditer(line):
            if cur is None:
                toks = VTOK.findall(line[:m.start()])
                v = 'r' + toks[-1] if toks else None
                stated = {}
            else:
                v, stated = None, {}
                for head, ver, ev in SECTIONS:
                    if r3[cur].startswith(head):
                        v = ver if ev in sec_text[cur] else 'EVIDENCE_MISSING'
                        stated = dict(STATED.findall(sec_text[cur]))
            refs.append((i + 1, m.start(), m.group(0), int(m.group(2)), v, stated))
    check('n_refs_outside_table', len(refs), 90)
    check('n_table_rows', len(table), len(refs))
    check('n_spec_rows', len(spec), len(refs))
    gone = 0
    for k, ((ln, col, txt, n, v, stated), row, (scol, fn, anchor, succ)) in enumerate(zip(refs, table, spec)):
        tag = 'L%d_c%d' % (ln, col)
        if len(row) != 7:
            check(tag + '_row_cells', len(row), 7)
            continue
        r_line, r_ref, r_ver, r_file, r_vline, r_f2n, r_f2t = row
        check(tag + '_row_line', r_line, str(ln))
        check(tag + '_row_ref', r_ref, txt)
        check(tag + '_col_matches_spec', col, scol)
        check(tag + '_version', r_ver, v)
        if v not in tars:
            continue
        files = tars[v]
        fsha = sha(files['cl162/' + fn])
        check(tag + '_file_and_sha8', r_file, '%s %s' % (fn, fsha[:8]))
        if fn in stated:
            check(tag + '_section_stated_sha8', fsha[:8], stated[fn])
        src = files['cl162/' + fn].decode('utf-8').split('\n')
        vline = src[n - 1].strip() if n <= len(src) else None
        check(tag + '_version_line', uncode(r_vline), vline)
        check(tag + '_anchor_on_version_line', anchor in (src[n - 1] if vline is not None else ''), True)
        fin = f2['cl162/' + fn].decode('utf-8').split('\n')
        occ_v = [j for j, x in enumerate(src) if x.strip() == vline]
        occ_f = [j for j, x in enumerate(fin) if x.strip() == vline]
        if occ_f:
            check(tag + '_occurrence_counts', len(occ_f), len(occ_v))
            j = occ_f[occ_v.index(n - 1)] + 1 if len(occ_f) == len(occ_v) else None
            check(tag + '_final2_line', r_f2n, str(j))
            check(tag + '_final2_text', uncode(r_f2t), fin[j - 1].strip() if j else None)
        else:
            gone += 1
            check(tag + '_final2_gone', r_f2n, 'final2 中已无此语句')
            m = re.match(r'对应语句在第 (\d+) 行：(``.*?``|`.*?`)；', r_f2t)
            hits = [j + 1 for j, x in enumerate(fin) if succ != '-' and succ in x]
            check(tag + '_successor_unique', len(hits), 1)
            check(tag + '_successor_line', m.group(1) if m else None, str(hits[0]) if hits else None)
            check(tag + '_successor_text', uncode(m.group(2)) if m else None, fin[hits[0] - 1].strip() if hits else None)
    out.append('rows checked %d; statements gone in final2 %d' % (len(table), gone))
    return fails, out


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    D, rec, spec_path = sys.argv[1:4]
    r3 = open(rec, encoding='utf-8').read().split('\n')
    fails, out = run(r3, D, spec_path)
    print('\n'.join(out))
    print('failed checks: %d %s' % (len(fails), fails[:20]))
    print('RESULT=%s' % ('PASS' if not fails else 'FAIL'))
    sys.exit(1 if fails else 0)
