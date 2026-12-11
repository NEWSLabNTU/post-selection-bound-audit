"""CL417 CL534 part 5, build C (SPEC_PART5.md section 4): the effects listing.

  python -I -B extract_effects.py NEW_OUT_DIR FILE...

The eight texts: watcher v4, installer, probe and the three plain/*.plain.txt, each at its path in the package; the post-start collector and the
poll4 probe (*.sh, outside the package).  For each: every line that can have an effect, by category, with line number and full text; ssh_log.py's
own DENY and RM rules on the whole text; and the start script's PRE_WANT beside the saved read of 241.  Nothing is run or sent.  Of the references
only ssh_log.py's top level is executed (definitions; its main is not called), after its SHA was checked.

References: REFERENCES.sha256 beside this script binds package.sha256, collect.stdout.txt and ssh_log.py by full SHA-256, one sha256sum line each.
It is written when this script is frozen.  Without it, or with any difference, check E2 fails before a reference is used and nothing is written.

It over-reports on purpose.  The patterns go over every line of every text, whatever its language: comments, strings, here-document bodies and data
included.  Nothing found is dropped.  Nets added:
  via function           a line that holds the name of a function or class of the same text gets every category that this one holds or reaches.
                         Where a body's end is not certain it runs on: to the next definition (Python) or to the end of the text (shell).
  call:NAME              a call of a bare name that is neither defined in the text nor a plain builtin (a variable, say): indirect_or_dynamic
  method_or_module_call  every call written .name(
  continuation           a line after one that ends in a backslash gets that line's categories
  shell_command_word     in a text not named *.py: a word at a command position that is no plain shell builtin or assignment

NEW_OUT_DIR is made new, and never inside the CL526 check folder (package and records) or the ssh_log folder.  Every file is written with exclusive
creation: NN_<name>.effects.txt for each text, SSH_RULES.txt, PRE_WANT.txt, SUMMARY.txt (= stdout).
Exit 0: the checks pass (WOULD_REFUSE is a finding, shown before and in the RESULT line, not a failed check); 10: a check fails; other: no result."""
import hashlib
import os
import re
import sys

T5 = 'D:/Codex/2026-10-23/task-5/'
O = T5 + 'cl417_exposure_retraining/checks/20261122_cl526/'
P = O + 'records/package_build_01/package/'
PINS = O + 'records/rehearsal_01/package.sha256'
COLLECT = O + 'records/my_checks_01/collect.stdout.txt'
SSH_DIR = T5 + 'cl131_post_seed2_tools/'
SSH_LOG = SSH_DIR + 'phase_b/ssh_log.py'
SSH_PREFIX = 'a921bbcc'  # the specification names the file by this prefix
REFS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'REFERENCES.sha256')
REFERENCES = {'package.sha256': PINS, 'collect.stdout.txt': COLLECT, 'ssh_log.py': SSH_LOG}
NO_OUTPUT_IN = (O, SSH_DIR)
START = 'start_241_my_cl526.sh'
REQUIRED = ('watch_241_v4.py', 'install_watch4_241.sh', 'cpu_probe.py', 'plain/start_241_my_cl526.plain.txt',
            'plain/cl417-my-smokeb2-s20261007-v1.start_241.plain.txt', 'plain/cl417-my-smokeb3-s20261007-v1.start_241.plain.txt')
FURTHER = 2  # the post-start collector and the poll4 probe
H = '/home/thsxw/cl417_exposure'
RB_DIR = 'rebuild_cl526_01/'
PROBE = 'ctl/watch4/cpu_probe.py'
HEX = re.compile('[0-9a-f]{64}')

