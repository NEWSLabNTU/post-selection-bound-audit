"""NDPNet T1 export after the rejoin: two roots (research 11, 2026-12-25).

Order: owner ruling 2026-12-25 10:24 (rejoin in a sibling root); recommendation 9b416fa3... section 2 item 6 ("读数
仍走原导出路径"); main board scope note f9d22a9a... section 2 (the delivery also carries item 11, K7, the supplementary
table, the endpoint joint status and the per-window column counts).
Built on ndpx3.py (0a90b843..., beside this file, imported unchanged, digest-checked by the caller): every check and
every field of ndpx3 is kept; what changes:
  1. two roots.  From the rejoin root /home/thsxw/cl1330_ndp_t1_<attempt>_rejoin_rNN: journal/primary (its 'attempt' is
     <attempt>-rejoin), journal/supplement, restricted/restricted_summary.json, restricted/joint.json and
     restricted/endpoint_aggregates/joint.json.  From the original root: restricted/<seed>/seed.json (each must equal
     the receipt in joint.json, as in ndpx3) and restricted/endpoint_aggregates/<seed>.json.  Same directory and file
     checks as ndpx3 (owner, modes 0700/0600, one link, no symlink, size cap), per root;
  2. added fields, all from files ndpx3 already reads or from the rejoin's own journal:
       supplement   the accepted supplementary table (journal/supplement, its digest pinned by the caller): per group,
                    each of its 33 header cells; numbers as numbers, empty as null;
       extension    per pair: the state of each block (complete, or not_output with its stop word and, for a CL176
                    positive tie, the number of windows); the K3a (CL168) and CL176 tables, each table row keyed by
                    'T<table> | <item> | <direction> | <stat>' with value, band and counts; item 11; per seed the
                    ratio-of-means block (K3b: Q_<source> and T, point, A98, prefix check); reference seed and m_mm;
       census       per passing seed: windows in the census, windows skipped (the census flag false);
       projection_seed  per passing seed, from seed.json 'projection': status, windows, empty_pool_windows and whether
                    max_bound_violation_mm is zero (a violation above tolerance stops that seed's projection,
                    cl485_core.py line 156, so a complete projection has none);
  3. lists of the added fields are turned into index-keyed objects, so ndpx3's rule "no list longer than three
     anywhere in the output" still holds for the whole output; the output cap is 4 MiB.
No per-window, per-action or per-draw value leaves: the added tables are scene-level aggregates of the registered code.
usage: python -I -B ndpx4.py <attempt> <rejoin root> <primary sha256> <supplement sha256> <config sha256> <binding>"""
import hashlib
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ndpx3 as X

need, Hold, number, optional, count, parse, canon, sha = X.need, X.Hold, X.number, X.optional, X.count, X.parse, \
    X.canon, X.sha
CAP = 4 * 1024 * 1024
LABEL = re.compile(r'[ -~]{1,400}')
NEW_REQUIRED = ('journal/primary', 'journal/supplement', 'restricted/restricted_summary.json', 'restricted/joint.json')
NEW_OPTIONAL = ('restricted/' + X.FOLDER + '/joint.json',)
ORIG_REQUIRED = tuple('restricted/' + s + '/seed.json' for s in X.SEEDS)
ORIG_OPTIONAL = tuple('restricted/' + X.FOLDER + '/' + s + '.json' for s in X.SEEDS)


def lists_to_objects(x, k, depth=0):
    need(depth < 12, k)
    if type(x) is dict:
        return {str(a): lists_to_objects(v, k, depth + 1) for a, v in x.items()}
    if type(x) is list:
        need(len(x) <= 64, k)
        return {str(i): lists_to_objects(v, k, depth + 1) for i, v in enumerate(x)}
    if type(x) is float:
        need(math.isfinite(x), k)
    if type(x) is str:
        need(len(x) <= 2000, k)
    need(x is None or type(x) in (bool, int, float, str), k)
    return x


