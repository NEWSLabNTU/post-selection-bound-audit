"""CL565 T: citation check of the three final tables.  Read-only; writes nothing (the caller redirects stdout).
usage: python -B checks/s19_verify_final_tables_v1.py

Reads records/s19_count_table_final.md, records/s19_step_table_final.md, records/s19_prereqs_final.md and the files they cite, nothing
else.  A citation is a backticked span path:N or path:A-B, the path relative to cl471_wayformer_training (..\\ is the task root).
Checks, line by line (a table row or a bullet is one line):
  1. the cited file exists under the task root, and the line or range lies within it (1 <= A <= B <= number of lines);
  2. every guillemet-quoted fragment occurs on the line or range of the citation that comes last before it on the same line;
  3. a fragment with no citation before it on its line, or a line whose opening and closing guillemets do not pair, is a difference.
Backtick spans that are not path:N are ignored.  A fragment inside guillemets is consumed whole, so backticks inside it do not pair
with others.  Prints one CITE line per citation, a DIFF line per difference, and last:
FINAL_TABLES citations=N fragments=M differences=K
Exit 0 when K is 0, else 1."""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
H = pathlib.Path(__file__).resolve().parent.parent
ROOT = H.parent
FILES = ['records/s19_count_table_final.md', 'records/s19_step_table_final.md', 'records/s19_prereqs_final.md']
OPEN, CLOSE = '«', '»'
TOKEN = re.compile(OPEN + '([^' + OPEN + CLOSE + ']*)' + CLOSE + '|`([^`]*)`')
CITE = re.compile(r'^(\S+?):(\d+)(?:-(\d+))?$')
cache = {}
cited_files = {}
n_cite, n_frag, diffs = 0, 0, []


def load(rel):
    """rel -> (status, lines); status OK, OUTSIDE (not under the task root, not read) or NOFILE."""
    if rel in cache:
        return cache[rel]
    p = (H / rel.replace('\\', '/')).resolve()
    try:
        p.relative_to(ROOT)
    except ValueError:
        cache[rel] = ('OUTSIDE', None)
        return cache[rel]
    if not p.is_file():
        cache[rel] = ('NOFILE', None)
        return cache[rel]
    data = p.read_bytes()
    cited_files[str(p)] = hashlib.sha256(data).hexdigest()
    rows = data.decode('utf-8', errors='replace').split('\n')
    if rows and rows[-1] == '':
        rows.pop()
    cache[rel] = ('OK', [r.rstrip('\r') for r in rows])
    return cache[rel]


def diff(where, what):
    diffs.append('%s %s' % (where, what))
    print('DIFF %s %s' % (where, what))


for name in FILES:
    path = H / name
    data = path.read_bytes()
    print('TABLE %s sha256=%s' % (name, hashlib.sha256(data).hexdigest()))
    for no, line in enumerate(data.decode('utf-8').split('\n'), 1):
        line = line.rstrip('\r')
        where = '%s:%d' % (name, no)
        found = TOKEN.findall(line)
        if line.count(OPEN) != line.count(CLOSE) or line.count(OPEN) != sum(1 for f, _ in found if f or not _ and False) + \
                len([1 for m in TOKEN.finditer(line) if m.group(0).startswith(OPEN)]) - sum(1 for f, _ in found if f or not _ and False):
            diff(where, 'guillemets do not pair: %d opening, %d closing' % (line.count(OPEN), line.count(CLOSE)))
        current = None  # (label, status, text of the cited line or range, fragment results)
        pending = []

        def close(cur):
            global n_cite
            if cur is None:
                return
            label, status, results = cur
            n_cite += 1
            ok = sum(1 for r in results if r)
            print('CITE %s %s %s fragments=%d ok=%d' % (where, label, status, len(results), ok))

        for m in TOKEN.finditer(line):
            frag, span = m.group(1), m.group(2)
            if m.group(0).startswith(OPEN):
                n_frag += 1
                if current is None:
                    diff(where, 'fragment with no citation before it: %s%s%s' % (OPEN, frag, CLOSE))
                    continue
                label, status, results, text = current
                hit = status == 'OK' and frag in text
                results.append(hit)
                if not hit:
                    diff(where, 'fragment not on %s (%s): %s%s%s' % (label, status, OPEN, frag, CLOSE))
                continue
            c = CITE.match(span)
            if not c:
                continue
            if current is not None:
                close(current[:3])
            rel, a = c.group(1), int(c.group(2))
            b = int(c.group(3)) if c.group(3) else a
            label = '%s:%d' % (rel, a) if a == b else '%s:%d-%d' % (rel, a, b)
            status, rows = load(rel)
            text = ''
            if status == 'OK':
                if not (1 <= a <= b <= len(rows)):
                    status = 'RANGE(n=%d)' % len(rows)
                else:
                    text = '\n'.join(rows[a - 1:b])
            if status != 'OK':
                diff(where, 'citation %s: %s' % (label, status))
            current = (label, status, [], text)
        if current is not None:
            close(current[:3])

for p, h in sorted(cited_files.items()):
    print('SOURCE %s sha256=%s' % (p, h))
print('FINAL_TABLES citations=%d fragments=%d differences=%d' % (n_cite, n_frag, len(diffs)))
sys.exit(1 if diffs else 0)
