"""CL612: parse the saved standard output of query_sources_cl612_241.sh.  Rebuilds every printed file byte for byte under OUT_TREE
(lib/<path under purelib>, unitraj/<path under unitraj_root>, record/<pkg>/RECORD), checks each rebuilt file's SHA-256 against the
SHA the server printed, and reports, observed beside expected, the bound-digest verdicts.  Writes new files only.

Exit 0: every file rebuilt equals the server's SHA, no bound MISMATCH, R_BEGIN and R_END present; 10: a bound MISMATCH (stop and report,
ANSWER_CL612_Q1_SOURCES.md item 4); 40: incomplete or a rebuilt file differs from the printed SHA.

usage: python -I -B parse_source_query_cl612.py STDOUT_FILE OUT_TREE"""
import hashlib, os, re, sys

path, tree = sys.argv[1:3]
raw = open(path, 'rb').read()
MARK = b'@@CL612@@'
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
complete = b'\nR_BEGIN ' in b'\n' + raw and re.search(rb'^R_END\|', raw, re.M) is not None
os.makedirs(tree)
pos, counts, bad_rebuild, mismatch, files = 0, {}, [], [], []
pat = re.compile(rb'^F_BEGIN\|([^|]*)\|([^|]*)\|observed=bytes (\d+) sha256 ([0-9a-f]{64})\|expected=([^|]*)\|(\w+)\|trailing_newline=(yes|no)\n', re.M)
for m in pat.finditer(raw):
    label, rpath, size, got, exp, verdict, tnl = [x.decode('utf-8') for x in m.groups()]
    start = m.end()
    if not raw.startswith(MARK + b'BEGIN\n', start):
        bad_rebuild.append((label, 'no begin marker'))
        continue
    body_start = start + len(MARK + b'BEGIN\n')
    end = raw.find(b'\n' + MARK + b'END\n', body_start - 1)
    if end < 0:
        bad_rebuild.append((label, 'no end marker'))
        continue
    data = raw[body_start:end + 1]  # includes the final newline the server printed
    if tnl == 'no':
        data = data[:-1]
    ok = len(data) == int(size) and hashlib.sha256(data).hexdigest() == got
    kind, rel = label.split(':', 1)
    out = os.path.join(tree, kind, rel if kind != 'record' else os.path.join(rel, 'RECORD'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'xb') as f:
        f.write(data)
    counts[verdict] = counts.get(verdict, 0) + 1
    files.append((label, verdict, got, exp))
    if not ok:
        bad_rebuild.append((label, 'rebuilt bytes %d sha256 %s, printed %s %s' % (len(data), hashlib.sha256(data).hexdigest(), size, got)))
    if verdict == 'MISMATCH':
        mismatch.append((label, got, exp))
absent = [ln.decode('utf-8', 'replace') for ln in raw.split(b'\n') if ln.startswith(b'F_ABSENT|')]
for ln in raw.split(b'\n'):
    if ln.startswith((b'R_PY|', b'R_VERSIONS|', b'R_NVSMI_RC=', b'T_RECORD|', b'R_END|')):
        print('RECORD %s' % ln.decode('utf-8', 'replace'))
for label, verdict, got, exp in files:
    print('FILE %s | observed=%s | expected=%s | %s' % (label, got, exp, verdict))
for ln in absent:
    print('ABSENT %s' % ln)
for ln in raw.split(b'\n'):
    if ln.startswith(b'T_RECORD_LINE|'):
        print('TORCH_RECORD %s' % ln.decode('utf-8', 'replace')[len('T_RECORD_LINE|'):])
for label, why in bad_rebuild:
    print('REBUILD_FAIL %s %s' % (label, why))
for label, got, exp in mismatch:
    print('BOUND_MISMATCH %s observed=%s expected=%s' % (label, got, exp))
print('SUMMARY rebuilt=%d verdicts=%s absent=%d rebuild_failures=%d bound_mismatches=%d complete=%s' % (
    len(files), sorted(counts.items()), len(absent), len(bad_rebuild), len(mismatch), complete))
sys.exit(40 if (not complete or bad_rebuild) else (10 if mismatch else 0))
