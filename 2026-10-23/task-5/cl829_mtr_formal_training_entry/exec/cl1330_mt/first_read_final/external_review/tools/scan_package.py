"""Read-only pre-send scan of a consultation packet. usage: scan_package.py <file> [<file> ...]
Exit 1 if a stop category has a hit in the first file. Sends nothing, changes nothing."""
import hashlib, re, sys
from pathlib import Path
IP = r'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.]*\d)'
STOP = {
 'server address (IPv4, any neighbour)': re.compile(IP),
 'server path': re.compile(r'(?<![\w.\]])/(?:home|mnt|data\d*|ssd\d*|raid\d*|root|srv|media|nas)/'),
 'account': re.compile(r'thsxw|12254|yatming|C:\\Users|[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}(?![\w])', re.I),
 'key': re.compile(r'(?<![A-Za-z])sk-[A-Za-z0-9_-]{16,}|gh[pousr]_\w{20,}|hf_\w{20,}|AKIA\w{12,}|AIza\w{20,}|OPENAI_API_KEY|Bearer |password\s*[:=]|BEGIN [A-Z ]*PRIVATE KEY', re.I),
 'scenario or window id followed by a number': re.compile(r'(?:scenario_id|window_id|scene_id|\bwid)\s*[=:]\s*\S*\d', re.I),
}
OLD = re.compile(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b')  # the IPv4 rule in build_question.py
def scan(text):
    return {k: [(i, m.group()) for i, l in enumerate(text.split('\n'), 1) for m in r.finditer(l)] for k, r in STOP.items()}
# self test: planted single violations must hit exactly their own category, clean text must not
plant = ['x_10.0.0.9\\y', 'see /home/a/b', 'user C:\\Users\\q', 'sk-' + 'A' * 24, 'window_id=77']
for k, p in zip(STOP, plant):
    got = [c for c, h in scan(p).items() if h]
    print('selftest', k, '| observed', got, '| expected', [k], '|', 'OK' if got == [k] else 'FAIL')
got = [c for c, h in scan('W4 0.588 [0.203, 0.962]; T5 task-5\\cl989_x; Torch 2.11.0').items() if h]
print('selftest clean | observed', got, '| expected [] |', 'OK' if not got else 'FAIL')
rc = 0
for n, name in enumerate(sys.argv[1:]):
    raw = Path(name).read_bytes(); text = raw.decode('utf-8'); lines = text.split('\n')
    print('\nFILE', name, 'bytes', len(raw), 'lines', len(lines) - 1, 'sha256', hashlib.sha256(raw).hexdigest())
    for k, h in scan(text).items():
        print(' ', k, '| observed', len(h), '| expected 0 |', 'HIT' if h else 'none')
        if h and n == 0: rc = 1
        for i, v in h: print('     line', i, repr(v), '|', lines[i - 1][:110])
    print('  IPv4 found by the build script rule:', len(OLD.findall(text)), '| by this rule:', len(re.findall(IP, text)))
print('\nRESULT', 'STOP: do not send' if rc else 'CLEAN'); sys.exit(rc)
