"""NDPNet T1 main-table re-export, PC side (research 11, 2026-12-25).

Reads the saved output of l241/prow_fetch_01.sh, and per root block:
  X1  decodes PRIMARY_B64; its SHA-256 must equal the pinned journal/primary digest and the PRIMARY_BYTES line;
  A3  shape: the record is {attempt, session, previous, stage, body{pin, passing, rows}}, rows = 8 per group, every
      row 13 cells, every cell a scalar or a list of at most three scalars; nothing else in the record holds a list
      longer than three (so no per-window, per-action or per-draw value is in it);
  X2  the registered in-domain acceptance accept30.primary (kit05, digest-checked) runs again on the same rows;
and, for the formal block only, writes the exact bytes to <out>/journal_primary_formal_a01.json, the Markdown table
(<out>/TABLE_PRIMARY_NDP_T1_a01.md, one row per main-table row, every value printed with repr) and its claims lines
(<out>/CLAIMS_TABLE_PRIMARY_NDP_T1_a01.txt, each row bound to the record copy's own text).  The rehearsal block is
checked (X1, A3, X2) and its bytes kept as <out>/journal_primary_rehearsal_r08.json; it is never rendered.
usage: python -I -B prow_unpack_01.py <fetch output> <out dir> <accept30.py> <first claim number> <accept30 sha256>"""
import base64
import hashlib
import importlib.util
import json
import math
import os
import sys

PIN ={'NDPNet-T1-REHEARSAL-r08': '4c8787f1a6888d3a93767cb1ca31a66d2d248f7f543e97ea33ff80a0140c7162',
       'NDPNet-CL1330-T1-a01': '863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955'}
MAIN = ('B', 'W3', 'W4', 'N6_S0', 'W2', 'W1', 'S_S0', 'B_minus_W3')          # accept30.FIELDS
SEEDS = (20261006, 20261007, 20261008)
DASH = '\u2014'


class Refused(Exception):
    pass


def need(ok, what):
    if not ok:
        raise Refused(what)


def blocks(text):
    out, cur = {}, None
    for line in text.splitlines():
        if line.startswith('== ROOT '):
            root = line.split()[2]
            att = root.rsplit('/', 1)[1][len('cl1330_ndp_t1_'):-len('_rejoin_r01')]
            need(att in PIN and att not in out, 'root ' + root)
            cur = out[att] = []
        elif cur is not None:
            cur.append(line)
    return out


def fetched(lines, att):
    """X1: the decoded bytes are the pinned record."""
    b64 = [x for x in lines if x.startswith('PRIMARY_B64 ')]
    byt = [x for x in lines if x.startswith('PRIMARY_BYTES ')]
    need(len(b64) == 1 and len(byt) == 1, 'fetch lines')
    raw = base64.b64decode(b64[0].split(' ', 1)[1], validate=True)
    h = hashlib.sha256(raw).hexdigest()
    need(h == PIN[att], 'digest')
    need(byt[0].split() == ['PRIMARY_BYTES', str(len(raw)), h], 'PRIMARY_BYTES line')
    return raw


def scalar(x):
    return x is None or type(x) in (bool, int, str) or (type(x) is float and math.isfinite(x))


def small(x, depth=0):
    """No list longer than three anywhere, no float that is not finite, no nesting below two levels of lists."""
    if type(x) is dict:
        return all(type(k) is str and small(v, depth) for k, v in x.items())
    if type(x) is list:
        return len(x) <= 3 and depth < 2 and all(small(v, depth + 1) for v in x)
    return scalar(x)


def shape(raw, att):
    """A3."""
    rec = json.loads(raw.decode('utf-8'), parse_constant=lambda c: (_ for _ in ()).throw(Refused('constant')))
    need(type(rec) is dict and set(rec) == {'attempt', 'session', 'previous', 'stage', 'body'}, 'record keys')
    need(rec['attempt'] == att + '-rejoin' and rec['stage'] == 'primary', 'record identity')
    body = rec['body']
    need(type(body) is dict and set(body) == {'pin', 'passing', 'rows'}, 'body keys')
    passing = body['passing']
    need(type(passing) is list and passing == [s for s in SEEDS if s in passing], 'passing')
    groups = [('seed', [s]) for s in passing] + ([('joint', passing)] if len(passing) >= 2 else [])
    rows = body['rows']
    need(type(rows) is list and len(rows) == 8 * len(groups), 'row count')
    for i, (g, members) in enumerate(groups):
        for row, k in zip(rows[8 * i:8 * i + 8], MAIN):
            need(type(row) is list and len(row) == 13, 'row cells')
            need(row[0] == 'NDPNet' and row[2:5] == ['F0-29', 'mm', g] and row[5] == members and row[7] == k,
                 'row identity')
            need(all(scalar(c) or (type(c) is list and len(c) <= 3 and all(scalar(z) for z in c)) for c in row),
                 'row cell kind')
    rest = {k: v for k, v in rec.items() if k != 'body'}
    need(small(rest) and small({'pin': body['pin'], 'passing': passing}), 'other fields')
    return rec, groups


