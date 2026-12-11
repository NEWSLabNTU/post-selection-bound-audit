"""CL417 CL534 part 5, build C (SPEC_PART5.md section 4): the effects listing.

  python -I -B extract_effects.py NEW_OUT_DIR FILE...

For each named text: every line that can have an effect, by category, with line number and full text; ssh_log.py's own DENY and RM rules on the
whole text; and the start script's PRE_WANT beside the saved read of 241.  Nothing is run or sent.  Of the references only ssh_log.py's top level
is executed (definitions; its main is not called).  NEW_OUT_DIR is made new; every file is written with exclusive creation.

It over-reports on purpose.  The patterns go over every line of every text, whatever its language: comments, strings, here-document bodies and
data included.  Nothing found is dropped.  Two nets are added:
  via function         a line that defines, calls or passes a function of the same text that holds (or reaches) a listed line gets its categories
  shell_command_word   in a text not named *.py: a line with a word at a command position that is no plain shell builtin or assignment

Writes SUMMARY.txt (= stdout), SSH_RULES.txt, PRE_WANT.txt and NN_<name>.effects.txt for each input.
Exit 0: the extraction's checks pass (WOULD_REFUSE is a finding, shown in the RESULT line, not a failed check); 10: a check fails; other: no result."""
import hashlib
import os
import re
import sys

T5 = 'D:/Codex/2026-10-23/task-5/'
O = T5 + 'cl417_exposure_retraining/checks/20261122_cl526/'
P = O + 'records/package_build_01/package/'
PINS = O + 'records/rehearsal_01/package.sha256'
COLLECT = O + 'records/my_checks_01/collect.stdout.txt'
SSH_LOG = T5 + 'cl131_post_seed2_tools/phase_b/ssh_log.py'
SSH_PREFIX = 'a921bbcc'  # the specification names the file by this prefix
BOUND = {'start_241_my_cl526.sh': 'fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119',
         'install_watch4_241.sh': 'cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d'}
COLLECT_MARKS = ('QUERY_START|2026-11-22T23:41:35+08:00', 'QUERY_END|2026-11-22T23:42:17+08:00')
H = '/home/thsxw/cl417_exposure'
RB_DIR = 'rebuild_cl526_01/'
PROBE = 'ctl/watch4/cpu_probe.py'