# No pattern begins with an unbounded repeat: some plain texts hold very long lines.  A bare word matches inside longer words (over-report).
# '<<' is in create, overwrite and delete: bash can keep a here-document in a temporary file that it makes and removes.
CATEGORIES = (
    ('delete', [r'\brm\b', 'rmdir', 'remove', 'unlink', 'rmtree', 'delete', 'erase', 'wipe', 'mkfs', 'shred', 'purge', r'\bdel\b', r'\bclean',
                'temporary', 'truncat', r'O_TRUNC', r'\breplace\b', r'\bmv\b', '--remove-', '<<', 'mkstemp', 'mkdtemp', 'tempfile', 'prune', 'retention',
                'checkpoint', r'shutil\.move']),
    ('move_rename', [r'\bmv\b', 'rename', r'\breplace\b', r'\bmove', r'\bmmv\b', 'exchange', r'\brsync\b', r'\bsed\s+-\w*i', '--in-place', r'\s-i\b']),
    ('overwrite_append', ['>', '<<', 'open', r'O_(?:TRUNC|APPEND|WRONLY|RDWR)', 'write', r'dump(?!s\b)', 'truncat', r'\bcp\b', 'copy', 'archive',
                          r'\btee\b', r'\bdd\b', r'\bsed\b', r'\b[gm]?awk\b', r'\bsort\b', r'\buniq\b', r'\binstall\b', r'\brsync\b', r'\bscp\b',
                          r'\bsftp\b', r'\bln\b', r'\bmv\b', 'rename', r'\breplace\b', 'print', 'save', r'\bto_(?:csv|json|pickle|parquet|hdf|file)\b',
                          'tofile', 'mmap', r'\bpatch\b', r'\bcurl\b', r'\bwget\b', 'download', 'urlretrieve', r'\btar\b', 'unzip', 'gzip', r'\bzstd\b',
                          r'\bxz\b', 'extractall', r'shutil\.move', 'FileHandler', 'h5py', 'ZipFile', 'tarfile', 'sendfile', r'\bsplice\b', 'fallocate',
                          'sqlite', 'stdout', 'stderr', r'\blogging\b', r'\blogger\b', r'\becho\b', r'\bcat\b', r'\bhead\b', r'\btail\b', 'checkpoint',
                          r'\.fit\b', r'\bmapfile\b', r'\s-i\b']),
    ('create', ['>', '<<', 'mkdir', 'makedirs', r'\btouch\b', 'mknod', 'mkfifo', 'mktemp', 'mkstemp', 'mkdtemp', 'tempfile', 'temporary', 'create', 'open',
                r'O_(?:CREAT|EXCL|TMPFILE)', r'\bcp\b', 'copy', 'archive', r'shutil\.move', r'\bln\b', 'link', r'\btee\b', r'\bdd\b', r'\bsort\b',
                r'\bsplit\b', r'\bcsplit\b', r'\binstall\b', r'\brsync\b', r'\bscp\b', r'\bsftp\b', r'\bnohup\b', 'base64', r'\btar\b', 'unzip', 'gzip',
                r'\bzstd\b', 'extractall', r'\bwget\b', r'\bcurl\b', 'download', 'urlretrieve', r'\bgit\b', 'write', 'save', r'dump(?!s\b)',
                r'\bto_(?:csv|json|pickle|parquet|hdf|file)\b', 'tofile', 'mmap', 'h5py', 'ZipFile', 'FileHandler', 'socket', 'python', r'\$\{?PY\b',
                r'\bshm', 'memfd', 'SharedMemory', r'\bmount\b', r'\blogging\b', 'checkpoint', r'\bTrainer\b', r'\.fit\b', r'\bflock\b', 'sqlite']),
    ('change_mode', ['chmod', 'chown', 'chgrp', 'chattr', 'setfacl', 'setfattr', 'setxattr', 'umask', r'\butime', r'\btouch\b', r'\binstall\b', 'copy',
                     r'shutil\.move', r'\bcp\b', r'\btar\b', 'extractall', 'unzip', r'\brsync\b', r'\bscp\b', r'\bmode\s*=', r'\b0o[0-7]+', r'\bchcon\b',
                     'remount', r'mkdir\s+(?:-\w*m|--mode)']),
    ('signal', ['kill', 'signal', r'\bSIG', 'terminate', 'timeout', r'\btrap\b', r'\balarm\b', r'\bfuser\b', r'\babort\b', 'cancel',
                r'-(?:TERM|KILL|HUP|INT|STOP)\b', 'reboot', 'shutdown', r'\bhalt\b', 'poweroff', 'systemctl', r'nvidia-smi\s+-(?:r|pm|c|lgc|pl)',
                '--gpu-reset', r'\bsnice\b', 'pdeathsig', 'faulthandler']),
    ('elevate', ['sudo', r'\bsu\b', r'\bdoas\b', 'pkexec', 'runuser', r'\bset(?:e|re|res|fs)?[ug]id', 'setgroups', 'setcap', r'\bcapset\b', 'setpriv',
                 r'\bunshare\b', 'nsenter', 'newgrp', 'capsh', 'chroot', r'\bu\+s\b', r'\bg\+s\b']),
    ('change_priority', [r'\bnice\b', 'renice', 'ionice', 'setpriority', r'\bchrt\b', 'taskset', 'sched_set', r'\bos\.nice\b']),
    ('start_process', ['`', r'\$\(', r'(?<!\|)\|(?!\|)', r'(?<![&>])&(?![&>])', r'[<>]\(', r'^\s*\(', r'[;&|]\s*\(', 'subprocess', 'popen',
                       r'\.(?:run|start|fit)\b', r'check_(?:output|call)', r'\bcall\b', 'getoutput', 'getstatusoutput', r'\bsystem\b', r'\bexec', 'spawn',
                       'fork', 'multiprocessing', r'\bProcess\b', r'\bPool', r'\bThread', 'Executor', 'DataLoader', 'num_workers', 'start_new_session',
                       'startfile', r'\bpty\b', 'nohup', 'setsid', 'disown', 'coproc', r'\benv\b', r'\btimeout\b', r'\bnice\b', r'\b(?:ba|da|z|k)?sh\b',
                       'python', r'\$\{?PY\b', r'\bperl\b', r'\bruby\b', r'\bnode\b', r'\bxargs\b', r'\bparallel\b', r'\beval\b', r'\bsource\b', 'crontab',
                       r'\bscreen\b', r'\btmux\b', 'systemd-run', r'\bdocker\b', r'\bsrun\b',
                       r'\b(?:nvidia-smi|date|hostname|pgrep|pkill|ps|grep|sed|awk|cut|tr|wc|head|tail|cat|cp|mv|rm|mkdir|chmod|sha256sum|base64|stat'
                       r'|df|du|readlink|realpath|dirname|basename|sleep|find|sort|id|ls|ln|touch|tee|od|cmp|diff|uname|lsof|ssh|flock)\b']),
    ('network', [r'\bssh', r'\bscp\b', r'\bsftp\b', r'\brsync\b', r'\bcurl\b', r'\bwget\b', r'\bnc\b', r'\bncat\b', 'netcat', r'\bsocat\b', 'socket',
                 'urllib', 'urlopen', 'urlretrieve', 'from_url', r'\bhub\.load', 'download', 'upload', r'\bfetch', 'push_to_hub', 'boto', r'\brequests\b',
                 r'\bhttp', r'\bftp', 'telnet', 'smtp', r'\bmail', 'sendmail', r'\bgit\b', r'\bpip3?\b', r'\bconda\b', 'wandb', 'huggingface',
                 r'/dev/(?:tcp|udp)', '://', 'connect', r'\bsend', 'xmlrpc', 'grpc', r'\basyncio\b', r'\bdig\b', 'nslookup', 'getaddrinfo', 'gethostby',
                 r'\bbind\s*\(', r'\blisten', r'\bping\b', 'init_process_group', 'distributed', 'MASTER_ADDR', 'paramiko', 'rclone']),
    ('indirect_or_dynamic', [r'\beval\b', r'\bexec', 'getattr', 'setattr', '__import__', 'importlib', 'import_module', r'\bcompile\b', 'ctypes', 'CDLL',
                             'runpy', r'\bglobals\b', 'base64', r'\bsource\b', r'^\s*\.\s+\S', r'\$\{!', 'marshal', 'pickle', r'\.load\b', 'partial',
                             r'^\s*(?:import|from)\s+\w', r'[\])]\s*\(']),
    ('other_system_call', [r'\bos\.(?!path\b|environ\b|sep\b)\w+', r'\bshutil\.\w+', r'\bfcntl\.\w+', 'setrlimit', 'prctl', r'\bu?mount\b', r'\bulimit\b',
                           'syscall', 'ioctl']),
    ('method_or_module_call', [r'\.\w+\s*\(']))
