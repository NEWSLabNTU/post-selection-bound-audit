"""CL436, note 02 r2 clause A2: which child processes the two running sequences can start, as a listing.

Reads named files only: the members of dev32 and dev33 by their digest lists, and the scripts deployed with both
sequences by their T00 records. Prints every process-creating line. It also prints every line of those files that holds
one of the command names of other tasks seen in this account's process table (records/SSH_r14_state_note02.txt), only
for the files that create processes: a command line of a stand-in process can only carry such a name if the code puts it
there. Judges nothing; what the other tasks' watchers match is not known here.
"""
import hashlib
import pathlib
import re

S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
T5 = R.parent
SPAWN = re.compile(r'subprocess\.(run|Popen|call|check_call|check_output)\(|os\.(system|fork|exec\w*|spawn\w*|popen)\(|'
                   r'multiprocessing|\bnohup\b|\bsetsid\b')
OTHERS = ('cl308_w2_launcher', 'chain.sh', 'stage.sh', 'cl308_gpu', 'train_entry', 'job_formal_local')
files = {}
for name, base, sums in (('dev32', R / 's10/stage/dev32', R / 's10/stage/dev32.tar.sha256'),
                         ('dev33', S / 'stage/dev33', S / 'stage/dev33.tar.sha256')):
    for line in sums.read_text(encoding='utf-8').splitlines()[1:]:
        if line[66:].endswith(('.py', '.sh')):
            files.setdefault(line[:64], ('%s:%s' % (name, line[66:]), base / line[66:]))
for rec in (R / 's11/records/T00_TEST_SCRIPTS.txt', S / 'records/T00_TEST_SCRIPTS.txt'):
    for line in rec.read_text(encoding='utf-8').splitlines()[1:]:
        p = line.split(' | ')
        if len(p) == 3 and p[0].endswith(('.py', '.sh')):
            files.setdefault(p[2], (p[0], T5 / p[0]))
checked = mismatched = spawning = 0
for want, (label, path) in sorted(files.items(), key=lambda x: x[1][0]):
    b = path.read_bytes()
    checked += 1
    mismatched += hashlib.sha256(b).hexdigest() != want
    lines = b.decode('utf-8', 'replace').split('\n')
    hit = [(i + 1, x.strip()) for i, x in enumerate(lines) if SPAWN.search(x)]
    if not hit:
        continue
    spawning += 1
    print('##', label)
    for n, x in hit:
        print('   spawn %d | %s' % (n, x[:180]))
    for i, x in enumerate(lines):
        for o in OTHERS:
            if o in x:
                print('   name  %d | %s | %s' % (i + 1, o, x.strip()[:150]))
print('files', checked, '| digest differences', mismatched, '| files that create processes', spawning)
