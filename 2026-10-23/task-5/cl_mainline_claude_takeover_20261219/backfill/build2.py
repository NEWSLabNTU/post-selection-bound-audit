# -*- coding: utf-8 -*-
"""Result-style back-fill blocks (inserted under an H section or under the unclassified list).
DSL: '#L text' lines form a group closed by one '#S path[@lines] ; path[@lines]' line (optional '#A token | reason' before it).
Every time / number / hex / quote token of every line in the group must appear in the cited LINES of at least one source
(the whole file when no @lines is given). Output per group: its lines, then for each source
'D:\\Codex\\2026-10-23\\task-5\\path:lines' and 'SHA256  <UPPERCASE>'. SHA-256 values are computed here."""
import sys, os, re, hashlib
import build_backfill as B
T5 = B.T5; HERE = B.HERE
def lines_of(rel, spec):
    raw = open(os.path.join(T5, rel), 'rb').read().decode('utf-8', 'replace').split('\n')
    if not spec: return B.norm('\n'.join(raw)), None
    keep, shown = [], []
    for part in spec.split(','):
        a, _, b = part.partition('-'); a = int(a); b = int(b or a)
        if not (1 <= a <= b <= len(raw)): raise SystemExit('line range out of file: %s@%s (file has %d lines)' % (rel, part, len(raw)))
        keep += raw[a-1:b]; shown.append('%d–%d' % (a, b) if b > a else '%d' % a)
    return B.norm('\n'.join(keep)), '、'.join(shown)
def parse(path):
    groups, cur = [], {'lines': [], 'allow': [], 'src': None}
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#L '): cur['lines'].append(ln[3:])
        elif ln.startswith('#A '): cur['allow'].append(ln[3:].split('|')[0].strip())
        elif ln.startswith('#S '):
            cur['src'] = [s.strip() for s in ln[3:].split(';') if s.strip()]
            groups.append(cur); cur = {'lines': [], 'allow': [], 'src': None}
        elif ln.strip() and not ln.startswith('##'): raise SystemExit('bad line: ' + ln[:60])
    if cur['lines']: raise SystemExit('group without #S: ' + cur['lines'][0][:40])
    return groups
def build(path):
    out, fails, ntok = [], [], 0
    for g in parse(path):
        texts, srcl = [], []
        for s in g['src']:
            rel, _, spec = s.partition('@')
            t, shown = lines_of(rel, spec)
            texts.append(t)
            sha = hashlib.sha256(open(os.path.join(T5, rel), 'rb').read()).hexdigest().upper()
            srcl.append(('D:\\Codex\\2026-10-23\\task-5\\' + rel.replace('/', '\\') + (':' + shown if shown else ''), sha))
        for L in g['lines']:
            for kind, tok in B.tokens(L):
                ntok += 1
                if tok in g['allow']: continue
                if not B.present(kind, tok, texts): fails.append((os.path.basename(path), L[:36], '%s not in cited lines: %s' % (kind, tok)))
            out.append(L)
        for p, sha in srcl:
            out.append(p); out.append('SHA256  ' + sha)
    return out, fails, ntok
if __name__ == '__main__':
    total = 0
    for f in sys.argv[1:]:
        out, fails, ntok = build(os.path.join(HERE, f))
        name = 'INSERT_' + f.replace('ENTRIES_', '')
        open(os.path.join(HERE, name), 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
        print(f, '->', name, 'paragraphs', len(out), 'tokens', ntok, 'fails', len(fails)); total += len(fails)
        for x in fails: print('FAIL', x)
    print('TOTAL FAILS', total)
