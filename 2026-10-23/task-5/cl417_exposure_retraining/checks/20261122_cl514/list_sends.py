"""CL417 correction note 3.2 and CL514 section 5: what was sent to the servers through the retired runner, and what was sent in encoded form.

Reads the session record, the runner's evidence folders, the sent script files (matched by SHA) and this session's own ssh_log requests.
Uses the DENY and RM rules of the original ssh_log.py, imported from that file (SHA bound).  Sends nothing.
Output: SUMMARY.txt, RUNNER_SCRIPTS.txt (every line sent; an encoded body is replaced by bytes and SHA, its plain text follows),
        ENCODED_TRANSFERS.txt (per encoded file: its plain-text hits, verbatim).

usage: python -I -B list_sends.py NEW_OUT_DIR"""
import base64, collections, glob, hashlib, importlib.util, json, os, re, sys

out = sys.argv[1]
T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
PB = T5 + 'cl131_post_seed2_tools/phase_b/'
J = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/8b03a9f6-435a-4847-995f-d13142dfcada.jsonl'
sha = lambda b: hashlib.sha256(b).hexdigest()


def rd(p):
    with open(p, 'rb') as f:
        return f.read()


if sha(rd(PB + 'ssh_log.py')) != 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2':
    sys.exit('STOP: ssh_log.py differs')
spec = importlib.util.spec_from_file_location('ssh_log', PB + 'ssh_log.py')
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
EFFECT = re.compile(r"rmtree|os\.(remove|unlink|rmdir|replace|rename|kill|killpg|truncate)\b|send_signal|\.terminate\(|\.kill\(|SIGTERM|SIGKILL"
                    r"|\brm\b|\brmdir\b|\bunlink\b|\bmv\b|\bln\s+-[a-z]*f|\btruncate\b|\bsudo\b|\bchmod\b|open\([^)]*,\s*['\"][wa]")


def deny(text, allow_term=False):
    """The wrapper's own decision on this text."""
    checked = re.sub(r'kill -TERM "\$p"', '', text) if allow_term else text
    why = ['denied word: %s' % w for w in sorted(set(m.group(0) for m in W.DENY.finditer(checked)))]
    for m in W.RM.findall(text):
        if not all(any(t.startswith(p) for p in W.ALLOWED_RM) for t in m.split()[1:] if not t.startswith('-')):
            why.append('rm outside CL131 dirs: %s' % m[:120])
    return sorted(set(why))


def line_hits(text):
    rows = []
    for i, ln in enumerate(text.split('\n'), 1):
        if deny(ln):
            rows.append('    DENY   %5d | %s' % (i, ln[:240]))
        elif EFFECT.search(ln):
            rows.append('    EFFECT %5d | %s' % (i, ln[:240]))
    return rows


B64 = re.compile(r'base64 -d[^\n]*<<[ ]*[\'"]?(\w+)[\'"]?[^\n]*\n(.*?)^\1$', re.S | re.M)
HEX = re.compile(r"bytes\.fromhex\('([0-9a-f]+)'\)\np = ('[^'\n]*')")
B64PY = re.compile(r"b64decode\(\s*b?['\"]([A-Za-z0-9+/=\n]{80,})['\"]")


def payloads(text):
    found = []
    for m in B64.finditer(text):
        head = text[m.start():text.index('\n', m.start())]
        found.append(('base64', head.strip()[:150], m.span(2), base64.b64decode(m.group(2))))
    for m in HEX.finditer(text):
        found.append(('hex', m.group(2), m.span(1), bytes.fromhex(m.group(1))))
    for m in B64PY.finditer(text):
        found.append(('base64-python', 'literal', m.span(1), base64.b64decode(m.group(1))))
    return sorted(found, key=lambda x: x[2])


def as_text(b):
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        return None
    return t if '\0' not in t else None


def shown(text, found):
    s, at = '', 0
    for kind, label, (a, b), data in found:
        s += text[at:a] + '<%s body: %d bytes, sha256 %s>\n' % (kind, len(data), sha(data))
        at = b
    return s + text[at:]


calls, results = [], {}
for no, raw in enumerate(rd(J).decode('utf-8', 'replace').split('\n'), 1):
    try:
        rec = json.loads(raw)
    except ValueError:
        continue
    content = (rec.get('message') or {}).get('content') if isinstance(rec, dict) else None
    for c in content if isinstance(content, list) else ():
        if not isinstance(c, dict):
            continue
        if c.get('type') == 'tool_use' and c.get('name') in ('Bash', 'PowerShell'):
            calls.append((no, rec.get('timestamp'), c['id'], (c.get('input') or {}).get('command', '')))
        elif c.get('type') == 'tool_result':
            body = c.get('content')
            results[c.get('tool_use_id')] = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)

by_sha = {}
for p in sorted(glob.glob(C + 'launch/**/*.sh', recursive=True)):
    by_sha.setdefault(sha(rd(p)), p)

S, R, E = [], [], []
S.append('script_sha256 %s' % sha(rd(__file__)))
S.append('## A. tool calls that invoke the runner')
INVOKE = re.compile(r'\bpython[0-9.]*(?:\s+-\w)*\s+(?:\S*[/\\])?run_start_241\.py\s+([a-z0-9-]+)')
EDIT = re.compile(r"p\s*=\s*'run_start_241\.py'|['\"]run_start_241\.py['\"]\s*,\s*['\"]w")
invoked = 0
for no, ts, cid, cmd in calls:
    for m in INVOKE.finditer(cmd):
        invoked += 1
        res = re.search(r'10\.4\.42\.241 %s: [^\n"\\]+|STOP: [^\n"\\]{0,160}|usage: run_start' % re.escape(m.group(1)), results.get(cid, ''))
        S.append('L%d utc=%s target=%s edits_runner_in_same_call=%s result=%s' % (no, ts, m.group(1), bool(EDIT.search(cmd[:m.start()])), res.group(0) if res else '<none in tool result>'))