def load_accept30(path, want):
    b = open(path, 'rb').read()
    need(hashlib.sha256(b).hexdigest() == want, 'accept30 digest')
    spec = importlib.util.spec_from_file_location('accept30_kit05', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def accept(rec, A):
    """X2: accept30.primary on the same rows.  training per seed: 'available' unless its W3 row says
    'training unavailable' (the row itself is what accept30 then checks against)."""
    body = rec['body']
    passing = tuple(body['passing'])
    rows = tuple(tuple(tuple(c) if type(c) is list else c for c in r) for r in body['rows'])
    training = {}
    for r in body['rows']:
        if r[4] == 'seed' and r[7] == 'W3':
            training[str(r[5][0])] = 'unavailable' if r[12] == 'training unavailable' else 'available'
    try:
        return A.primary(passing, rows, training), training
    except (ValueError, TypeError, KeyError) as e:
        raise Refused('accept30 ' + type(e).__name__) from None


def fmt(x):
    if x is None:
        return DASH
    if type(x) is float:
        return repr(x)
    return str(x)


def cells(row):
    """The table cells of one record row, in table order (the claim tag column is not part of it)."""
    point, ci, bad, state, status = row[8:]
    group = str(row[5][0]) if row[4] == 'seed' else 'joint'
    lo, hi = (ci[0], ci[1]) if ci is not None else (None, None)
    return [group, row[7], fmt(point), fmt(lo), fmt(hi), fmt(bad), fmt(state), status, fmt(row[6])]


HEAD = ('| 组 | 行 | 点值（mm） | 带 下 | 带 上 | 未定义数 | 档 | 状态 | δ（mm） | 出处 |\n'
        '|---|---|---|---|---|---|---|---|---|---|\n')
BEGIN, END = '<!-- PRIMARY_TABLE_BEGIN -->', '<!-- PRIMARY_TABLE_END -->'


def render(rec, first):
    lines = [BEGIN + '\n', HEAD]
    for i, row in enumerate(rec['body']['rows']):
        lines.append('| ' + ' | '.join(cells(row)) + ' | [C%d] |\n' % (first + i))
    lines.append(END + '\n')
    return ''.join(lines)


def row_texts(raw, rec):
    """For every row, its own serialisation as it stands in the record bytes, and the line it is on."""
    text = raw.decode('utf-8')
    out = []
    for row in rec['body']['rows']:
        found = None
        for sep in ((', ', ': '), (',', ':')):
            t = json.dumps(row, ensure_ascii=False, separators=sep)
            if text.count(t) == 1:
                found = t
                break
        need(found is not None, 'row text')
        need('|' not in found, 'row text bar')
        line = text[:text.index(found)].count('\n') + 1
        out.append((line, found))
    return out


def main(argv):
    src, out, a30, first = argv[0], argv[1], argv[2], int(argv[3])
    want30 = argv[4]
    text = open(src, 'rb').read().decode('utf-8', 'replace')
    bl = blocks(text)
    A = load_accept30(a30, want30)
    print('ACCEPT30', want30, 'MATCH')
    for att in ('NDPNet-T1-REHEARSAL-r08', 'NDPNet-CL1330-T1-a01'):
        need(att in bl, 'block ' + att)
        lines = bl[att]
        res = [x for x in lines if x.startswith('RESULT ')]
        need(res == ['RESULT PASS'], 'remote result ' + att)
        raw = fetched(lines, att)
        print('X1', att, 'PASS', len(raw), hashlib.sha256(raw).hexdigest())
        rec, groups = shape(raw, att)
        print('A3', att, 'PASS', 'groups', len(groups), 'rows', len(rec['body']['rows']))
        _, training = accept(rec, A)
        print('X2', att, 'PASS', 'training', json.dumps(training, sort_keys=True))
        name = 'journal_primary_rehearsal_r08.json' if 'REHEARSAL' in att else 'journal_primary_formal_a01.json'
        path = os.path.join(out, name)
        with open(path, 'xb') as f:
            f.write(raw)
        print('WROTE', name, len(raw))
        if 'REHEARSAL' in att:
            continue
        table = render(rec, first)
        with open(os.path.join(out, 'TABLE_PRIMARY_NDP_T1_a01.md'), 'x', encoding='utf-8', newline='\n') as f:
            f.write(table)
        rel = 'T5\\cl1329_keyan11\\prow_1225\\' + name
        with open(os.path.join(out, 'CLAIMS_TABLE_PRIMARY_NDP_T1_a01.txt'), 'x', encoding='utf-8',
                  newline='\n') as f:
            for i, (line, t) in enumerate(row_texts(raw, rec)):
                f.write('C%d | line | %s | %d | contains "%s"\n' % (first + i, rel, line, t))
        print('RENDERED rows', len(rec['body']['rows']), 'claims C%d-C%d' % (first, first + len(rec['body']['rows']) - 1))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Refused as e:
        print('REFUSED', e.args[0])
        sys.exit(2)