# No pattern begins with an unbounded repeat: some plain texts hold very long lines.  A bare word matches inside longer words (over-report).
CATEGORIES = (
    ('delete', [r'\brm\b', r'\brmdir\b', 'remove', 'unlink', 'rmtree', 'delete', 'erase', 'wipe', 'mkfs', 'shred', 'purge', r'\bdel\b', r'\bclean',
                'temporary', 'truncat', r'\breplace\b', r'\bmv\b', r'--remove-']),
    ('move_rename', [r'\bmv\b', 'rename', r'\breplace\b', r'\bmove', r'\bmmv\b', 'exchange', r'\brsync\b', r'\bsed\s+-\w*i', r'--in-place']),
    ('overwrite_append', ['>', 'open', r'O_(?:TRUNC|APPEND|WRONLY|RDWR)', 'write', r'dump(?!s\b)', 'truncat', r'\bcp\b', 'copy', r'\btee\b', r'\bdd\b',
                          r'\bsed\b', r'\b[gm]?awk\b', r'\bsort\b', r'\buniq\b', r'\binstall\b', r'\brsync\b', r'\bscp\b', r'\bsftp\b', r'\bln\b',
                          r'\bmv\b', 'rename', r'\breplace\b', 'print', 'save', r'\bto_(?:csv|json|pickle|parquet|hdf|file)\b', 'tofile', 'mmap',
                          r'\bpatch\b', r'\bcurl\b', r'\bwget\b', r'\btar\b', 'unzip', 'gzip', r'\bzstd\b', r'\bxz\b', 'extractall', 'FileHandler',
                          'h5py', 'ZipFile', 'tarfile', 'sendfile', r'\bsplice\b', 'fallocate', 'sqlite', 'stdout', 'stderr', r'\blogging\b',
                          r'\blogger\b', r'\becho\b', r'\bcat\b', r'\bhead\b', r'\btail\b', 'checkpoint', r'\.fit\b', r'\bmapfile\b']),
    ('create', ['>', '<<', 'mkdir', 'makedirs', r'\btouch\b', 'mknod', 'mkfifo', 'mktemp', 'mkstemp', 'mkdtemp', 'tempfile', 'temporary', 'create', 'open',
                r'O_(?:CREAT|EXCL|TMPFILE)', r'\bcp\b', 'copy', r'\bln\b', 'link', r'\btee\b', r'\bdd\b', r'\bsort\b', r'\bsplit\b', r'\bcsplit\b',
                r'\binstall\b', r'\brsync\b', r'\bscp\b', r'\bsftp\b', r'\bnohup\b', 'base64', r'\btar\b', 'unzip', 'gzip', r'\bzstd\b', 'extractall',
                r'\bwget\b', r'\bcurl\b', r'\bgit\b', 'write', 'save', r'dump(?!s\b)', 'h5py', 'ZipFile', 'FileHandler', 'socket', 'python',
                r'\$\{?PY\b', r'\bshm', 'memfd', 'SharedMemory', r'\bmount\b', r'\blogging\b', 'checkpoint', r'\bTrainer\b', r'\.fit\b', r'\bflock\b',
                'sqlite']),
    ('change_mode', ['chmod', 'chown', 'chgrp', 'chattr', 'setfacl', 'setfattr', 'setxattr', 'umask', r'\butime', r'\btouch\b', r'\binstall\b', 'copymode',
                     'copystat', 'copy2', 'copytree', r'\bcp\b', r'\bmode\s*=', r'\b0o[0-7]+', r'\bchcon\b', 'remount', r'mkdir\s+(?:-\w*m|--mode)']),
    ('signal', ['kill', 'signal', r'\bSIG', 'terminate', 'timeout', r'\btrap\b', r'\balarm\b', r'\bfuser\b', r'\babort\b', r'-(?:TERM|KILL|HUP|INT|STOP)\b',
                'reboot', 'shutdown', r'\bhalt\b', 'poweroff', 'systemctl', r'nvidia-smi\s+-(?:r|pm|c|lgc|pl)', '--gpu-reset', r'\bsnice\b', 'pdeathsig',
                'faulthandler']),
    ('elevate', ['sudo', r'\bsu\b', r'\bdoas\b', 'pkexec', 'runuser', r'\bset(?:e|re|res|fs)?[ug]id', 'setgroups', 'setcap', r'\bcapset\b', 'setpriv',
                 r'\bunshare\b', 'nsenter', 'newgrp', 'capsh', 'chroot', r'\bu\+s\b', r'\bg\+s\b']),
    ('change_priority', [r'\bnice\b', 'renice', 'ionice', 'setpriority', r'\bchrt\b', 'taskset', 'sched_set', r'\bos\.nice\b']),
    ('start_process', ['`', r'\$\(', r'(?<!\|)\|(?!\|)', r'(?<![&>])&(?![&>])', r'[<>]\(', r'^\s*\(', r'[;&|]\s*\(', 'subprocess', 'popen',
                       r'\.(?:run|start|fit)\b', r'check_(?:output|call)', r'\bcall\b', 'getoutput', 'getstatusoutput', r'\bsystem\b', r'\bexec', 'spawn',
                       'fork', 'multiprocessing', r'\bProcess\b', r'\bPool', 'Executor', 'DataLoader', 'num_workers', 'start_new_session', 'startfile',
                       r'\bpty\b', 'nohup', 'setsid', 'disown', 'coproc', r'\benv\b', r'\btimeout\b', r'\bnice\b', r'\b(?:ba|da|z|k)?sh\b', 'python',
                       r'\$\{?PY\b', r'\bperl\b', r'\bruby\b', r'\bnode\b', r'\bxargs\b', r'\bparallel\b', r'\beval\b', r'\bsource\b', 'crontab',
                       r'\bscreen\b', r'\btmux\b', 'systemd-run',
                       r'\b(?:nvidia-smi|date|hostname|pgrep|pkill|ps|grep|sed|awk|cut|tr|wc|head|tail|cat|cp|mv|rm|mkdir|chmod|sha256sum|base64|stat'
                       r'|df|du|readlink|realpath|dirname|basename|sleep|find|sort|id|ls|ln|touch|tee|od|cmp|diff|uname|lsof|ssh|flock)\b']),
    ('network', [r'\bssh', r'\bscp\b', r'\bsftp\b', r'\brsync\b', r'\bcurl\b', r'\bwget\b', r'\bnc\b', r'\bncat\b', 'netcat', r'\bsocat\b', 'socket',
                 'urllib', 'urlopen', r'\brequests\b', r'\bhttp', r'\bftp', 'telnet', 'smtp', r'\bmail', 'sendmail', r'\bgit\b', r'\bpip3?\b', r'\bconda\b',
                 'wandb', 'huggingface', r'/dev/(?:tcp|udp)', '://', 'connect', r'\bsend', 'xmlrpc', 'grpc', r'\basyncio\b', r'\bdig\b', 'nslookup',
                 r'\bping\b', 'init_process_group', 'distributed', 'MASTER_ADDR', 'paramiko', 'rclone']),
    ('indirect_or_dynamic', [r'\beval\b', r'\bexec', 'getattr', 'setattr', '__import__', 'importlib', 'import_module', r'\bcompile\b', 'ctypes', 'CDLL',
                             'runpy', r'\bglobals\b', 'base64', r'\bsource\b', r'^\s*\.\s+\S', r'\$\{!', 'marshal', 'pickle', r'^\s*(?:import|from)\s+\w']),
    ('other_system_call', [r'\bos\.(?!path\b|environ\b|sep\b)\w+', r'\bshutil\.\w+', r'\bfcntl\.\w+', 'setrlimit', 'prctl', r'\bmount\b', r'\bulimit\b']))