NAMES = tuple(n for n, _ in CATEGORIES)
WORDS = 'shell_command_word'
RX = tuple((n, re.compile('|'.join('(?:%s)' % x for x in parts), re.I)) for n, parts in CATEGORIES)

# check E5, through analyse() and the writer's rendering: forms, and the category each must be listed in
FORMS = (('os.replace(a, b)', 'move_rename'), ('mv a b', 'move_rename'), ('os.rename(a, b)', 'move_rename'), ('rm -f a', 'delete'), ('os.unlink(a)', 'delete'),
         ("open(p, 'w')", 'overwrite_append'), ("open(p, 'a')", 'overwrite_append'), ("open(p, 'x')", 'create'), ('os.open(p, os.O_TRUNC)', 'overwrite_append'),
         ('echo a >> b', 'overwrite_append'), (': > b', 'create'), ('cmd 2> b', 'create'), ('cp a b', 'overwrite_append'), ('mkdir d', 'create'),
         ('os.fchmod(fd, m)', 'change_mode'), ('chmod 0444 a', 'change_mode'), ('os.kill(p, 15)', 'signal'), ('proc.terminate()', 'signal'),
         ('sudo a', 'elevate'), ('su - a', 'elevate'), ('nohup a', 'start_process'), ('setsid a', 'start_process'), ('subprocess.run(a)', 'start_process'),
         ('Popen(a)', 'start_process'), ('a &', 'start_process'), ('ssh host', 'network'), ('curl u', 'network'), ('shutil.copy(a, b)', 'change_mode'),
         ('shutil.make_archive(a, b)', 'create'), ('urlretrieve(u, p)', 'network'), ('torch.hub.load(r)', 'network'), ('download(u)', 'network'),
         ('shutil.move(a, b)', 'delete'))
# a form with no other matching word: the named token alone must be what puts it there
SOLE = (('flags = O_TRUNC', 'overwrite_append', 'O_TRUNC'), ('flags = O_APPEND', 'overwrite_append', 'O_APPEND'), ('flags = O_CREAT', 'create', 'O_CREAT'),
        ('cmd > b', 'overwrite_append', '>'), ('cmd > b', 'create', '>'), (': >> b', 'overwrite_append', '>'), ('cmd 2> b', 'overwrite_append', '>'),
        ("open(p, 'w')", 'overwrite_append', 'open'), ("open(p, 'x')", 'create', 'open'), ('os.replace(a, b)', 'move_rename', 'replace'),
        ('os.fchmod(fd, m)', 'change_mode', 'chmod'), ('x.terminate()', 'signal', 'terminate'))
