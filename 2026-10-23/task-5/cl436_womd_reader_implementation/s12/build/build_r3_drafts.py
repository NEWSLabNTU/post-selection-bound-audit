"""CL436: gap table r3 and report 12's items A to F. Quoted clauses come from the source files, never by hand."""
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
SRC = {
    'cor': (R / 'CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md',
            'aa875d69fd688a7052e2b82078275312d42eb1037af8dc1cb68d0533688141a9'),
    'spec': (T5 / 'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md',
             '6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12'),
    's03': (T5 / 'cl461_cl436_supplement_03/PROMPT_CL436_SUPPLEMENT_03.md',
            '373de1eab5374cbfe5cf3e0546f2db9fcbc1b33b5c3502d12496f0fcee5a910e'),
}


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


text = {}
for k, (p, want) in SRC.items():
    raw = p.read_bytes()
    need(hashlib.sha256(raw).hexdigest() == want, 'digest of ' + p.name)
    text[k] = raw.decode('utf-8').replace('\r\n', '\n')
ap = S / 'stage/dev33/governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
raw = ap.read_bytes()
need('%s  governing/%s' % (hashlib.sha256(raw).hexdigest(), ap.name) in (S / 'stage/dev33.tar.sha256').read_text(encoding='utf-8'),
     'addendum 04 differs from the member table')
text['add'] = raw.decode('utf-8').replace('\r\n', '\n')


def line(key, n):
    return '> ' + text[key].split('\n')[n - 1].strip()


cor = text['cor']
need(cor.count('\n## 附录') == 1, 'appendix anchor')
cor = cor[:cor.index('\n## 附录')]
need(cor.count('\n## 3 ') == 1 and cor.count('\n## 4 ') == 1, 'section anchors')
sec = cor[cor.index('\n## 3 ') + 1:cor.index('\n## 4 ')].rstrip('\n').split('\n')
quote = '\n'.join(('> ' + x[3:]) if x.startswith('## ') else ('> ' + x).rstrip() for x in sec)
jobs = {
    'SECTION_RELEASE_GAPS_r3.md': ('GAPS_BODY_r3.md', {
        '@@R2_SHA@@': hashlib.sha256((S / 'src/SECTION_RELEASE_GAPS_r2.md').read_bytes()).hexdigest(),
        '@@SECTION3@@': quote}),
    'SECTION_12_ITEMS_A_TO_F.md': ('ITEMS_A_F_BODY.md', {
        '@@SKETCH_SHA@@': hashlib.sha256((S / 'src/SKETCH_D_dev33_not_applied.diff').read_bytes()).hexdigest(),
        '@@SPEC12@@': line('spec', 12), '@@SPEC43@@': line('spec', 43), '@@SPEC49@@': line('spec', 49),
        '@@SPEC503@@': line('spec', 503), '@@ADD559@@': line('add', 559), '@@ADD574@@': line('add', 574),
        '@@S03L39@@': line('s03', 39)}),
}
done = {}
for out, (body, marks) in jobs.items():
    t = (S / 'src' / body).read_text(encoding='utf-8')
    for mark, value in marks.items():
        need(t.count(mark) == 1, '%s in %s' % (mark, body))
        t = t.replace(mark, value)
    need('@@' not in t and not (S / 'src' / out).exists(), 'left marker or existing output: ' + out)
    done[out] = t
for out, t in done.items():
    with open(str(S / 'src' / out), 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print(out, hashlib.sha256((S / 'src' / out).read_bytes()).hexdigest())