NAMES = tuple(n for n, _ in CATEGORIES)
RX = tuple((n, re.compile('|'.join('(?:%s)' % x for x in parts), re.I)) for n, parts in CATEGORIES)

# the forms the specification names, and the category each must fall in (check E5)
FORMS = (('os.replace(a, b)', 'move_rename'), ('mv a b', 'move_rename'), ('os.rename(a, b)', 'move_rename'), ('rm -f a', 'delete'), ('os.unlink(a)', 'delete'),
         ("open(p, 'w')", 'overwrite_append'), ("open(p, 'a')", 'overwrite_append'), ("open(p, 'x')", 'create'), ('os.open(p, os.O_TRUNC)', 'overwrite_append'),
         ('echo a >> b', 'overwrite_append'), (': > b', 'create'), ('cmd 2> b', 'create'), ('cp a b', 'overwrite_append'), ('mkdir d', 'create'),
         ('os.fchmod(fd, m)', 'change_mode'), ('chmod 0444 a', 'change_mode'), ('os.kill(p, 15)', 'signal'), ('proc.terminate()', 'signal'),
         ('sudo a', 'elevate'), ('su - a', 'elevate'), ('nohup a', 'start_process'), ('setsid a', 'start_process'), ('subprocess.run(a)', 'start_process'),
         ('Popen(a)', 'start_process'), ('a &', 'start_process'), ('ssh host', 'network'), ('curl u', 'network'))