SYN_SH = ('emit() {', '  : > f', '}', 'if emit x; then', 'elif emit; then', 'while emit; do', 'until emit; do', 'pat) emit x;;',
          'tight() ( touch z )', 'tight arg', 'dash-name() {', '  chmod 0444 f', '}', 'dash-name')
SYN_SH_WANT = ((4, 'create'), (4, 'overwrite_append'), (5, 'create'), (6, 'create'), (7, 'create'), (8, 'create'), (10, 'create'), (14, 'change_mode'))
SYN_PY = ('def emit():', '    os.unlink(p)', 'def outer():', '    emit()', 'outer()', 'for fn in (emit,):', '    fn()')
SYN_PY_WANT = ((1, 'delete'), (4, 'delete'), (5, 'delete'), (6, 'delete'), (7, 'indirect_or_dynamic'))
# check E6: known lines of the pinned texts, which must be in the written files (text, line, category, what that line holds)
KNOWN = (('watch_241_v4.py', 56, 'move_rename', 'os.replace('), ('watch_241_v4.py', 106, 'start_process', 'subprocess.run('),
         ('watch_241_v4.py', 175, 'create', "'ALERT_mx_not_successful'), 'x')"), ('watch_241_v4.py', 232, 'signal', 'os.kill('),
         ('watch_241_v4.py', 240, 'signal', 'os.kill('), ('watch_241_v4.py', 349, 'signal', 'do_arm('),
         ('install_watch4_241.sh', 25, 'create', 'mkdir "$W"'), ('install_watch4_241.sh', 260, 'signal', 'os.kill('),
         ('install_watch4_241.sh', 463, 'change_mode', 'chmod -R'), ('install_watch4_241.sh', 467, 'start_process', 'nohup setsid'),
         ('install_watch4_241.sh', 467, 'overwrite_append', 'nohup setsid'))

SPLIT = re.compile(r'\$\(|[;&|(){}`]')
ASSIGN = re.compile(r'[A-Za-z_]\w*(?:\[[^\]]*\])?\+?=')
LEAD = frozenset('if then else elif do while until ! time'.split())
BUILTIN = frozenset('echo printf exit set export cd read test [ [[ ]] ] : true false shift local return unset continue break case esac fi done for in'.split())
PY_DEF = re.compile(r'(\s*)(?:async\s+)?(?:def|class)\s+([A-Za-z_]\w*)\s*[(:]')
DECORATOR = re.compile(r'\s*@[A-Za-z_][\w.]*\s*(?:\(|$)')
LAMBDA_DEF = re.compile(r'\b([A-Za-z_]\w*)\s*=\s*lambda\b')
SH_NAME = r'[A-Za-z_][\w.:+-]*'
SH_DEF = re.compile(r'(?:^|[;&|{}])\s*(?:function\s+(%s)(?:\s*\(\s*\))?|(%s)\s*\(\s*\))\s*([{(]|\[\[|(?:if|for|while|until|case)\b|$)' % (SH_NAME, SH_NAME))
WORD = re.compile(r'[A-Za-z_]\w*')
BARE_CALL = re.compile(r'(?<![\w.])([A-Za-z_]\w*)\s*\(')
NOT_CALLS = frozenset(('and as assert await del elif else for from if import in is lambda not or return while with yield raise except def class async '
                       'abs all any bool bytes bytearray callable chr dict divmod enumerate float format frozenset hash hex id int isinstance issubclass len '
                       'list max min oct ord pow range repr reversed round set sorted str sum tuple type zip').split())
ROW = re.compile(r'L(\d+) \[.*?\] :: ')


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


def inside(key, folder):
    root = same_path(folder)
    return key == root or key.startswith(root.rstrip(os.sep) + os.sep)


def shown(line):
    return line.replace('\r', '\\r')


def joined(rows):
    return '\n'.join(rows) + '\n'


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
    """(name, first, last).  A body ends only where that is plain; otherwise it runs on, so that nothing in it is missed."""
    out = []
    end = len(lines) - 1
    for i, line in enumerate(lines):
        m = PY_DEF.match(line)
        if m:
            ind, last = len(m.group(1)), end
            for j in range(i + 1, len(lines)):
                if (PY_DEF.match(lines[j]) or DECORATOR.match(lines[j])) and indent(lines[j]) <= ind:
                    last = j - 1
                    break
            out.append((m.group(2), i, last))
        for m in LAMBDA_DEF.finditer(line):
            out.append((m.group(1), i, i))
        if not shell:
            continue
        for m in SH_DEF.finditer(line):
            opener = m.group(3)
            if not opener:
                following = next((x.lstrip() for x in lines[i + 1:] if x.strip()), '')
                if not following.startswith(('{', '(')):
                    continue
            closer = {'{': '}', '(': ')'}.get(opener)
            tail = line[m.start(3):].rstrip()
            single = closer is not None and tail.endswith(closer) and tail.count(opener) <= tail.count(closer)
            out.append((m.group(1) or m.group(2), i, i if single else end))
    return out


