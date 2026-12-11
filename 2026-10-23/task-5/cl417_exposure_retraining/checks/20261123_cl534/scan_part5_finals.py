"""Before any agent-written script is run: every line of the named final files that can delete, move, overwrite, change mode, signal, start a
process, mount or send.  Over-reports on purpose; prints, judges nothing.  Also parses the Python files without running them.

usage: python -I -B scan_part5_finals.py FILE..."""
import ast, hashlib, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
P = {
    'delete': r'\brm\b|\brmdir\b|rmtree|os\.remove\b|\.unlink\b|\bunlink\(',
    'move': r'\bmv\b|os\.(rename|replace|link)\b|shutil\.move',
    'write': r"open\([^)]*['\"][rbt]*[wax+][bt+]*['\"]|\.write_(text|bytes)\(|O_TRUNC|O_CREAT|\btruncate\b|shutil\.copy|\bcp\s|\btee\b|sed\s+-i",
    'mode': r'\bchmod\b|fchmod|\bchown\b',
    'signal': r'os\.kill\b|killpg|send_signal|\.terminate\(|\.kill\(|\bkill\b|\bpkill\b|signal\.alarm|raise_signal',
    'process': r'subprocess\.|os\.(exec|spawn|fork|system|popen)|\bPopen\b|\bexec\b|\bnohup\b|\bsetsid\b',
    'mount': r'\bmount\b|\bunshare\b|pivot_root|chroot',
    'send': r'\bssh\b|ssh_log\.py|socket\.|urllib|\bscp\b|\brsync\b|wsl\.exe',
}
for path in sys.argv[1:]:
    with open(path, 'rb') as f:
        data = f.read()
    text = data.decode('utf-8')
    print('######## %s lines=%d sha256=%s crlf=%d' % (path.replace('\\', '/').rsplit('/part5/', 1)[-1], text.count('\n'), hashlib.sha256(data).hexdigest(), text.count('\r')))
    if path.endswith('.py'):
        try:
            ast.parse(text, path)
            print('  SYNTAX ok')
        except SyntaxError as e:
            print('  SYNTAX error %r' % (e,))
    for k, rx in P.items():
        rows = [(i, ln.strip()) for i, ln in enumerate(text.split('\n'), 1) if re.search(rx, ln)]
        print('  [%s] %d' % (k, len(rows)))
        for i, ln in rows:
            print('    %s:%d %s' % (k, i, ln[:230]))