SPLIT = re.compile(r'\$\(|[;&|(){}`]')
ASSIGN = re.compile(r'[A-Za-z_]\w*(?:\[[^\]]*\])?\+?=')
LEAD = frozenset('if then else elif do while until ! time'.split())
BUILTIN = frozenset('echo printf exit set export cd read test [ [[ ]] ] : true false shift local return unset continue break case esac fi done for in'.split())
PY_DEF = re.compile(r'(\s*)(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\(')
LAMBDA_DEF = re.compile(r'(\s*)([A-Za-z_]\w*)\s*=\s*lambda\b')
SH_DEF = re.compile(r'(\s*)(?:function\s+([A-Za-z_]\w*)(?:\s*\(\))?|([A-Za-z_]\w*)\s*\(\))\s*(\{|$)')
WORD = re.compile(r'[A-Za-z_]\w*')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def stop(why):
    print('RESULT ERROR %s' % why)
    sys.exit(2)


def rd(path, want=None):
    try:
        with open(path, 'rb') as f:
            data = f.read()
    except OSError as exc:
        stop('cannot read %s: %r' % (path, exc))
    if want is not None and sha(data) != want:
        stop('%s is %s, not %s' % (path, sha(data), want))
    return data


def same_path(path):
    return os.path.normcase(os.path.realpath(path))


def shown(line):
    return line.replace('\r', '\\r')


def lines_of(text):
    """Numbered as bash and ssh_log.py see the text: LF only ends a line."""
    out = text.split('\n')
    if out and out[-1] == '':
        out.pop()
    return [x[:-1] if x.endswith('\r') else x for x in out]


def command_words(line):
    out = []
    for segment in SPLIT.split(line):
        words = segment.split()
        while words and (words[0] in LEAD or ASSIGN.match(words[0])):
            words.pop(0)
        if words and not words[0].startswith('#') and words[0] not in BUILTIN:
            out.append(words[0])
    return out


def indent(line):
    return len(line) - len(line.lstrip())


def functions(lines, shell):
    """(name, first, last) by indentation or braces; a body whose end is not found runs to the end of the text."""
    out = []
    for i, line in enumerate(lines):
        m = PY_DEF.match(line)
        if m:
            ind, last = len(m.group(1)), i
            for j in range(i + 1, len(lines)):
                body = lines[j].lstrip()
                if body and indent(lines[j]) <= ind and re.match(r'[A-Za-z_@]', body):
                    break
                last = j
            out.append((m.group(2), i, last))
            continue
        m = LAMBDA_DEF.match(line)
        if m:
            out.append((m.group(2), i, i))
            continue
        m = SH_DEF.match(line) if shell else None
        if not m:
            continue
        if m.group(4) != '{':
            following = next((x.lstrip() for x in lines[i + 1:] if x.strip()), '')
            if not following.startswith('{'):
                continue
        ind, last = len(m.group(1)), len(lines) - 1
        if m.group(4) == '{' and line.rstrip().endswith('}'):
            last = i
        else:
            for j in range(i + 1, len(lines)):
                if lines[j].lstrip().startswith('}') and indent(lines[j]) <= ind:
                    last = j
                    break
        out.append((m.group(2) or m.group(3), i, last))
    return out


def calls_of(lines, names):
    cache = {}
    out = []
    for line in lines:
        found = set()
        for name in set(WORD.findall(line)) & names:
            if name not in cache:
                n = re.escape(name)
                cache[name] = re.compile(r'(?<!\w)%s\s*\(|[(\[,=]\s*%s\s*(?=[,)\]]|$)|(?:^|[;&|({!`]|\bthen\b|\bdo\b|\belse\b)\s*%s(?=[\s;&|)`]|$)' % (n, n, n))
            if cache[name].search(line):
                found.add(name)
        out.append(found)
    return out