def uses_of(lines, names):
    """The names of this text's functions that occur in each line, in any position."""
    plain = {n for n in names if n.isidentifier()}
    other = sorted(names - plain)
    return [(set(WORD.findall(line)) & plain) | {n for n in other if n in line} for line in lines]


def analyse(lines, shell):
    funcs = functions(lines, shell)
    defined = {name for name, _, _ in funcs}
    direct = {n: {} for n in NAMES}
    of_line = [set() for _ in lines]
    for i, line in enumerate(lines):
        for name, rx in RX:
            hits = {m.group(0).strip() for m in rx.finditer(line)}
            if hits:
                direct[name][i] = sorted(hits)
                of_line[i].add(name)
        called = {'call:%s' % m.group(1) for m in BARE_CALL.finditer(line) if m.group(1) not in defined and m.group(1) not in NOT_CALLS}
        if called:
            name = 'indirect_or_dynamic'
            direct[name][i] = sorted(called.union(direct[name].get(i, ())))
            of_line[i].add(name)
    for i in range(len(lines) - 1):
        if lines[i].rstrip().endswith('\\'):
            for name in of_line[i]:
                direct[name].setdefault(i + 1, ['continuation'])
                of_line[i + 1].add(name)
    uses = uses_of(lines, defined)
    reach = {name: set() for name in defined}
    changed = True
    while changed:
        changed = False
        for name, first, last in funcs:
            new = set()
            for j in range(first, last + 1):
                new |= of_line[j]
                for used in uses[j]:
                    new |= reach[used]
            if not new <= reach[name]:
                reach[name] |= new
                changed = True
    via = {n: {} for n in NAMES}
    for i, used in enumerate(uses):
        for func in sorted(used):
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


def render(head, lines, direct, via, words, shell):
    rows = [head, 'False positives are kept.  One line can be in several categories.', '']
    for name in NAMES:
        d, v = direct[name], via[name]
        rows.append('=== %s lines=%d by_pattern=%d via_function_only=%d' % (name, len(d) + len(v), len(d), len(v)))
        for i in sorted(d):
            rows.append('L%06d [%s] :: %s' % (i + 1, ' '.join(d[i]), shown(lines[i])))
        if v:
            rows.append('--- %s, via a function of this text' % name)
            for i in sorted(v):
                rows.append('L%06d [via %s] :: %s' % (i + 1, ' '.join(v[i]), shown(lines[i])))
        rows.append('')
    rows.append('=== %s (can start a process) %s' % (WORDS, 'lines=%d' % len(words) if shell else 'not applied (named *.py)'))
    for i in sorted(words):
        rows.append('L%06d [%s] :: %s' % (i + 1, ' '.join(words[i]), shown(lines[i])))
    return rows


def parsed(text):
    """What a listing holds: category -> {(line number, full text)}."""
    out, current = {}, None
    for row in text.split('\n'):
        if row.startswith('=== '):
            current = row.split()[1]
            out.setdefault(current, set())
        elif current and row.startswith('L'):
            m = ROW.match(row)
            if m:
                out[current].add((int(m.group(1)), row[m.end():]))
    return out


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


def self_test(ns):
    n, bad = 0, []
    lines = [f for f, _ in FORMS] + [f for f, _, _ in SOLE]
    direct, via, words = analyse(lines, True)
    got = parsed(joined(render('##### self test', lines, direct, via, words, True)))
    for i, (form, cat) in enumerate(FORMS):
        n += 1
        if (i + 1, form) not in got.get(cat, ()):
            bad.append('%r is not listed in %s' % (form, cat))
    for i, (form, cat, token) in enumerate(SOLE, len(FORMS)):
        n += 1
        if direct[cat].get(i) != [token] or (i + 1, form) not in got.get(cat, ()):
            bad.append('%r: %s found %r, expected %r alone, listed' % (form, cat, direct[cat].get(i), token))
    for lines, shell, expected in ((SYN_SH, True, SYN_SH_WANT), (SYN_PY, False, SYN_PY_WANT)):
        direct, via, words = analyse(list(lines), shell)
        got = parsed(joined(render('##### self test', lines, direct, via, words, shell)))
        for number, cat in expected:
            n += 1
            if (number, lines[number - 1]) not in got.get(cat, ()):
                bad.append('synthetic line %d %r is not listed in %s' % (number, lines[number - 1], cat))
    for text, refused in (('sudo x\n', True), ('rm -f /tmp/a\n', True), ('rm -f %sx\n' % ns['ALLOWED_RM'][0], False), ('echo a\n', False)):
        n += 1
        if bool(ssh_rules(ns, text)[1]) != refused:
            bad.append('the ssh_log.py rules on %r: refused is not %r' % (text, refused))
    return n, bad