def table(t, k):
    need(type(t) is dict and type(t.get('tables')) is list and len(t['tables']) <= 4000, k)
    rows = {}
    for r in t['tables']:
        need(type(r) is dict, k)
        label = 'T%s | %s | %s | %s' % (r.get('table'), r.get('item'), r.get('direction'), r.get('stat'))
        need(LABEL.fullmatch(label) is not None and label not in rows, k + '.label')
        rows[label] = lists_to_objects({a: v for a, v in r.items() if a not in ('table', 'item', 'direction', 'stat')},
                                       k)
    return dict(rows=rows, checks=lists_to_objects(t.get('checks'), k), recon=lists_to_objects(t.get('recon'), k))


def block(x, k, tabular):
    if type(x) is dict and x.get('status') in ('not_output', 'not_run'):
        need(set(x) <= {'status', 'error', 'code', 'reason', 'windows', 'seeds_with_tie_windows', 'count_error',
                        'after'}, k)
        return lists_to_objects(x, k)
    return table(x, k) if tabular else lists_to_objects(x, k)


def extension(j, P):
    e = j.get('extension')
    need(type(e) is dict and type(e.get('pairs')) is dict, 'extension')
    pairs = {}
    for key, p in e['pairs'].items():
        need(re.fullmatch('[0-9]{8}-[0-9]{8}', key) is not None and type(p) is dict, 'extension.' + key)
        out = dict(source=p.get('source'), target=p.get('target'), label=p.get('label'),
                   cl168=block(p.get('cl168'), key + '.cl168', True),
                   cl176=block(p.get('cl176'), key + '.cl176', True),
                   item11=block(p.get('item11'), key + '.item11', False))
        if 'ratio_stops' in p:
            out['ratio_stops'] = lists_to_objects(p['ratio_stops'], key + '.ratio_stops')
        pairs[key] = out
    return dict(pairs=pairs, missing_pairs=lists_to_objects(e.get('missing_pairs'), 'extension.missing'),
                ordinary=lists_to_objects(e.get('ordinary'), 'extension.ordinary'),
                reference_seed=e.get('reference_seed'), m_mm=optional(e.get('m_mm'), 'extension.m_mm'),
                passing=lists_to_objects(e.get('passing'), 'extension.passing'), label=e.get('label'))


def supplement(raw, expected, attempt):
    need(sha(raw) == X.pin(expected, 'supplement'), 'supplement')
    rec = parse(raw, 'supplement')
    need(set(rec) == {'attempt', 'session', 'previous', 'stage', 'body'} and rec['attempt'] == attempt and
         rec['stage'] == 'supplement' and type(rec['body']) is dict and set(rec['body']) == {'tsv'}, 'supplement')
    lines = rec['body']['tsv'].split('\n')
    while lines and lines[-1] == '':
        lines.pop()
    need(2 <= len(lines) <= 5, 'supplement.rows')
    head = lines[0].split('\t')
    need(len(head) == 33 and len(set(head)) == 33, 'supplement.header')
    out = {}
    for line in lines[1:]:
        cells = line.split('\t')
        need(len(cells) == 33 and cells[:2] == ['NDPNet', 'WOMD'] and cells[2] not in out, 'supplement.row')
        row = {}
        for h, c in zip(head, cells):
            if c == '':
                row[h] = None
                continue
            try:
                v = float(c)
                row[h] = v if math.isfinite(v) else c
            except ValueError:
                need(len(c) <= 200, 'supplement.cell')
                row[h] = c
        out[cells[2]] = row
    return out


def seed_extras(doc, s):
    c = doc.get('census')
    need(type(c) is list, s + '.census')
    flags = [x[1] for x in c]
    need(all(type(f) is bool for f in flags), s + '.census')
    p = doc.get('projection')
    proj = None
    if type(p) is dict:
        pt = p.get('point') if type(p.get('point')) is dict else {}
        mbv = pt.get('max_bound_violation_mm')
        proj = dict(status=p.get('status') if type(p.get('status')) is str else None,
                    windows=pt.get('windows') if type(pt.get('windows')) is int else None,
                    empty_pool_windows=pt.get('empty_pool_windows') if type(pt.get('empty_pool_windows')) is int
                    else None,
                    max_bound_violation_is_zero=None if not isinstance(mbv, (int, float)) else mbv == 0)
    return dict(windows=len(flags), skipped=sum(1 for f in flags if not f)), proj


