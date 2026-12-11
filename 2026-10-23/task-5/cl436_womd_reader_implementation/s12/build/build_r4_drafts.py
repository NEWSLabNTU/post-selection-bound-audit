"""CL436: gap table file revision r4 (CL549's "gap table r3" after its review) and items A to F revision 2.

r4 is r3 with: the premise and the blocking paragraph rewritten; rows replaced by number; R8, R9, R10 moved to part 甲;
R26 to R28 added. Rows not named are copied. Quoted clauses come from the source files, never by hand. No earlier file
is written.
"""
import difflib
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
SRC = {'spec': (T5 / 'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md',
                '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'),
       's03': (T5 / 'cl461_cl436_supplement_03/PROMPT_CL436_SUPPLEMENT_03.md',
               '373de1eab5374cbfe5cf3e0546f2db9fcbc1b33b5c3502d12496f0fcee5a910e')}


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


text = {}
for k, (p, want) in SRC.items():
    need(sha(p) == want, 'digest of ' + p.name)
    text[k] = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
ap = S / 'stage/dev33/governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
need('%s  governing/%s' % (sha(ap), ap.name) in (S / 'stage/dev33.tar.sha256').read_text(encoding='utf-8'),
     'addendum 04 differs from the member table')
text['add'] = ap.read_bytes().decode('utf-8').replace('\r\n', '\n')


def line(key, n):
    return '> ' + text[key].split('\n')[n - 1].strip()


def one(doc, pred, what):
    hit = [i for i, x in enumerate(doc) if pred(x)]
    need(len(hit) == 1, 'anchor: ' + what)
    return hit[0]


def rid(x):
    m = re.match(r'^\| \**(R\d+[a-d]?)\** \|', x)
    return m.group(1) if m else None


parts = (S / 'src/GAPS_ROWS_r4.md').read_text(encoding='utf-8').split('@@')
got = {p.split('\n', 1)[0]: p.split('\n', 1)[1].rstrip('\n').split('\n') for p in parts if p.strip()}
need(sorted(got) == ['BLOCKING', 'NEWROWS', 'PREMISE', 'ROWS'], 'parts')
old_path = S / 'src/SECTION_RELEASE_GAPS_r3.md'
old = old_path.read_text(encoding='utf-8').rstrip('\n').split('\n')
doc = list(old)
doc[0] = '## 冻结之前要你定的缺口（第 3 版，文件修订号 r4；我没有改代码）'
doc[2] = ('取代文件修订号 r3（`%s`，未交付，复审驳倒了其中的前提 P 与多处结论）及第 2 版。依据 CL542 第 1 节第 4、5 条与 CL549 裁定'
          '（`d149216eaf14b2260ef3a031c3b3dbe29697e25db20268d654c7fad2dc390951`）。每一条是我的提议，由你与用户裁定；我不设阈值，不提前动手。'
          % sha(old_path))
doc[4] = doc[4].replace('两次只读对抗审查', '三次只读对抗审查')
doc[one(doc, lambda x: x.startswith('- **前提 P**'), 'premise')] = got['PREMISE'][0]
doc[one(doc, lambda x: x.startswith('R13a 是 CL542'), 'blocking')] = got['BLOCKING'][0]
for row in got['ROWS']:
    k = rid(row)
    need(k is not None, 'row id: ' + row[:40])
    doc[one(doc, lambda x: rid(x) == k, k)] = row
move = [doc.pop(one(doc, lambda x: rid(x) == k, k)) for k in ('R8', 'R9', 'R10')]
at = one(doc, lambda x: rid(x) == 'R24', 'R24') + 1
doc[at:at] = move + got['NEWROWS']
new = '\n'.join(doc) + '\n'
ids = [rid(x) for x in doc if rid(x)]
need(len(ids) == len(set(ids)), 'a row number repeats')
for x in doc:
    if rid(x):
        need(x.count('|') == 8, 'column count in ' + rid(x))

items = (S / 'src/ITEMS_A_F_BODY_r2.md').read_text(encoding='utf-8')
marks = {'@@ITEMS1_SHA@@': sha(S / 'src/SECTION_12_ITEMS_A_TO_F.md'),
         '@@SKETCH_SHA@@': sha(S / 'src/SKETCH_D_dev33_not_applied_r2.diff'), '@@S03L39@@': line('s03', 39)}
for n in (12, 14, 41, 43, 49, 445, 456, 460, 503):
    marks['@@SPEC%d@@' % n] = line('spec', n)
for n in (233, 559, 574, 646):
    marks['@@ADD%d@@' % n] = line('add', n)
for mark, value in marks.items():
    need(items.count(mark) == 1, 'marker ' + mark)
    items = items.replace(mark, value)
need('@@' not in items and '@@' not in new, 'left marker')
outs = {'src/SECTION_RELEASE_GAPS_r4.md': new, 'src/SECTION_12_ITEMS_A_TO_F_r2.md': items,
        'records/D15_gaps_r3_vs_r4.diff': ''.join(difflib.unified_diff(
            [x + '\n' for x in old], [x + '\n' for x in doc], 'SECTION_RELEASE_GAPS_r3.md', 'SECTION_RELEASE_GAPS_r4.md'))}
need(not any((S / k).exists() for k in outs), 'output exists')
for k, v in outs.items():
    with open(str(S / k), 'x', encoding='utf-8', newline='\n') as f:
        f.write(v)
    print(k, sha(S / k))
print('rows %d, replaced %d, moved 3, added %d' % (len(ids), len(got['ROWS']), len(got['NEWROWS'])))