def write_new(out_dir, name, rows):
    path = os.path.join(out_dir, name)
    with open(path, 'x', encoding='utf-8', errors='backslashreplace', newline='\n') as f:
        f.write(joined(rows))
    return path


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
        return ok

    def result(self, extra):
        self.say('RESULT %s checks=%d failed=%d items_compared=%d %s' % ('FAIL' if self.failed else 'PASS', self.n, self.failed, self.items, extra))


def bind_references(S):
    """The three references' bytes, or None when check E2 fails.  Nothing of them is used before this."""
    data = {name: rd(path) for name, path in REFERENCES.items()}
    compared, bad, want = 0, [], {}
    try:
        with open(REFS, 'rb') as f:
            raw = f.read()
    except OSError as exc:
        raw = None
        bad.append('%s cannot be read (%r): the references are not bound by SHA' % (REFS, exc))
    if raw is not None:
        S.say('REFERENCE_PINS %s %s' % (sha(raw), REFS))
        for row in raw.decode('utf-8', 'replace').splitlines():
            if not row.strip():
                continue
            part = row.split(None, 1)
            name = part[1].strip().lstrip('*').replace('\\', '/').rsplit('/', 1)[-1] if len(part) == 2 else ''
            if name not in REFERENCES or name in want or not HEX.fullmatch(part[0]):
                bad.append('unknown, repeated or unparsable line %r' % row)
            else:
                want[name] = part[0]
        for name in sorted(REFERENCES):
            if name not in want:
                bad.append('no SHA-256 for %s' % name)
                continue
            compared += 1
            if sha(data[name]) != want[name]:
                bad.append('%s is %s, not %s' % (REFERENCES[name], sha(data[name]), want[name]))
        compared += 1
        if not sha(data['ssh_log.py']).startswith(SSH_PREFIX):
            bad.append('%s is %s, not %s... as the specification names it' % (SSH_LOG, sha(data['ssh_log.py']), SSH_PREFIX))
    for name in sorted(REFERENCES):
        S.say('REFERENCE %s %s' % (sha(data[name]), REFERENCES[name]))
    ok = S.check('E2', "references = their full SHA-256; ssh_log.py also the specification's prefix", compared, bad,
                 'the three references, before any use; their pins are REFERENCES.sha256 of the freeze')
    return data if ok else None


def package_pins(data):
    pins, bad = {}, []
    for row in data.decode('utf-8', 'replace').splitlines():
        if not row.strip():
            continue
        part = row.split(None, 1)
        if len(part) != 2 or not HEX.fullmatch(part[0]):
            bad.append('unparsable line %r' % row)
            continue
        name = part[1].strip().lstrip('*')
        name = name[2:] if name.startswith('./') else name
        if name in pins:
            bad.append('package.sha256 names %s twice' % name)
        pins[name] = part[0]
    for name, digest in sorted(pins.items()):
        got = sha(rd(P + name))
        if got != digest:
            bad.append('package %s is %s, not %s' % (name, got, digest))
    return pins, bad


def read_inputs(named, pins):
    """Composition (E1) and pin comparisons (E1P) are counted apart."""
    pin_of = {same_path(P + name): name for name in pins}
    inputs, bad, pin_bad, seen, compared = [], [], [], set(), 0
    for path in named:
        data, key = rd(path), same_path(path)
        if key in seen:
            bad.append('%s is named twice' % path)
        seen.add(key)
        if not data:
            bad.append('%s is empty' % path)
        name = pin_of.get(key)
        if name is not None:
            compared += 1
            note = 'package pin %s' % name
            if sha(data) != pins[name]:
                pin_bad.append('%s is %s, not its pin %s' % (path, sha(data), pins[name]))
            if name not in REQUIRED:
                bad.append('%s is a package file, but none of the six texts to list' % path)
        else:
            note = 'no pin among these references; SHA recorded here'
            if inside(key, P):
                bad.append('%s is in the package folder and has no pin' % path)
            if not path.lower().endswith('.sh'):
                bad.append('%s is neither one of the six package texts nor a *.sh' % path)
            equal = sorted(n for n, d in pins.items() if d == sha(data))
            if equal:
                bad.append('%s has the bytes of package %s: it is no collector or poll probe' % (path, ', '.join(equal)))
        inputs.append({'path': path, 'key': key, 'name': name, 'data': data, 'text': data.decode('utf-8', 'replace'), 'note': note})
    for name in REQUIRED:
        n = sum(1 for x in inputs if x['name'] == name)
        if name not in pins:
            bad.append('package.sha256 has no pin for %s' % name)
        if n != 1:
            bad.append('package %s is named %d times at its package path, not once' % (name, n))
    further = [x for x in inputs if x['name'] is None]
    if len(further) != FURTHER:
        bad.append('%d further texts, not %d (post-start collector, poll4 probe)' % (len(further), FURTHER))
    if len({sha(x['data']) for x in further}) != len(further):
        bad.append('two further texts have the same bytes')
    return inputs, bad, compared, pin_bad


