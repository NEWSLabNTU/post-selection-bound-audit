"""Version 02 of build_packet_01.py: also replaces server host names. Build the cross-family review packet for the NDPNet T1 final candidates (coordinator ruling 12-24 13:14, item 3).

usage: build_packet_01.py <T5 root> <out dir>
Every input is checked against a pinned digest (candidates: gate digests after fill; kit05 files: kit05 FILES.json;
reader files: p01 FILES.json; the two side files: their own digests). The copy in the packet is scrubbed:
server addresses and account folders become placeholders, nothing else changes. Code lines get their real line number.
Writes PACKET_XREVIEW_T1_20261224.md and BUILD_RECORD_01.json in <out dir>, new files only. Sends nothing.
"""
import hashlib, json, os, re, sys

T5, OUT = sys.argv[1], sys.argv[2]
K = os.path.join(T5, 'cl1329_keyan11')
KIT = os.path.join(K, 'ndp_t1', 'r5', 'kit05', 't1')
P01 = os.path.join(K, 'ndp_s5_port', 'nl04', 'code')
PRE = os.path.join(K, 'ndp_t1_prelaunch')
HEAD = os.path.join(OUT, 'HEAD_XREVIEW_T1_02.md')
KIT_FILES_SHA = 'ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6'
P01_FILES_SHA = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
CANDIDATES = [
    ('A1', 'WALK_NDP_T1_FINAL01_20261224.md', '5d7e621925e712416f9a8272fc2a7273cc55c43284631725d59f3794d004dc5d', '走查表定稿候选'),
    ('A2', 'EVIDENCE_NDP_T1_FINAL01_20261224.md', 'fa976e1f8c9ac97987576e6c1a472cf187f5a3f9de06c180c1e8cefb93d8f036', '证据清单定稿候选'),
    ('A3', 'RELEASE_NDP_T1_FINAL01_20261224.md', '9740b590b08882e5aa02f41c59fc60420fbcd405a08ff8dbb5a8f125d54657df', '放行件定稿候选'),
]
KIT_ORDER = ['t1_outer.py', 't1_run.py', 't1_site.py', 'entry37.py', 'seal37.py', 'flags31.py', 'fde33.py', 'win35.py',
             'accept30.py', 't1_judge_r2.py', 't1_prog36.py', 'bind_pc.py', 'env_link_pc.py', 'training30.py']
M = 'tree/cl436_womd_reader_implementation/k31_cl1027/'
D35 = 'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/'
L162 = 'tree/cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/'
SIDE = [
    ('C1', os.path.join(K, 'dense_t1_sum', 'join_supp', 'code241', 'provider24.py'),
     '17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709', 'DenseTNT 的真值来源（旁证）'),
    ('C2', os.path.join(K, 'ndp_t1', 'r5', 'l241', 'chk10a_01.py'),
     '9500304855db007f4a517346cec06437e8aa8dda6f20b3a4e62fcff7093497da', '第 10a 步检查程序'),
]
READER = ['source5.py', 'site_custody.py', M + 'cl1257_main/main.py', M + 'cl1257_main/r9_input.py',
          M + 'cl1257_main/primitives.py', M + 'cl1257_main/adapter_r3.py', M + 'cl1257_main/parent30.py',
          M + 'cl1257_main/paper1309.py', M + 'cl1257_main/paper23.py', M + 'cl1257_main/paper24.py',
          M + 'cl1257_main/paper29.py', M + 'cl1257_main/tables29.py', M + 'cl1114_h/policies/policies.py',
          L162 + 'core.py', L162 + 'features_v1.py', M + 'cl1084_g/candidate/reader_r2.py',
          M + 'cl1084_g/candidate/ledger.py', D35 + 'cl298/cl298_core.py']
LISTED = [M + 'cl1257_main/basis1308.py', M + 'cl1257_main/dual1308.py', M + 'cl1257_main/gain20.py',
          M + 'cl1257_main/tables21.py', M + 'cl1257_main/executed29.py', M + 'cl1257_main/paper_routes23.py',
          M + 'cl1257_main/receipt_args.py', M + 'cl1257_main/receive30.py', M + 'cl1257_main/same_pass.py',
          M + 'cl1257_main/fixed_history_pc.py', M + 'cl1114_h/projection/projected.py', D35 + 'cl298/cl247_core.py',
          D35 + 'womdr/common.py', D35 + 'womdr/draws.py', D35 + 'womdr/items18.py', D35 + 'womdr/projection_sign.py',
          D35 + 'womdr/projection_sign_joint.py', D35 + 'womdr/projection_bindings.py', D35 + 'womdr/step1a.py',
          D35 + 'womdr/writers.py', D35 + 'womdr/item11.py', D35 + 'frozen/cl172_analysis.py']