S.append('runner invocations found: %d' % invoked)

S.append('')
S.append('## B. sends recorded by the runner, and the wrapper decision on each')
evidence = []
for p in glob.glob(C + 'evidence/start_*/run_record.json'):
    d = json.loads(rd(p).decode('utf-8'))
    d['dir'] = os.path.basename(os.path.dirname(p))
    evidence.append(d)
evidence.sort(key=lambda d: d['start'])
tot = collections.Counter()
for k, d in enumerate(evidence, 1):
    path = by_sha.get(d['script_sha256'])
    S.append('%02d %s start=%s end=%s rc=%s script=%s sha=%s' % (k, d['dir'], d['start'], d['end'], d['rc'], path.replace(C, '') if path else '<sent bytes not found>', d['script_sha256']))
    if not path:
        tot['bytes_not_found'] += 1
        continue
    text = rd(path).decode('utf-8', 'replace')
    found = payloads(text)
    why, why_term = deny(text), deny(text, True)
    inner = []
    for kind, label, span, data in found:
        t = as_text(data)
        if t is not None and deny(t):
            inner.append(label)
    tot['sends'] += 1
    tot['refused_as_sent'] += bool(why)
    tot['refused_with_allow_term_own'] += bool(why_term)
    tot['refused_in_plain_text_of_encoded_body'] += bool(inner)
    S.append('    as sent: %s' % ('REFUSED ' + '; '.join(why) if why else 'not refused'))
    S.append('    with --allow-term-own: %s' % ('REFUSED ' + '; '.join(why_term) if why_term else 'not refused'))
    S.append('    encoded bodies: %d; their plain text would be refused for: %s' % (len(found), inner or 'none'))
    R.append('######## %02d %s %s sha=%s' % (k, d['dir'], d['start'], d['script_sha256']))
    R += ['%5d%s %s' % (i, ' R' if deny(ln) else '  ', ln) for i, ln in enumerate(shown(text, found).split('\n'), 1)]
    R.append('  -- deny and effect lines of the plain text of encoded bodies')
    for kind, label, span, data in found:
        t = as_text(data)
        hits = line_hits(t) if t is not None else ['    (binary: not scanned as text)']
        if hits:
            R.append('  body %s bytes=%d sha=%s' % (label, len(data), sha(data)))
            R += hits
S.append('totals %s' % dict(tot))

S.append('')
S.append('## C. encoded bodies in this session\'s ssh_log requests')
nums = {}
for no, ts, cid, cmd in calls:
    for m in re.finditer(r'\[ssh_log\] #(\d+) host=([0-9.]+)', results.get(cid, '')):
        nums.setdefault((int(m.group(1)), m.group(2)), no)
enc = collections.Counter(scanned=0)
for (n, host), no in sorted(nums.items()):
    p = PB + 'ssh_log/%04d_%s/' % (n, host)
    if not os.path.exists(p + 'request.txt'):
        enc['request_missing'] += 1
        S.append('  #%d: request file missing' % n)
        continue
    text = rd(p + 'request.txt').decode('utf-8', 'replace').replace('\r\n', '\n')
    enc['scanned'] += 1
    found = payloads(text)
    other = [w for w in ('fromhex', 'base64', 'b64decode', 'xxd', 'openssl enc', 'gunzip', 'zlib') if w in text]
    if not found and not other:
        continue
    meta = json.loads(rd(p + 'meta.json').decode('utf-8')) if os.path.exists(p + 'meta.json') else {}
    S.append('  #%d host=%s start=%s rc=%s first_seen_L%d bodies=%d encoding_words=%s' % (n, host, meta.get('start'), meta.get('rc'), no, len(found), other))
    enc['requests_with_bodies'] += bool(found)
    for kind, label, span, data in found:
        enc['bodies'] += 1
        t = as_text(data)
        why = deny(t) if t is not None else ['binary: not scanned as text']
        enc['bodies_whose_plain_text_is_refused'] += bool(t is not None and why)
        S.append('      %s %s bytes=%d sha=%s plain_text: %s' % (kind, label, len(data), sha(data), '; '.join(why) if why else 'not refused'))
        E.append('######## ssh_log #%d %s %s sha=%s' % (n, kind, label, sha(data)))
        E += line_hits(t) if t is not None else ['    (binary: not scanned as text)']
S.append('totals %s; requests come from the numbers printed in this session\'s tool results' % dict(enc))

S.append('')
S.append('## D. tool results showing a refusal or a denial')
REF = re.compile(r'REFUSED: denied word|REFUSED: rm outside[^\n"]{0,100}|REFUSED host|Permission for this action was denied[^\n]{0,130}')
for no, ts, cid, cmd in calls:
    r = results.get(cid, '')
    if 'def main()' in r or 'ALLOWED_RM' in r:
        continue  # a listing of the wrapper's own source
    for m in REF.finditer(r):
        S.append('  L%d utc=%s %s | %s' % (no, ts, m.group(0), ' '.join(cmd.split())[:150]))
S.append('listing_end')

os.makedirs(out)
for name, body in (('SUMMARY.txt', S), ('RUNNER_SCRIPTS.txt', R), ('ENCODED_TRANSFERS.txt', E)):
    with open(os.path.join(out, name), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(body) + '\n')