def pre_want(start_text, start_sha, saved, collect_sha, pins):
    blocks = re.findall(r"^PRE_WANT=\$\(cat <<'PRE_EOF'\n(.*?)^PRE_EOF$", start_text, re.S | re.M)
    rb_bad = [] if len(blocks) == 1 else ['%d PRE_WANT blocks in the start script, not 1' % len(blocks)]
    times = []
    for tag in ('QUERY_START|', 'QUERY_END|'):
        found = [x[len(tag):] for x in saved if x.startswith(tag)]
        if len(found) != 1:
            rb_bad.append('the saved read has %d %s lines, not 1' % (len(found), tag))
        times.append(','.join(found) or '?')
    want = []
    for row in blocks[0].splitlines() if len(blocks) == 1 else []:
        part = row.split(None, 1)
        if len(part) == 2 and HEX.fullmatch(part[0]):
            want.append((part[0], part[1]))
        else:
            rb_bad.append('unparsable PRE_WANT line %r' % row)
    read_241 = {}
    for row in saved:
        if row.startswith('FILE|'):
            part = row.split('|', 3)
            if len(part) == 4:
                read_241.setdefault(part[3], []).append((part[1], part[2]))
            else:
                rb_bad.append('unparsable FILE line %r' % row)
    if len({p for _, p in want}) != len(want):
        rb_bad.append('a path is in PRE_WANT twice')
    rebuilt = [(d, p[len(H) + 1:]) for d, p in want if p.startswith(H + '/' + RB_DIR)]
    others = [(d, p) for d, p in want if not p.startswith(H + '/' + RB_DIR)]
    if len(rebuilt) != 15:
        rb_bad.append('%d rebuild_cl526_01 paths in PRE_WANT, not 15' % len(rebuilt))
    table = ['PRE_WANT of %s %s' % (START, start_sha), 'beside %s %s (read %s to %s)' % (collect_sha, COLLECT, times[0], times[1]),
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
        table.append('NOT_ON_241_YET | %s | %s | %s | - (package cpu_probe.py %s)'
                     % (path[len(H) + 1:], digest, 'absent (%s)' % absent_mark if absent_mark in saved else 'absence not recorded', pins.get('cpu_probe.py')))
    if saved.count(absent_mark) != 1 or PROBE in read_241:
        probe_bad.append('the saved read does not show ctl/watch4 absent')
    table.append('The probe is not on 241 yet (as of that read): its digest is compared with the package only.')
    return table, (len(rebuilt), rb_bad), (len(others), probe_bad)


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
    if len(sys.argv) < 3:
        stop('usage: python -I -B extract_effects.py NEW_OUT_DIR FILE...')
    out_dir, named = sys.argv[1], sys.argv[2:]
    for folder in NO_OUTPUT_IN:
        if inside(same_path(out_dir), folder):
            stop('%s is inside %s: nothing is written there' % (out_dir, folder))
    if os.path.lexists(out_dir):
        stop('%s exists' % out_dir)

    S = Summary()
    S.say('EXTRACT_EFFECTS script_sha256=%s named=%d python=%s' % (sha(rd(os.path.abspath(__file__))), len(named), sys.version.split()[0]))

    # references; everything is read and bound before anything is written
    bound = bind_references(S)
    if bound is None:
        S.result('nothing written, nothing extracted')
        return 10
    pins, package_bad = package_pins(bound['package.sha256'])
    if START not in pins:
        stop('package.sha256 has no pin for %s' % START)
    start_text = rd(P + START, pins[START]).decode('utf-8', 'replace')
    ns = {'__name__': 'cl417_ssh_log_rules', '__file__': SSH_LOG}
    exec(compile(bound['ssh_log.py'], SSH_LOG, 'exec', dont_inherit=True), ns)  # main is not called
    saved = [x.rstrip('\r') for x in bound['collect.stdout.txt'].decode('utf-8', 'replace').split('\n')]
    inputs, input_bad, pin_compared, pin_bad = read_inputs(named, pins)

    try:
        os.makedirs(out_dir)
    except OSError as exc:
        stop('cannot make %s new: %r' % (out_dir, exc))

    # effects and rules, per text
    totals = {n: [0, 0] for n in NAMES}
    total_words = total_lines = 0
    written_n, written_bad, refused = 0, [], []
    rules = ['ssh_log.py %s: DENY = %s' % (sha(bound['ssh_log.py']), ns['DENY'].pattern), 'RM = %s  ALLOWED_RM = %r' % (ns['RM'].pattern, ns['ALLOWED_RM']),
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
        expected = {WORDS: {(i + 1, shown(lines[i])) for i in words}}
        listed = set(words)
        for name in NAMES:
            d, v = direct[name], via[name]
            totals[name][0] += len(d)
            totals[name][1] += len(v)
            listed |= set(d) | set(v)
            expected[name] = {(i + 1, shown(lines[i])) for i in set(d) | set(v)}
            S.say('  COUNT %-22s lines=%d by_pattern=%d via_function_only=%d' % (name, len(d) + len(v), len(d), len(v)))
        total_words += len(words)
        S.say('  COUNT %-22s %s' % (WORDS, 'lines=%d' % len(words) if shell else 'not applied (named *.py)'))
        S.say('  COUNT lines_listed=%d lines_in_no_category=%d' % (len(listed), len(lines) - len(listed)))
        out_path = write_new(out_dir, '%02d_%s.effects.txt' % (k, re.sub(r'[^A-Za-z0-9._-]', '_', base)), render(head, lines, direct, via, words, shell))
        item['written'] = parsed(rd(out_path).decode('utf-8'))
        for name in NAMES + (WORDS,):
            got = item['written'].get(name, set())
            written_n += len(expected[name])
            for number, line in sorted(expected[name] ^ got):
                written_bad.append('%s %s L%06d is not the same in the analysis and the written file: %r' % (base, name, number, line))

        hits, refuse = ssh_rules(ns, text)
        verdict = 'WOULD_REFUSE (%s)' % '; '.join(refuse) if refuse else 'WOULD_PASS'
        if refuse:
            refused.append((path, verdict, sorted({h[3] for h in hits if h[1] == 'REFUSED'})))
        rules.append('%s hits=%d %s' % (head, len(hits), verdict))
        S.say('  SSH_LOG_RULES hits=%d %s' % (len(hits), verdict))
        for rule, state, match, first, last, full in hits:
            rules.append('%s %s lines %d-%d match=%r' % (rule, state, first, last, match))
            S.say('    %s %s lines %d-%d match=%r' % (rule, state, first, last, match))
            for j, full_line in enumerate(full, first):
                rules.append('L%06d :: %s' % (j, full_line))
                S.say('      L%06d :: %s' % (j, full_line))
        rules.append('')
    for name in NAMES:
        d, v = totals[name]
        S.say('TOTAL %-22s lines=%d by_pattern=%d via_function_only=%d' % (name, d + v, d, v))
    S.say('TOTAL %-22s lines=%d' % (WORDS, total_words))

    table, rebuilt, probe = pre_want(start_text, pins[START], saved, sha(bound['collect.stdout.txt']), pins)
    for row in table:
        S.say('PRE_WANT %s' % row)

    by_name = {x['name']: x for x in inputs if x['name'] is not None}
    for name, number, cat, fragment in KNOWN:
        written_n += 1
        listing = by_name[name]['written'].get(cat, ()) if name in by_name else ()
        if not any(n == number and fragment in line for n, line in listing):
            written_bad.append('known line %s:%d (%r) is not in the written %s' % (name, number, fragment, cat))
    forms_n, forms_bad = self_test(ns)

    S.check('E1', 'inputs: the six package texts once each, and exactly two further *.sh', len(inputs), input_bad,
            'the named texts only; the two further texts have no pin here, their SHA is recorded')
    S.check('E1P', 'inputs: package texts = their pins', pin_compared, pin_bad, 'counts pin comparisons only')
    S.check('E2P', 'every package file = package.sha256', len(pins), package_bad, 'the files that package.sha256 names')
    S.check('E3', 'the rebuild_cl526_01 digests of PRE_WANT = the saved read of 241', rebuilt[0], rebuilt[1], 'as read then; not their state now')
    S.check('E4', "the probe digest of PRE_WANT = the package's; the probe is not on 241 yet", probe[0], probe[1],
            'no read of the probe on 241 exists to compare with')
    S.check('E5', 'forms, function linking and the ssh_log.py rules on synthetic texts', forms_n, forms_bad, 'these forms only; no proof of completeness')
    S.check('E6', 'written listings read back = the analysis; known lines of the pinned texts are in them', written_n, written_bad,
            'a dropped or changed row, and the known lines; no proof of completeness')
    S.say('SCOPE %d named texts, %d lines, read as text and never run.  Listed: what matches the patterns, uses the name of a function or class of the '
          'same text that reaches an effect, or is a shell command word.  Not visible: what a started program or the shell does in itself, effects inside '
          'modules that are not among the named texts, and code or values still encoded in these texts.  ssh_log.py verdicts are its two text rules; the '
          'host list and transport were not exercised.' % (len(inputs), total_lines))
    write_new(out_dir, 'SSH_RULES.txt', rules)
    write_new(out_dir, 'PRE_WANT.txt', table)
    for path, verdict, numbers in refused:
        S.say('SSH_LOG %s lines=%s %s' % (verdict, ','.join(map(str, numbers)), path))
    S.result('would_refuse=%d of %d (no send and no reshaping)' % (len(refused), len(inputs)))
    write_new(out_dir, 'SUMMARY.txt', S.rows)
    return 10 if S.failed else 0


if __name__ == '__main__':
    sys.exit(main())
