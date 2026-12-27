"""Own tool (research 11, 2026-12-25): fill the delivery draft for note 7d7475b5 from saved outputs.
Replaces {{S3_TABLE}} (NDPNet, AutoBot, Wayformer section-3 lines of the saved 241 read, with one output claim per line
bound to the unrounded values), {{S3_TIMES}}, {{CUSTODY}}, {{RECV_SHA}}, {{TIME}} and {{CLAIMS}} (base claims file plus
the generated claims).  Reads no DenseTNT value: the DenseTNT section-3 cell is given by the DT_FILE line (name, bytes,
digest) only.
v02: decodes the saved read as UTF-8, else GBK (v01 stopped on the GBK bytes before writing anything).
v03: leaves {{NOW}} for the gate to fill (pass {{NOW}} as <time>).
usage: python -I -B build_deliv_sec2_03.py <draft> <s3 read> <s3 times> <custody text> <claims base> <out> <time> <recv sha>
The s3 read, s3 times and custody files are given as paths relative to T5 in the claims (prefix T5\\)."""
import os
import re
import sys

T5 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
MODELS = ('NDPNet', 'AutoBot', 'Wayformer')
SEEDS = ('20261006', '20261007', '20261008', 'pooled')
SUP = (('repl', '可替换窗'), ('all', '全部窗'))
LINE = re.compile(r'^S3 (\S+) (repl|all) (\S+) n=(\d+) gain_mean_unfloored=(\S+) share_gain_pos=(\S+) '
                  r'floored_mean=(\S+) table_k2=(\S+) equal=(yes|no) third_floored=(\S+) third_equal=(yes|no) '
                  r'\(事后描述，非登记结果\)$')


def rel(p):
    a = os.path.abspath(p)
    if not a.lower().startswith(T5.lower() + os.sep):
        raise SystemExit('STOP path outside T5: ' + p)
    return 'T5\\' + a[len(T5) + 1:].replace('/', '\\')


def esc(s):
    return re.escape(s).replace('\\ ', ' ')


def main(argv):
    draft, s3read, s3times, custody, base, out, when, recv = argv
    text = open(draft, encoding='utf-8').read()
    raw = open(s3read, 'rb').read()
    try:
        rd = raw.decode('utf-8')
    except UnicodeDecodeError:
        rd = raw.decode('gbk')  # the ssh wrapper saves remote output in the PC code page (v02 fix)
    rd = rd.replace('\r', '').splitlines()
    rows, claims, n = {}, [], 200
    for ln in rd:
        m = LINE.match(ln)
        if not m:
            continue
        if m.group(1) not in MODELS:
            raise SystemExit('STOP a non-public model line in the read: ' + m.group(1))
        key = (m.group(1), m.group(2), m.group(3))
        if key in rows:
            raise SystemExit('STOP duplicate line ' + str(key))
        rows[key] = m.groups()
    need = [(mo, s, se) for mo in MODELS for s, _ in SUP for se in SEEDS]
    miss = [k for k in need if k not in rows]
    if miss:
        raise SystemExit('STOP missing lines %s' % miss[:4])
    tab = ['| 模型 | 支持 | 20261006 | 20261007 | 20261008 | 三颗合（窗×颗） |', '|---|---|---|---|---|---|']
    eq_all = third_pooled = 0
    for mo in MODELS:
        for s, sname in SUP:
            cells = []
            for se in SEEDS:
                g = rows[(mo, s, se)]
                cid = 'C%d' % n
                n += 1
                mean, share = float(g[4]), float(g[5])
                cells.append('%.2f mm；%.1f%%；n=%s [%s]' % (mean, 100 * share, '{:,}'.format(int(g[3])), cid))
                claims.append('%s | output | %s | regex ^S3 %s %s %s n=%s gain_mean_unfloored=%s share_gain_pos=%s '
                              'floored_mean=%s table_k2=%s equal=yes third_floored=%s third_equal=%s | exactly 1' % (
                                  cid, rel(s3read), mo, s, se, g[3], esc(g[4]), esc(g[5]), esc(g[6]), esc(g[7]),
                                  esc(g[9]), g[10]))
                eq_all += int(g[8] == 'yes')
                if se == 'pooled':
                    third_pooled += int(g[10] == 'no')
            tab.append('| %s | %s | %s |' % (mo, sname, ' | '.join(cells)))
    if eq_all != len(need) or third_pooled != len(MODELS) * len(SUP):
        raise SystemExit('STOP property lines: equal %d of %d, third broken %d' % (eq_all, len(need), third_pooled))
    cid_eq, cid_mf, cid_sum = 'C%d' % n, 'C%d' % (n + 1), 'C%d' % (n + 2)
    claims.append('%s | output | %s | regex ^S3 [A-Za-z]+ [a-z]+ [0-9a-z]+ n=[0-9]+ .* equal=yes third_floored=\\S+ '
                  'third_equal=[a-z]+ \\( | exactly %d' % (cid_eq, rel(s3read), len(need)))
    claims.append('%s | output | %s | regex ^S3 [A-Za-z]+ [a-z]+ pooled n=[0-9]+ .* third_equal=no \\( | exactly %d'
                  % (cid_mf, rel(s3read), len(MODELS) * len(SUP)))
    claims.append('%s | output | %s | regex ^SUM [A-Za-z]+ checks passed$ | exactly 4' % (cid_sum, rel(s3read)))
    tab.append('')
    tab.append('每格：增益不取底的均值；增益为正的窗×颗占比；窗×颗数。性质核对：上面 24 格取底后的均值都等于乙表代表数为 2 '
               '那一行 [%s]；换成第三个代表，6 个三颗合的格等式都不成立 [%s]；四个模型的汇总核对都通过 [%s]。' % (
                   cid_eq, cid_mf, cid_sum))
    text = text.replace('{{S3_TABLE}}', '\n'.join(tab))
    tm = open(s3times, encoding='utf-8').read().strip()
    text = text.replace('{{S3_TIMES}}', tm)
    text = text.replace('{{CUSTODY}}', open(custody, encoding='utf-8').read().strip())
    text = text.replace('{{RECV_SHA}}', recv)
    text = text.replace('{{TIME}}', when)
    cl = open(base, encoding='utf-8').read().strip().splitlines() + claims
    text = text.replace('{{CLAIMS}}', '\n'.join(cl))
    left = [p for p in re.findall(r'\{\{[A-Z0-9_]+\}\}', text) if p != '{{NOW}}']  # v03: the gate fills {{NOW}}
    if left:
        raise SystemExit('STOP placeholders left %s' % left)
    if os.path.lexists(out):
        raise SystemExit('STOP output exists')
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('WROTE', out, len(text.encode('utf-8')), 'claims', len(cl), 's3 lines', len(rows))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
