"""Classify one 3.1b send from the wrapper's saved records.  The wrapper's own exit code says nothing about the remote result.

A verdict needs all of: wrapper exit 0; exactly one trailer; meta of that number with the same request SHA as the script; stdout SHA
as recorded; exactly one RESULT line; and that line's word agreeing with the remote rc.  Anything else is ERROR, with no resend.

usage: python -I -B classify_31b.py SCRIPT WRAPPER_OUTPUT WRAPPER_RC"""
import hashlib, json, re, sys

script, output, local_rc = sys.argv[1:]
PB = 'D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/'
CODES = {'NOT_COMPARED': 4, 'PRESENT': 11, 'ERROR': 20}


def rd(p):
    with open(p, 'rb') as f:
        return f.read()


def decide():
    if local_rc != '0':
        return 'ERROR', 'wrapper exit %s: nothing more is sent' % local_rc
    trailer = re.findall(r'^\[ssh_log\] #(\d+) host=(\S+) rc=(\S+?)\r?$', rd(output).decode('utf-8', 'replace'), re.M)
    if len(trailer) != 1 or trailer[0][1] != '10.4.42.241':
        return 'ERROR', 'trailer lines: %r' % (trailer,)
    n, host, rc = trailer[0]
    d = PB + '%04d_%s/' % (int(n), host)
    meta = json.loads(rd(d + 'meta.json').decode('utf-8'))
    print('ssh_log', n, 'start', meta['start'], 'end', meta['end'], 'remote_rc', meta['rc'])
    stdout = rd(d + 'stdout.txt')
    if meta['request_sha256'] != hashlib.sha256(rd(script)).hexdigest():
        return 'ERROR', 'request differs from the script'
    if meta['stdout_sha256'] != hashlib.sha256(stdout).hexdigest() or str(meta['rc']) != rc:
        return 'ERROR', 'saved stdout or rc differs from meta'
    words = re.findall(r'^RESULT (\w+)', stdout.decode('utf-8', 'replace'), re.M)
    if len(words) != 1 or CODES.get(words[0]) != meta['rc']:
        return 'ERROR', 'RESULT %r does not agree with rc %r' % (words, meta['rc'])
    return words[0], 'ok'


try:
    word, why = decide()
except Exception as e:
    word, why = 'ERROR', repr(e)
print('CLASSIFIED %s (%s)' % (word, why))
sys.exit(CODES[word])
