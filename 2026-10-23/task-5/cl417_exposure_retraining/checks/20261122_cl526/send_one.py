"""Send one saved script to 241 once, through the original ssh_log.py, and say from the wrapper's own saved records what happened.

rc 0: sent; remote rc 0; request and stdout SHAs agree.  rc 4: refused (stop, nothing is re-sent or reshaped).  rc 5: anything else (stop).
Before sending, the wrapper's own rules are applied to the plain text and the answer is printed.

usage: python -I -B send_one.py SCRIPT RECORD_PREFIX TIMEOUT_S"""
import hashlib, importlib.util, json, re, subprocess, sys

script, prefix, timeout = sys.argv[1:]
PB = 'D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/'
WRAPPER_SHA = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'


def rd(p):
    with open(p, 'rb') as f:
        return f.read()


sha = lambda b: hashlib.sha256(b).hexdigest()
if sha(rd(PB + 'ssh_log.py')) != WRAPPER_SHA:
    print('SEND STOP wrapper SHA')
    sys.exit(5)
spec = importlib.util.spec_from_file_location('ssh_log', PB + 'ssh_log.py')
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
data = rd(script)
text = data.decode('utf-8')
why = sorted(set('denied word: %s' % m.group(0) for m in W.DENY.finditer(text)))
for m in W.RM.findall(text):
    if not all(any(t.startswith(p) for p in W.ALLOWED_RM) for t in m.split()[1:] if not t.startswith('-')):
        why.append('rm outside CL131 dirs: %s' % m[:100])
if why:
    print('SEND STOP the wrapper would refuse this plain text: %s; not sent' % '; '.join(why))
    sys.exit(4)
print('PLAIN_TEXT_SCAN no deny or rm hit, bytes=%d sha256=%s' % (len(data), sha(data)))
with open(prefix + '.wrapper_output.txt', 'xb') as o, open(prefix + '.wrapper_stderr.txt', 'xb') as e:
    rc = subprocess.run([sys.executable, 'ssh_log.py', '10.4.42.241', '--script', script, '--timeout', timeout],
                        cwd=PB, stdin=subprocess.DEVNULL, stdout=o, stderr=e, timeout=int(timeout) + 120).returncode
out = rd(prefix + '.wrapper_output.txt').decode('utf-8', 'replace')
if any(ln.startswith('REFUSED') for ln in out.splitlines()):
    print('SEND STOP refused by the wrapper: %s' % out.strip()[:200])
    sys.exit(4)
trailer = re.findall(r'^\[ssh_log\] #(\d+) host=(10\.4\.42\.241) rc=(\S+?)\r?$', out, re.M)
if rc != 0 or len(trailer) != 1:
    print('SEND STOP wrapper rc=%s trailers=%d; not re-sent' % (rc, len(trailer)))
    sys.exit(5)
d = PB + 'ssh_log/%04d_%s/' % (int(trailer[0][0]), trailer[0][1])
meta = json.loads(rd(d + 'meta.json').decode('utf-8'))
stdout = rd(d + 'stdout.txt')
with open(prefix + '.stdout.txt', 'xb') as f:
    f.write(stdout)
ok = meta['request_sha256'] == sha(data) and meta['stdout_sha256'] == sha(stdout) and meta['rc'] == 0
print('SEND %s ssh_log=#%s start=%s end=%s remote_rc=%s' % ('OK' if ok else 'STOP', meta['n'], meta['start'], meta['end'], meta['rc']))
sys.exit(0 if ok else 5)