def analyse(lines, shell):
    direct = {n: {} for n in NAMES}
    of_line = [set() for _ in lines]
    for i, line in enumerate(lines):
        for name, rx in RX:
            hits = {m.group(0).strip() for m in rx.finditer(line)}
            if hits:
                direct[name][i] = sorted(hits)
                of_line[i].add(name)
    funcs = functions(lines, shell)
    reach = {name: set() for name, _, _ in funcs}
    calls = calls_of(lines, set(reach))
    changed = True
    while changed:
        changed = False
        for name, first, last in funcs:
            new = set()
            for j in range(first, last + 1):
                new |= of_line[j]
                for called in calls[j]:
                    new |= reach[called]
            if not new <= reach[name]:
                reach[name] |= new
                changed = True
    via = {n: {} for n in NAMES}
    for i, called in enumerate(calls):
        for func in sorted(called):
            for name in reach[func]:
                if i not in direct[name]:
                    via[name].setdefault(i, []).append(func)
    words = {}
    if shell:
        for i, line in enumerate(lines):
            found = command_words(line)
            if found:
                words[i] = sorted(set(found))
    return direct, via, words


def ssh_rules(ns, text):
    """The decision of ssh_log.py main lines 34-39 without --allow-term-own: the same objects, the same untranslated text."""
    lines = lines_of(text)
    hits, refuse = [], []

    def where(m):
        first = text.count('\n', 0, m.start()) + 1
        last = text.count('\n', 0, max(m.start(), m.end() - 1)) + 1
        return first, last, [shown(x) for x in lines[first - 1:last]]

    for m in ns['DENY'].finditer(text):
        hits.append(('DENY', 'REFUSED', m.group(0)) + where(m))
    if ns['DENY'].search(text):
        refuse.append('denied word')
    for m in ns['RM'].finditer(text):
        targets = [t for t in m.group(0).split()[1:] if not t.startswith('-')]
        allowed = all(any(t.startswith(p) for p in ns['ALLOWED_RM']) for t in targets)
        hits.append(('RM', 'ALLOWED' if allowed else 'REFUSED', m.group(0)) + where(m))
        if not allowed and 'rm outside CL131 dirs' not in refuse:
            refuse.append('rm outside CL131 dirs')
    return hits, refuse


def write_new(out_dir, name, rows):
    with open(os.path.join(out_dir, name), 'x', encoding='utf-8', errors='backslashreplace', newline='\n') as f:
        f.write('\n'.join(rows) + '\n')