def project(read_new, read_orig, expected_primary, expected_supplement, cfg, attempt):
    X.pin(cfg, 'config')
    tag = attempt + '-rejoin'
    points, P = X.primary(read_new('journal/primary'), expected_primary, tag)
    sup = supplement(read_new('journal/supplement'), expected_supplement, tag)
    rs = parse(read_new('restricted/restricted_summary.json'), 'restricted_summary')
    base_rs = X.views(rs, points, P)
    j = parse(read_new('restricted/joint.json'), 'joint')
    base_j = X.views(j, points, P)
    need(type(j.get('receipts')) is dict and set(j['receipts']) == set(X.SEEDS), 'receipts')
    w_rs = X.weight6(rs, base_rs, P)
    w_j = X.weight6(j, base_j, P)
    for s in X.groups(P):
        need(canon(w_rs[s]) == canon(w_j[s]), s + '.' + X.VIEW)
    g = X.gates(rs)
    need(canon(g) == canon(X.gates(j)), 'gates')
    delta = number(rs.get('delta_mm'), 'delta_mm') if len(P) >= 2 else None
    need(canon(delta) == canon(j.get('delta_mm')) and canon(delta) == canon(rs.get('delta_mm')), 'delta_mm')
    stats, ctl, census, pseed = {}, {}, {}, {}
    for i, s in enumerate(X.SEEDS):
        b = read_orig('restricted/' + s + '/seed.json')
        need(sha(b) == X.pin(j['receipts'][s], s + '.seed_sha256'), s + '.seed_sha256')
        doc = parse(b, s + '.seed')
        need(doc.get('model') == 'NDPNet' and doc.get('scope') == 'T1' and type(doc.get('seed')) is int and
             doc['seed'] == int(s) and doc.get('binding') == cfg and type(doc.get('gate')) is dict and
             doc['gate'].get('pass') is (s in P), s + '.identity')
        need(canon(doc['gate']) == canon(rs['gates'][i]), 'gates.' + s)
        stats[s] = X.summary(doc, s) if s in P else None
        ctl[s] = X.controls(doc, s) if s in P else None
        c, pr = seed_extras(doc, s)
        census[s] = c
        pseed[s] = pr if s in P else None
    ends = X.fde({s: read_orig('restricted/' + X.FOLDER + '/' + s + '.json', optional=True) for s in X.SEEDS},
                 read_new('restricted/' + X.FOLDER + '/joint.json', optional=True), P)
    base = dict(restricted_summary=dict(passing=list(map(int, P)), status=X.STATUS[len(P)], gates=g, delta_mm=delta,
                                        weight6=w_rs), summary=stats, controls=ctl, projection=X.projection(j),
                endpoint=ends)
    X.short(base)
    base.update(supplement=sup, extension=extension(j, P), census=census, projection_seed=pseed)
    return base


def reader(stack, top, required, optional_paths, dirs_seen, identities):
    flags = os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY | os.O_CLOEXEC

    def folder(name, fd):
        handle = os.open(name, flags, dir_fd=fd)
        stack.callback(os.close, handle)
        return handle
    root = folder('/', None)
    for name in top.strip('/').split('/'):
        root = folder(name, root)
    X.directory(os.fstat(root))
    dirs = {'': root}
    seen = set()

    def read(path, optional=False):
        need(path in (optional_paths if optional else required) and path not in seen, 'path')
        seen.add(path)
        parts = path.split('/')
        key = ''
        for name in parts[:-1]:
            p = key + '/' + name
            if p not in dirs:
                try:
                    dirs[p] = folder(name, dirs[key])
                except FileNotFoundError:
                    need(optional, 'directory')
                    return None
                X.directory(os.fstat(dirs[p]))
            key = p
        fd = dirs[key]
        name = parts[-1]
        try:
            before = X.regular(os.lstat(name, dir_fd=fd))
        except FileNotFoundError:
            need(optional, 'file')
            return None
        need(before[:2] not in identities, 'file')
        identities.add(before[:2])
        need(before[2] <= 128 * 1024 * 1024, 'size')
        h = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC, dir_fd=fd)
        with os.fdopen(h, 'rb') as src:
            need(X.regular(os.fstat(h)) == before, 'file')
            b = src.read(before[2] + 1)
            need(len(b) == before[2] and X.regular(os.fstat(h)) == before == X.regular(os.lstat(name, dir_fd=fd)),
                 'file')
        return b
    dirs_seen.append(seen)
    return read


