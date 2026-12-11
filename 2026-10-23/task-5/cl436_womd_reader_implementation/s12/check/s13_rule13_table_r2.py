"""CL436, discipline v3 rule 13: the classified list for the report.

Reads two named records of this task (S09 r2, S12) and nothing else. The classification and the notes on outputs are my
reading of those records and of S10 and S11; the commands are printed from the records.

  K1 content read recursively over the task root (or wider)
  K2 content read recursively inside another task's directory or an outside directory on 241
  K3 traversal by name outside this task's directory (some hash or then read the named matches)
  K4 multi-file reads or searches outside, without recursion (whether rule 13 covers them is for the reviewer)
During CL298 (11-18 23:52 to 11-20 22:20) CL298's own directory counts as this session's task directory.
"""
import pathlib
import re

REC = pathlib.Path(__file__).resolve().parent.parent / 'records'
NOTE = {
    'A001': ('K1', 'whole task root, every *.md opened', 'file paths only (-l), plus a listing of the root'),
    'A007': ('K1', 'whole task root, every *.py opened', 'one path, then lines of cl100 ego_scorer.py'),
    'A022': ('K1', 'whole task root (../..), files of two given names opened', 'code lines of cl244_run.py, cl245_run.py, cl290_core.py copies'),
    'A067': ('K1', 'whole task root, every *.json opened', 'five paths (-l)'),
    'A080': ('K1', 'whole task root, every *.md opened', 'five paths (-l); code lines of this task'),
    'A091': ('K1', 'task root, scratch, file history and session directory: files changed after 11:40 and under 300 KB, '
                   'each piped to sha256sum', 'counts, digest matches for two prefixes, paths'),
    'B001': ('K1', 'whole task root, no file filter (Grep tool)', 'paths only'),
    'B002': ('K1', 'whole task root, every *.py opened (Grep tool)', 'paths only'),
    'A013': ('K2', 'cl259 directory, files named cl259_run.py', 'a path, code lines, a listing'),
    'A014': ('K2', 'cl131 tools/cl131, all files', 'code lines (names of truth fields, no values)'),
    'A015': ('K2', 'cl131_post_seed2_tools, all files, the ssh logs of all tasks included', 'code lines'),
    'A054': ('K2', 'cl308 directory, every *.py', 'paths (-l), a listing'),
    'A057': ('K2', 'cl211 directory, every *.json', 'paths (-l), a listing, lines of its report'),
    'A068': ('K2', 'cl213 directory, all files', 'paths (-l), a listing'),
    'A074': ('K2', 'cl250 directory, every *.py', 'code lines'),
    'A079': ('K2', 'cl211 and cl213 directories, all files', 'training-side paths with counts'),
    'A102': ('K2', 'cl250, cl196, cl213 directories, every *.py', 'code lines, a listing of cl250, paths'),
    'A106': ('K2', 'cl196, cl250, cl193, cl206, cl208 directories, all files', 'paths only (-l)'),
    'A109': ('K2', 'cl193 sources, all files', 'paths (-l), one line of the reader specification'),
    'A119': ('K2', 'cl250 directory, all files, logs and records included',
             'three lines: base64 of run_a2_a3.sh inside a deploy script and its ssh request copy, one launch line'),
    'C015': ('K2', '241: cl308 work/logs and work/status, all files', 'a listing and gate key names; search prints names and counts'),
    'C032': ('K2', 'ssh log directory of all tasks: every meta.json', 'call numbers, return codes, times of matching digests'),
    'C051': ('K2', 'ssh log directory of all tasks: every meta.json', 'call numbers, return codes, times of matching digests'),
    'A021': ('K3', None, 'paths and 16-character digests of CL259 and CL290 real per-window files (derived from '
                         'development truth); the hashing read their bytes'),
    'A056': ('K3', None, '241: CL308 work and the label-free evaluation ledger root: file names, key names and types'),
    'A086': ('K3', None, '241: phase_b directories of the evaluation ledgers: ledger directory names, code digests'),
    'C007': ('K3', None, '241: a CL308 data partition: one status line, counts'),
    'C013': ('K3', None, '241: training shard and code directories: names, import states'),
    'C014': ('K3', None, '241: one training shard: names, key names, shapes of one scene'),
    'C016': ('K3', None, 'push-59 staging directory: names matched, matches hashed'),
    'C035': ('K3', None, '241: training-side directory names to depth 3; also top-level names on /mnt/toshiba, '
                         "other users' directory names among them"),
    'C042': ('K3', None, '241: cl131 and womd_eval trees by name to depth 4: the find failed, digests of seven named files'),
    'C044': ('K3', None, '241: probe environments by name: *_pb2.py names'),
}
K3 = ('A002 A003 A004 A016 A021 A027 A034 A045 A048 A051 A052 A056 A062 A065 A066 A069 A071 A073 A075 A078 A085 A086 A088 '
      'A089 A101 A103 A104 A105 A108 A112 C007 C013 C014 C016 C035 C042 C044').split()
DEFAULT = 'by the command: names or paths, some with digests or lines of the one code or document file named next'
K4_ALSO = {'A012': 'one ssh log directory, glob', 'A107': 'two named cl250 scripts'}
K4_DROP = {7: "CL298's own directory", 26: "this task's own directory", 28: 'the same command as A112'}

entries, cur = {}, None
for line in (REC / 'S09_rule13_inventory_r2.txt').read_text(encoding='utf-8').split('\n'):
    m = re.match(r'^([ABC]\d{3}) (\d\d-\d\d \d\d:\d\d:\d\d|no timestamp)(.*)$', line)
    if m:
        cur = m.group(1)
        entries[cur] = {'time': m.group(2), 'head': m.group(3).strip(), 'body': []}
    elif line.startswith('##'):
        cur = None
    elif cur and line.startswith('    '):
        entries[cur]['body'].append(line.strip())


def show(label, cls, where, seen):
    e = entries[label]
    print('%s %s %s' % (cls, label, e['time']))
    if where:
        print('   range   ', where)
    print('   at      ', e['head'][:300])
    for line in e['body']:
        print('   output  ' if line.startswith('output') else '   command ', line.split('; file-like names')[0])
    print('   appeared', seen)


count = {'K1': 0, 'K2': 0, 'K3': 0}
for cls in ('K1', 'K2'):
    print('## ' + cls)
    for label, (c, where, seen) in NOTE.items():
        if c == cls:
            show(label, cls, where, seen)
            count[cls] += 1
print('## K3')
for label in K3:
    c, where, seen = NOTE.get(label, ('K3', None, DEFAULT))
    show(label, 'K3', where, seen)
    count['K3'] += 1
print('## K4')
n4 = 0
for line in (REC / 'S12_rule13_other_forms.txt').read_text(encoding='utf-8').split('\n'):
    m = re.match(r'^E(\d{3}) ', line)
    if m and int(m.group(1)) not in K4_DROP:
        print('K4', line[:330])
        n4 += 1
for label, where in K4_ALSO.items():
    show(label, 'K4', where, 'code lines, digests or counts')
    n4 += 1
print('not listed in K4:', K4_DROP)
print('## counts', count, 'K1-K3 total', sum(count.values()), '| K4', n4)
