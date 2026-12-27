# -*- coding: utf-8 -*-
"""Build the ledger back-fill text from ENTRIES_*.txt and check every entry against its cited sources.
Checks (mechanical): (1) each cited source exists; SHA-256 computed here, never typed;
(2) every time, number (>=3 digits or with a decimal point), hash prefix and every 「quote」 in an entry line
appears in at least one of the sources cited for that line. A pass means "the token is present in the cited file",
not that the sentence is right; the sentences were written from a full reading of the files."""
import sys, re, os, glob, hashlib, json
T5 = os.path.expanduser('~/mnt/task-5')
HERE = os.path.dirname(os.path.abspath(__file__))
def norm(s):
    s = s.replace('\u2212', '-').replace('\u2013', '-').replace('\uff0d', '-').replace('\u00a0', ' ')
    s = re.sub(r'\[[CN]\d+\]', '', s)
    s = s.replace('**', '').replace('\\', '')
    s = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', s)
    return s
def squeeze(s):
    return re.sub(r'[\s>*`]+', '', norm(s))
_cache = {}
def load(rel):
    if rel not in _cache:
        p = os.path.join(T5, rel)
        b = open(p, 'rb').read()
        _cache[rel] = (hashlib.sha256(b).hexdigest(), norm(b.decode('utf-8', 'replace')), len(b))
    return _cache[rel]
TIME = re.compile(r'(?<![\d:.])\d{1,2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?![\d:])')
NUM = re.compile(r'(?<![\w.#/-])[-+]?\d+(?:\.\d+)?(?![\w]|\.\d)')
HEX = re.compile(r'(?<![0-9a-f])[0-9a-f]{8,64}(?![0-9a-f])')
QUOTE = re.compile(r'「([^」]+)」')
NOHEX = re.compile(r'(?<![0-9A-Za-z])[0-9a-fA-F]{16,}(?![0-9A-Za-z])')
SKIPCTX = re.compile(r'(?:^|[^A-Za-z])(?:CL|第|HP|a|A|k\s?=|N|W|H|T|E|Q|K|B|S|F0-|Python)\s?$')
def tokens(line):
    t = norm(line)
    out = []
    for m in QUOTE.finditer(t):
        out.append(('quote', m.group(1)))
    t2 = QUOTE.sub(' ', t)
    for m in HEX.finditer(t2):
        if re.search(r'[a-f]', m.group(0)) and re.search(r'\d', m.group(0)):
            out.append(('hex', m.group(0)))
    t2 = HEX.sub(lambda m: ' ' if re.search(r'[a-f]', m.group(0)) and re.search(r'\d', m.group(0)) else m.group(0), t2)
    for m in TIME.finditer(t2):
        out.append(('time', m.group(0)))
    t3 = TIME.sub(' ', t2)
    t3 = re.sub(r'20\d\d[-/]\d{1,2}[-/]\d{1,2}', ' ', t3)
    t3 = re.sub(r'\d{1,2}\s*月\s*\d{1,2}\s*日', ' ', t3)
    t3 = re.sub(r'(?<!\d)\d{1,2}[-/]\d{1,2}(?![\d.])', ' ', t3)
    for m in NUM.finditer(t3):
        tok = m.group(0)
        digits = re.sub(r'\D', '', tok)
        if '.' not in tok and len(digits) < 3:
            continue
        if SKIPCTX.search(t3[max(0, m.start()-8):m.start()]):
            continue
        out.append(('num', tok.lstrip('+')))
    return out
def present(kind, tok, texts):
    if kind == 'quote':
        q = squeeze(tok)
        return any(q in squeeze(x) for x in texts)
    if kind == 'num':
        core = tok.lstrip('-')
        pat = re.compile(r'(?<![\d.])' + re.escape(core) + r'(?![\d]|\.\d)')
        return any(pat.search(NOHEX.sub(lambda m: ' ' if re.search('[a-fA-F]', m.group(0)) else m.group(0), x)) for x in texts)
    return any(tok in x for x in texts)
def parse(path):
    blocks, cur = [], None
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#H '):
            cur = {'header': ln[3:], 'lines': []}; blocks.append(cur)
        elif ln.startswith('#L '):
            cur['lines'].append({'text': ln[3:], 'src': [], 'allow': []})
        elif ln.startswith('#S '):
            cur['lines'][-1]['src'] += [s.strip() for s in ln[3:].split(';') if s.strip()]
        elif ln.startswith('#A '):   # tokens allowed without a source hit, with a reason: tok | reason
            cur['lines'][-1]['allow'].append(ln[3:].split('|')[0].strip())
        elif ln.strip():
            raise SystemExit('bad line in %s: %s' % (path, ln[:60]))
    return blocks
def main(files):
    fails, out, nlines, ntok, nsrc = [], [], 0, 0, set()
    for f in files:
        for b in parse(f):
            out.append(b['header'])
            srcs = []
            for L in b['lines']:
                nlines += 1
                if not L['src']:
                    fails.append((f, L['text'][:40], 'NO SOURCE'))
                texts = []
                for s in L['src']:
                    try:
                        texts.append(load(s)[1]); nsrc.add(s)
                        if s not in srcs: srcs.append(s)
                    except FileNotFoundError:
                        fails.append((f, L['text'][:40], 'MISSING FILE ' + s))
                for kind, tok in tokens(L['text']):
                    ntok += 1
                    if tok in L['allow']:
                        continue
                    if not present(kind, tok, texts):
                        fails.append((f, L['text'][:40], '%s not in sources: %s' % (kind, tok)))
                out.append(L['text'])
            for s in srcs:
                out.append('T5\\' + s.replace('/', '\\') + '  ' + load(s)[0])
            out.append('')
    return out, fails, nlines, ntok, len(nsrc)
if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(HERE, 'ENTRIES_*.txt')))
    out, fails, nlines, ntok, nsrc = main(files)
    open(os.path.join(HERE, 'BACKFILL_TEXT.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print('files', len(files), 'lines', nlines, 'tokens', ntok, 'sources', nsrc, 'fails', len(fails))
    for x in fails: print('FAIL', x)