def consume(attempt, new_root, expected_primary, expected_supplement, cfg):
    import pwd
    import socket
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode and
         socket.gethostname() == 'newslab-server-241' and os.getuid() == os.geteuid() == X.UID and
         pwd.getpwuid(X.UID).pw_name == 'thsxw', 'host')
    orig_root = '/home/thsxw/cl1330_ndp_t1_' + attempt
    need(re.fullmatch(re.escape(orig_root) + '_rejoin_r[0-9]{2}', new_root) is not None, 'rejoin root')
    from contextlib import ExitStack
    with ExitStack() as stack:
        seen, identities = [], set()
        read_new = reader(stack, new_root, NEW_REQUIRED, NEW_OPTIONAL, seen, identities)
        read_orig = reader(stack, orig_root, ORIG_REQUIRED, ORIG_OPTIONAL, seen, identities)
        result = project(read_new, read_orig, expected_primary, expected_supplement, cfg, attempt)
        need(seen[0] == set(NEW_REQUIRED + NEW_OPTIONAL) and seen[1] == set(ORIG_REQUIRED + ORIG_OPTIONAL), 'path')
        return result


def run(attempt, new_root, expected_primary, expected_supplement, cfg, binding):
    field = 'schema'
    try:
        need(attempt == X.FORMAL or X.REHEARSAL.fullmatch(attempt), 'attempt')
        data = consume(attempt, new_root, expected_primary, expected_supplement, cfg)
        out = canon(dict(extraction=attempt + '-ndpx4-r1', attempt=attempt, rejoin_root=new_root, binding=binding,
                         groups=X.short(data)))
        need(len(out) <= CAP, 'size')
    except Hold as e:
        field = e.args[0]
    except Exception as e:
        import traceback
        frames = traceback.extract_tb(e.__traceback__)
        field = 'exception %s at %s' % (type(e).__name__, ' < '.join(
            '%s:%d %s' % (os.path.basename(f.filename), f.lineno, f.name) for f in reversed(frames[-4:])))
    else:
        if attempt == X.FORMAL:
            sys.stdout.buffer.write(b'NDPX ' + out + b'\n')
        else:
            # rehearsal: no value is printed, only the size, the digest and the shape (keys and counts)
            sys.stdout.buffer.write(('NDPX_STATUS %d %s\n' % (len(out), sha(out))).encode('ascii'))
            ext = data['extension']
            shape = dict(top=sorted(data), pairs={k: dict(cl168=len(v['cl168'].get('rows', {})),
                                                          cl176=len(v['cl176'].get('rows', {})),
                                                          cl176_status=v['cl176'].get('status', 'complete'),
                                                          item11=sorted(v['item11']) if type(v['item11']) is dict
                                                          else None) for k, v in ext['pairs'].items()},
                         ordinary=sorted(ext['ordinary']), supplement=sorted(data['supplement']),
                         supplement_cells=sorted({len(r) for r in data['supplement'].values()}),
                         census={k: sorted(v) for k, v in data['census'].items()},
                         projection_seed={k: None if v is None else sorted(v) for k, v in data['projection_seed'].items()})
            sys.stdout.buffer.write(('NDPX_SHAPE %s\n' % json.dumps(shape, sort_keys=True)).encode('ascii'))
        return 0
    sys.stdout.buffer.write(b'HOLD ' + field.encode('ascii', 'backslashreplace') + b'\n')
    return 1


if __name__ == '__main__':
    a = sys.argv[1:]
    need(len(a) == 6, 'usage')
    sys.exit(run(*a))
