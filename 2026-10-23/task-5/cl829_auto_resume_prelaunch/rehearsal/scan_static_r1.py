"""CL829 auto-resume rehearsal, part 3: static scan of the supervisor and of the scripts that would be sent to 241.

usage: python -I -S -B scan_static_r1.py --build BUILD_ROOT --out NEW_DIR
1. AST scan of auto_resume_s06.py (the deploy payload bytes): no call that signals, deletes, renames, truncates or
   changes permissions; os.replace only inside replace_json; open() only with modes xb / rb / a; subprocess only in
   Host.card and Host.run_bash; no Path.write_text / write_bytes. Two must-fail mutants must be flagged.
2. The ssh_log.py wrapper's own DENY / RM patterns (module loaded by path, not run) on the exact bytes of each script
   in BUILD_ROOT/deploy, plus CRLF; the decoded base64 payloads are scanned as well (informational: the wrapper does
   not decode them, the server would run them).
"""
import argparse
import ast
import base64
import hashlib
import importlib.util
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
T5 = PKG.parent
WRAPPER = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
FORBIDDEN = {'kill', 'killpg', 'terminate', 'send_signal', 'unlink', 'remove', 'removedirs', 'rmdir', 'rmtree', 'move',
             'rename', 'renames', 'truncate', 'chmod', 'chown', 'lchown', 'symlink', 'link', 'system', 'popen', 'fork',
             'execv', 'execve', 'execvp', 'spawnv', 'spawnl', 'write_text', 'write_bytes', 'touch', 'abort', 'pidfd_send_signal'}
FORBIDDEN_IMPORTS = {'signal', 'ctypes', 'socket', 'urllib', 'http'}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def scan_source(src):
    tree = ast.parse(src)
    parents = {}
    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            parents[child] = node

    def where(node):
        names = []
        while node in parents:
            node = parents[node]
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                names.append(node.name)
        return '.'.join(reversed(names))
    findings, inventory = [], {'open': [], 'replace': [], 'subprocess': [], 'mkdir': []}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name.split('.')[0] for a in node.names] if isinstance(node, ast.Import) else [(node.module or '').split('.')[0]]
            for m in mods:
                if m in FORBIDDEN_IMPORTS:
                    findings.append(['forbidden import', m, node.lineno])
        if not isinstance(node, ast.Call):
            continue
        fn = node.func
        name = fn.attr if isinstance(fn, ast.Attribute) else getattr(fn, 'id', None)
        base = fn.value.id if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) else None
        if name in FORBIDDEN:
            findings.append(['forbidden call', name, node.lineno, where(node)])
        if name == 'replace' and base == 'os':
            inventory['replace'].append([node.lineno, where(node)])
            if where(node) != 'replace_json':
                findings.append(['os.replace outside replace_json', node.lineno, where(node)])
        if name == 'open':
            mode = None
            if len(node.args) > 1 and isinstance(node.args[1], ast.Constant):
                mode = node.args[1].value
            elif base is None and len(node.args) == 1 and not node.keywords:
                mode = 'r (default)'
            for kw in node.keywords:
                if kw.arg == 'mode' and isinstance(kw.value, ast.Constant):
                    mode = kw.value.value
            if isinstance(fn, ast.Attribute) and not node.args and not any(kw.arg == 'mode' for kw in node.keywords):
                mode = 'r (default)'
            if isinstance(fn, ast.Attribute) and node.args and isinstance(node.args[0], ast.Constant):
                mode = node.args[0].value
            inventory['open'].append([node.lineno, where(node), mode])
            if mode not in ('xb', 'rb', 'a', 'r (default)'):
                findings.append(['open mode not in xb/rb/a/r', mode, node.lineno, where(node)])
        if base == 'subprocess':
            inventory['subprocess'].append([node.lineno, where(node), name])
            if where(node) not in ('Host.card', 'Host.run_bash'):
                findings.append(['subprocess outside Host.card / Host.run_bash', name, node.lineno, where(node)])
        if name == 'mkdir':
            inventory['mkdir'].append([node.lineno, where(node)])
    return findings, inventory


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--build', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    build, out = Path(a.build), Path(a.out)
    out.mkdir(parents=True, exist_ok=False)
    spec = importlib.util.spec_from_file_location('ssh_log_patterns', str(WRAPPER))
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    deploy_text = (build / 'deploy/deploy_auto_resume_r1.sh').read_text(encoding='utf-8')
    files = ast.literal_eval([l for l in deploy_text.split('\n') if l.startswith('files=')][0][len('files='):])
    src = base64.b64decode(files['auto_resume_s06.py'])
    res = {'wrapper_sha256': sha(WRAPPER.read_bytes()), 'supervisor_sha256': sha(src),
           'supervisor_equals_code': sha(src) == sha((PKG / 'code/auto_resume_s06.py').read_bytes())}
    findings, inventory = scan_source(src.decode('utf-8'))
    res['supervisor_findings'] = findings
    res['supervisor_inventory'] = inventory
    text = src.decode('utf-8')
    mutants = {'os.kill inserted': text.replace('def utc():', 'def utc():\n    os.kill(1, 0)', 1),
               "open(..., 'w') inserted": text.replace('def utc():', "def utc():\n    open('/tmp/x', 'w')", 1)}
    res['mutants_flagged'] = dict((k, bool(scan_source(v)[0])) for k, v in mutants.items())
    sends = {}
    for path in sorted((build / 'deploy').glob('*.sh')):
        raw = path.read_bytes()
        body = raw.decode('utf-8')
        deny = sorted(set(m.group(0) for m in wrapper.DENY.finditer(body)))
        rm = [m.group(0) for m in wrapper.RM.finditer(body) if not any(p in m.group(0) for p in wrapper.ALLOWED_RM)]
        decoded_hits = {}
        for blob in re.findall(r"[A-Za-z0-9+/=]{200,}", body):
            try:
                inner = base64.b64decode(blob, validate=True)
            except Exception:
                continue
            for sub in [inner] + [base64.b64decode(v) for v in re.findall(rb'"([A-Za-z0-9+/=]{200,})"', inner)]:
                hits = sorted(set(m.group(0) for m in wrapper.DENY.finditer(sub.decode('utf-8', 'replace'))))
                if hits:
                    decoded_hits[sha(sub)[:16]] = hits
        sends[path.name] = {'sha256': sha(raw), 'deny': deny, 'rm': rm, 'crlf': b'\r\n' in raw, 'decoded_payload_deny': decoded_hits}
        print('%s %s deny=%s rm=%s crlf=%s decoded_deny=%s' % (sha(raw), path.name, deny, rm, b'\r\n' in raw, decoded_hits))
    res['send_scripts'] = sends
    ok = (res['supervisor_equals_code'] and not findings and all(res['mutants_flagged'].values())
          and all(not v['deny'] and not v['rm'] and not v['crlf'] and not v['decoded_payload_deny'] for v in sends.values()))
    res['result'] = 'PASS' if ok else 'FAIL'
    with open(str(out / 'SCAN_RESULTS.json'), 'x', encoding='utf-8') as h:
        json.dump(res, h, indent=2, sort_keys=True)
    print('SUPERVISOR findings=%s mutants_flagged=%s' % (findings, res['mutants_flagged']))
    print('INVENTORY open=%s replace=%s subprocess=%s' % (inventory['open'], inventory['replace'], inventory['subprocess']))
    print('RESULT %s' % res['result'])


if __name__ == '__main__':
    main()
