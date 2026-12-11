# CL992-S3 phase B: the 13 entry files on 142 (/home/thsxw/wf_train/entry, sha256sum lines of wrapper log #2176)
# against entry_code_sha256 of the 142 baseline config (wrapper log #2164, the "entry_code_sha256" block) and against
# the PC copy T5\cl471_wayformer_training\entry (hashed here).  Acceptance 7ff9cd05 S3 and section 4 item 17 ask that
# the 142 files are hashed on 142 before use.  Prints every observed value beside the compared one; exit 0 when all 13
# agree on all three sides, 3 otherwise.
# Usage: python -I -B compare_entry_142.py LOG2176_STDOUT LOG2164_STDOUT PC_ENTRY_DIR OUT
import hashlib, json, os, re, sys

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def main(log2176, log2164, pcdir, out):
    lines = open(log2176, encoding='utf-8').read().splitlines()
    i = lines.index('=== entry sha256')
    server = {}
    for ln in lines[i + 1:]:
        m = re.fullmatch(r'([0-9a-f]{64})  (\S+\.py)', ln)
        if not m:
            break
        server[m.group(2)] = m.group(1)
    text = open(log2164, encoding='utf-8').read().splitlines()
    j = next(k for k, ln in enumerate(text) if ln.strip() == '"entry_code_sha256": {')
    config = {}
    for ln in text[j + 2:]:
        m = re.fullmatch(r'\s*"(\S+\.py)": "([0-9a-f]{64})",?', ln)
        if not m:
            break
        config[m.group(1)] = m.group(2)
    pc = {n: sha(os.path.join(pcdir, n)) for n in sorted(os.listdir(pcdir)) if n.endswith('.py')}
    names = sorted(set(server) | set(config) | set(pc))
    rows, bad = [], 0
    for n in names:
        ok = server.get(n) is not None and server.get(n) == config.get(n) == pc.get(n)
        bad += not ok
        rows.append(dict(name=n, server_142=server.get(n), config_2164=config.get(n), pc_copy=pc.get(n), equal=ok))
    res = dict(files=len(names), server_count=len(server), config_count=len(config), pc_count=len(pc), unequal=bad,
               status='PASS' if bad == 0 and len(names) == 13 else 'FAIL', rows=rows)
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(res, indent=1, sort_keys=True) + '\n')
    for r in rows:
        print(r['name'], r['server_142'], r['config_2164'], r['pc_copy'], r['equal'])
    print('files', len(names), 'server', len(server), 'config', len(config), 'pc', len(pc), 'unequal', bad, res['status'])
    return 0 if res['status'] == 'PASS' else 3

if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:5]))