class Summary:
    def __init__(self):
        self.rows, self.n, self.failed, self.items = [], 0, 0, 0

    def say(self, row):
        self.rows.append(row)
        print(row)

    def check(self, cid, title, compared, bad, scope):
        ok = compared > 0 and not bad
        self.n += 1
        self.failed += not ok
        self.items += compared
        self.say('%s %-4s compared=%-5d mismatches=%-3d %s [%s]' % ('PASS' if ok else 'FAIL', cid, compared, len(bad), title, scope))
        for b in bad:
            self.say('      ! %s' % (b,))


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
    if len(sys.argv) < 3:
        stop('usage: python -I -B extract_effects.py NEW_OUT_DIR FILE...')
    out_dir, named = sys.argv[1], sys.argv[2:]
    if os.path.lexists(out_dir):
        stop('%s exists' % out_dir)

    # references; everything is read before anything is written
    pin_data = rd(PINS)
    pins = {}
    ref_bad = []
    for row in pin_data.decode('utf-8').splitlines():
        if not row.strip():
            continue
        digest, name = row.split(None, 1)
        name = name.strip().lstrip('*')
        name = name[2:] if name.startswith('./') else name
        if name in pins:
            ref_bad.append('package.sha256 names %s twice' % name)
        pins[name] = digest
    for name, digest in sorted(BOUND.items()):
        if pins.get(name) != digest:
            ref_bad.append('package.sha256 has %r for %s, not %s' % (pins.get(name), name, digest))
    pin_of = {}
    for name, digest in sorted(pins.items()):
        pin_of[same_path(P + name)] = (name, digest)
        got = sha(rd(P + name))
        if got != digest:
            ref_bad.append('package %s is %s, not %s' % (name, got, digest))
    ssh_data = rd(SSH_LOG)
    if not sha(ssh_data).startswith(SSH_PREFIX):
        stop('%s is %s, not %s...' % (SSH_LOG, sha(ssh_data), SSH_PREFIX))
    ns = {'__name__': 'cl417_ssh_log_rules', '__file__': SSH_LOG}
    exec(compile(ssh_data, SSH_LOG, 'exec', dont_inherit=True), ns)  # main is not called
    collect_data = rd(COLLECT)
    saved = [x.rstrip('\r') for x in collect_data.decode('utf-8', 'replace').split('\n')]
    for mark in COLLECT_MARKS:
        if saved.count(mark) != 1:
            ref_bad.append('%s holds %r %d times, not once' % (COLLECT, mark, saved.count(mark)))
    start_text = rd(P + 'start_241_my_cl526.sh', BOUND['start_241_my_cl526.sh']).decode('utf-8', 'replace')

    inputs, input_bad, seen = [], [], set()
    for path in named:
        data = rd(path)
        key = same_path(path)
        if key in seen:
            input_bad.append('%s is named twice' % path)
        seen.add(key)
        if not data:
            input_bad.append('%s is empty' % path)
        if key in pin_of:
            name, digest = pin_of[key]
            note = 'package pin %s' % name
            if sha(data) != digest:
                input_bad.append('%s is %s, not its pin %s' % (path, sha(data), digest))
        elif key.startswith(same_path(P) + os.sep):
            note = 'in the package folder without a pin'
            input_bad.append('%s is in the package folder and has no pin' % path)
        else:
            equal = sorted(n for n, d in pins.items() if d == sha(data))
            note = 'same bytes as package %s' % ', '.join(equal) if equal else 'no pin among these references; SHA recorded here'
        inputs.append({'path': path, 'data': data, 'text': data.decode('utf-8', 'replace'), 'note': note})

    try:
        os.makedirs(out_dir)
    except OSError as exc:
        stop('cannot make %s new: %r' % (out_dir, exc))
    S = Summary()
    S.say('EXTRACT_EFFECTS script_sha256=%s inputs=%d python=%s' % (sha(rd(os.path.abspath(__file__))), len(inputs), sys.version.split()[0]))
    for path, data in ((PINS, pin_data), (SSH_LOG, ssh_data), (COLLECT, collect_data)):
        S.say('REFERENCE %s %s' % (sha(data), path))

    # effects and rules, per text
    totals = {n: [0, 0] for n in NAMES}
    total_words = n_refuse = total_lines = 0
    rules = ['ssh_log.py %s: DENY = %s' % (sha(ssh_data), ns['DENY'].pattern), 'RM = %s  ALLOWED_RM = %r' % (ns['RM'].pattern, ns['ALLOWED_RM']),
             'The rules on the plain text, as main lines 34-39 apply them without --allow-term-own.  Nothing sent, nothing reshaped.', '']
    for k, item in enumerate(inputs, 1):
        path, data, text = item['path'], item['data'], item['text']
        lines = lines_of(text)
        total_lines += len(lines)
        base = os.path.basename(path.replace('\\', '/'))
        shell = not base.lower().endswith('.py')
        direct, via, words = analyse(lines, shell)
        head = '##### FILE %02d %s sha256=%s bytes=%d lines=%d (%s)' % (k, path, sha(data), len(data), len(lines), item['note'])
        S.say(head)
        try:
            data.decode('utf-8')
        except UnicodeDecodeError as exc:
            S.say('  INFO not UTF-8, read with replacement as ssh_log.py does: %r' % (str(exc),))
        if b'\r' in data:
            S.say('  INFO %d CR bytes; a line ends at LF only' % data.count(b'\r'))
        if b'\0' in data:
            S.say('  INFO %d NUL bytes' % data.count(b'\0'))
        rows = [head, 'False positives are kept.  One line can be in several categories.', '']
        listed = set(words)
        for name in NAMES:
            d, v = direct[name], via[name]
            totals[name][0] += len(d)
            totals[name][1] += len(v)
            listed |= set(d) | set(v)
            count = 'lines=%d by_pattern=%d via_function_only=%d' % (len(d) + len(v), len(d), len(v))
            S.say('  COUNT %-22s %s' % (name, count))
            rows.append('=== %s %s' % (name, count))
            for i in sorted(d):
                rows.append('L%06d [%s] :: %s' % (i + 1, ' '.join(d[i]), shown(lines[i])))
            if v:
                rows.append('--- %s, via a function of this text' % name)
                for i in sorted(v):
                    rows.append('L%06d [via %s] :: %s' % (i + 1, ' '.join(v[i]), shown(lines[i])))
            rows.append('')
        total_words += len(words)
        count = 'lines=%d' % len(words) if shell else 'not applied (named *.py)'
        S.say('  COUNT %-22s %s' % ('shell_command_word', count))
        rows.append('=== shell_command_word (can start a process) %s' % count)
        for i in sorted(words):
            rows.append('L%06d [%s] :: %s' % (i + 1, ' '.join(words[i]), shown(lines[i])))
        S.say('  COUNT lines_listed=%d lines_in_no_category=%d' % (len(listed), len(lines) - len(listed)))
        write_new(out_dir, '%02d_%s.effects.txt' % (k, re.sub(r'[^A-Za-z0-9._-]', '_', base)), rows)

        hits, refuse = ssh_rules(ns, text)
        n_refuse += bool(refuse)
        verdict = 'WOULD_REFUSE (%s)' % '; '.join(refuse) if refuse else 'WOULD_PASS'
        rules.append('%s hits=%d %s' % (head, len(hits), verdict))
        S.say('  SSH_LOG_RULES hits=%d %s' % (len(hits), verdict))
        for rule, state, match, first, last, full in hits:
            rules.append('%s %s lines %d-%d match=%r' % (rule, state, first, last, match))
            for j, full_line in enumerate(full, first):
                rules.append('L%06d :: %s' % (j, full_line))
            S.say('    %s %s lines %d-%d match=%r' % (rule, state, first, last, match[:120]))
        rules.append('')
    for name in NAMES:
        d, v = totals[name]
        S.say('TOTAL %-22s lines=%d by_pattern=%d via_function_only=%d' % (name, d + v, d, v))
    S.say('TOTAL %-22s lines=%d' % ('shell_command_word', total_words))

    # PRE_WANT beside the saved read of 241
    blocks = re.findall(r"^PRE_WANT=\$\(cat <<'PRE_EOF'\n(.*?)^PRE_EOF$", start_text, re.S | re.M)
    block_bad = [] if len(blocks) == 1 else ['%d PRE_WANT blocks in the start script, not 1' % len(blocks)]
    want = []
    for row in blocks[0].splitlines() if len(blocks) == 1 else []:
        part = row.split(None, 1)
        if len(part) == 2 and re.fullmatch('[0-9a-f]{64}', part[0]):
            want.append((part[0], part[1]))
        else:
            block_bad.append('unparsable PRE_WANT line %r' % row)
    read_241 = {}
    for row in saved:
        if row.startswith('FILE|'):
            part = row.split('|', 3)
            if len(part) == 4:
                read_241.setdefault(part[3], []).append((part[1], part[2]))
            else:
                block_bad.append('unparsable FILE line %r' % row)
    if len({p for _, p in want}) != len(want):
        block_bad.append('a path is in PRE_WANT twice')
    rebuilt = [(d, p[len(H) + 1:]) for d, p in want if p.startswith(H + '/' + RB_DIR)]
    others = [(d, p) for d, p in want if not p.startswith(H + '/' + RB_DIR)]
    rb_bad = list(block_bad)
    if len(rebuilt) != 15:
        rb_bad.append('%d rebuild_cl526_01 paths in PRE_WANT, not 15' % len(rebuilt))
    table = ['PRE_WANT of start_241_my_cl526.sh %s' % BOUND['start_241_my_cl526.sh'], 'beside %s %s' % (sha(collect_data), COLLECT),
             'verdict | path below %s | PRE_WANT | read on 241 | bytes' % H]
    for digest, rel in rebuilt:
        got = read_241.get(rel, [])
        state = 'EQUAL' if len(got) == 1 and got[0][0] == digest else 'NOT_READ' if not got else 'DIFFERENT'
        if state != 'EQUAL':
            rb_bad.append('%s: want %s, read %r' % (rel, digest, got))
        table.append('%s | %s | %s | %s | %s' % (state, rel, digest, ','.join(g[0] for g in got) or '-', ','.join(g[1] for g in got) or '-'))
    probe_bad = []
    absent_mark = 'PATH|ctl/watch4|absent'
    if [p for _, p in others] != [H + '/' + PROBE]:
        probe_bad.append('the paths outside rebuild_cl526_01 are %r, not the probe alone' % [p for _, p in others])
    for digest, path in others:
        if digest != pins.get('cpu_probe.py'):
            probe_bad.append('%s: PRE_WANT %s, package %r' % (path, digest, pins.get('cpu_probe.py')))
        table.append('NOT_ON_241_YET | %s | %s | %s | - | package cpu_probe.py %s'
                     % (path[len(H) + 1:], digest, 'absent (%s)' % absent_mark if absent_mark in saved else 'absence not recorded', pins.get('cpu_probe.py')))
    if saved.count(absent_mark) != 1 or PROBE in read_241:
        probe_bad.append('the saved read does not show ctl/watch4 absent')
    table.append('The probe is not on 241 yet: its digest is compared with the package only.  The saved read is of 2026-11-22T23:41:35 to 23:42:17.')
    for row in table:
        S.say('PRE_WANT %s' % row)

    form_bad = ['%r does not fall in %s' % (form, cat) for form, cat in FORMS if not dict(RX)[cat].search(form)]
    S.check('E1', 'inputs: not empty, named once, package texts = their pins', len(inputs), input_bad, 'the named texts only; a text with no pin is only recorded')
    S.check('E2', 'references: package = its pins, typed pins, the two marks of the saved read', len(pins) + len(BOUND) + len(COLLECT_MARKS), ref_bad,
            'ssh_log.py bound by the prefix %s; package.sha256 through two typed pins; the saved read by its two marks' % SSH_PREFIX)
    S.check('E3', "the rebuild_cl526_01 digests of PRE_WANT = the saved read of 241", len(rebuilt), rb_bad, 'as read on 2026-11-22; not their state now')
    S.check('E4', "the probe digest of PRE_WANT = the package's; the probe is not on 241 yet", len(others), probe_bad, 'no read of the probe on 241 exists to compare with')
    S.check('E5', 'each form the specification names falls in its category', len(FORMS), form_bad, 'these forms only; no proof of completeness')
    S.say('SCOPE %d named texts, %d lines, read as text and never run.  Listed: what matches the patterns, is reached through a function defined in the same '
          'text, or is a shell command word.  Not visible: what a started program does in itself, effects inside modules that are not among the named texts, '
          'and code or values still encoded in these texts.  ssh_log.py verdicts are its two text rules; the host list and transport were not exercised.'
          % (len(inputs), total_lines))
    S.say('RESULT %s checks=%d failed=%d items_compared=%d would_refuse=%d of %d'
          % ('FAIL' if S.failed else 'PASS', S.n, S.failed, S.items, n_refuse, len(inputs)))
    write_new(out_dir, 'SSH_RULES.txt', rules)
    write_new(out_dir, 'PRE_WANT.txt', table)
    write_new(out_dir, 'SUMMARY.txt', S.rows)
    return 10 if S.failed else 0


if __name__ == '__main__':
    sys.exit(main())