IP = r'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.]*\d)'
SCRUB = [  # (name, pattern, replacement), applied in this order to the packet copy only
    ('ipv4', IP, '<HOST-IP>'),
    ('host name', r'(?i)newslab-server-?(\d+)', r'<HOST-NAME-\1>'),
    ('evo account folder', r'/mnt/evo/thsxw', '<EVO>'),
    ('home account folder', r'/home/thsxw', '<HOME>'),
    ('account name', r'thsxw', '<USER>'),
    ('pc user folder', r'(?i)C:[\\/]+Users[\\/]+12254', '<PC-HOME>'),
    ('email', r'[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}(?![\w])', '<EMAIL>'),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(c, m):
    if not c:
        sys.exit('STOP ' + m)


def read_pinned(path, want, what):
    b = open(path, 'rb').read()
    need(sha(b) == want, '%s digest observed %s expected %s' % (what, sha(b), want))
    return b


def scrub(text, counts):
    for name, pat, rep in SCRUB:
        text, n = re.subn(pat, rep, text)
        counts[name] = counts.get(name, 0) + n
    return text


def numbered(text):
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines = lines[:-1]
    return '\n'.join('%5d| %s' % (i, l) for i, l in enumerate(lines, 1)) + '\n', len(lines)


kit_list = json.loads(read_pinned(os.path.join(KIT, 'FILES.json'), KIT_FILES_SHA, 'kit05 FILES.json'))
p01_list = json.loads(read_pinned(os.path.join(P01, 'FILES.json'), P01_FILES_SHA, 'p01 FILES.json'))
kit_py = sorted(k for k in kit_list if k.endswith('.py'))
need(sorted(KIT_ORDER) == kit_py, 'kit05 python files differ from the attach list: %s' % kit_py)
parts, record, totals = [], dict(inputs=[], listed_only=[], scrub_counts={}), {}

head = open(HEAD, 'rb').read()
parts.append(scrub(head.decode('utf-8'), totals).rstrip('\n') + '\n')
record['head'] = dict(file=os.path.basename(HEAD), sha256=sha(head))


def attach(label, shown, raw, title, code):
    counts = {}
    t = scrub(raw.decode('utf-8'), counts)
    for k, v in counts.items():
        totals[k] = totals.get(k, 0) + v
    if code:
        body, n = numbered(t)
        block = '````python\n' + body + '````\n'
    else:
        n = len(t.rstrip('\n').split('\n'))
        block = t.rstrip('\n') + '\n'
    parts.append('===== 附件 %s：%s（%s；SHA-256 %s；%d 行）=====\n\n%s' % (label, shown, title, sha(raw), n, block))
    record['inputs'].append(dict(label=label, file=shown, sha256=sha(raw), bytes=len(raw), lines=n,
                                 scrub={k: v for k, v in counts.items() if v}))


for label, name, want, title in CANDIDATES:
    attach(label, 'cl1329_keyan11/ndp_t1_prelaunch/' + name, read_pinned(os.path.join(PRE, name), want, name), title, False)
for i, name in enumerate(KIT_ORDER, 1):
    attach('B%d' % i, 'kit05/t1/' + name, read_pinned(os.path.join(KIT, name), kit_list[name], name), '正式工具包 kit05', True)
for label, path, want, title in SIDE:
    attach(label, os.path.relpath(path, T5).replace('\\', '/'), read_pinned(path, want, path), title, True)
for i, rel in enumerate(READER, 3):
    attach('C%d' % i, 'p01/' + rel, read_pinned(os.path.join(P01, rel), p01_list[rel], rel), '读本包 p01', True)
rows = []
for rel in LISTED:
    b = read_pinned(os.path.join(P01, rel), p01_list[rel], rel)
    rows.append('- p01/%s：SHA-256 %s，%d 字节' % (rel, sha(b), len(b)))
    record['listed_only'].append(dict(file=rel, sha256=sha(b), bytes=len(b)))
parts.append('===== 附件 D：读本包里没附全文的模块（%d 份；与 S5 正控同一份包的同一字节）=====\n\n%s\n'
             % (len(rows), scrub('\n'.join(rows), totals)))
packet = '\n'.join(parts)
pb = packet.encode('utf-8')
left = {name: len(re.findall(pat, packet)) for name, pat, _ in SCRUB}
need(not any(left.values()), 'scrub left matches: %s' % left)
os.makedirs(OUT, exist_ok=True)
pp = os.path.join(OUT, 'PACKET_XREVIEW_T1_20261224_02.md')
with open(pp, 'xb') as f:
    f.write(pb)
record.update(scrub_counts=totals, packet=os.path.basename(pp), packet_sha256=sha(pb), packet_bytes=len(pb),
              packet_lines=packet.count('\n'), attachments=len(record['inputs']), kit_files_sha256=KIT_FILES_SHA,
              p01_files_sha256=P01_FILES_SHA, script_sha256=sha(open(os.path.abspath(__file__), 'rb').read()))
rb = (json.dumps(record, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
with open(os.path.join(OUT, 'BUILD_RECORD_02.json'), 'xb') as f:
    f.write(rb)
print('attachments %d (A3 B14 C%d) listed_only %d' % (len(record['inputs']), len(SIDE) + len(READER), len(rows)))
print('scrub counts %s' % json.dumps(totals))
print('packet %s bytes %d lines %d sha256 %s' % (pp, len(pb), record['packet_lines'], sha(pb)))
print('record sha256 %s' % sha(rb))
