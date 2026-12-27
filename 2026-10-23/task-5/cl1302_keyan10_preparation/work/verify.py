"""Recheck authorised desktop documentary evidence. AST only, never import targets."""
from base import *
import zipfile
accepted='design auto3 custody2 site2 dense ndp wf'.split()
declined='auto auto2 custody site'.split()
def tsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def receipt(p,ok):
    c=p.with_name('CLAIMS_'+p.stem+'.txt')
    r=lines(c)
    assert r[1]=='draft sha256 after fill: '+sha(p) and r[-1]=='RESULT: '+('PASS' if ok else 'REFUSE'),p
    assert ('flags: 0' in r)==ok and '{{NOW}}' not in p.read_text(encoding='utf8')
    return c
def review(tag,ok=True):
    p=E/lines(E/'work'/(tag+'.in'))[0]
    c=receipt(p,ok)
    claims=lines(c)
    refs=tsv(E/'work'/(tag+'.refs'))
    out=[]
    for r in refs:
        k=r['key']
        q=identify(k)
        assert str(q)==r['path'] and sha(q)==r['sha256'],(p,k)
        assert any(s.startswith(r['claim']+' sha ') and s.endswith(' | MATCH') and r['sha256'] in s for s in claims)
        role='owner or registration' if k in ('G00','H02','G24','Q01','B09','B10','F04','F05','F06','H29','N25','D02','A53') else 'tool or rule' if k in ('H91','H92','G22','G23','V73','V74') else 'receipt' if q.name.startswith('CLAIMS_') else 'context only' if k in ('H00','Q13','G01','V83','L16') else 'evidence within cited scope'
        out.append((p.relative_to(E).as_posix(),k,r['claim'],role,str(q),sha(q)))
    return p,c,out
def old():
    for k,c in [('H00','V82'),('H26','H27'),('G01','G03'),('L07','L27')]:
        assert doc(c)[1].endswith(sha(identify(k))) and doc(c)[-1]=='RESULT: PASS'
    assert len(doc('G02'))==70
    for k,root in [('G02',D),('V85',E),('V86',E)]:
        for r in tsv(identify(k)):
            p=root/r['member']
            assert p==Path(r['absolute_path']) and p.stat().st_size==int(r['bytes']) and sha(p)==r['sha256'],p
    for t in ('auto','site'):
        idx=E/t/('INDEX_'+t.upper()+'_CL1302.tsv')
        with zipfile.ZipFile(E/('CL1302_'+t.upper()+'_20261215.zip')) as z:
            assert z.testzip() is None and z.namelist()==[a['member'] for a in tsv(idx)]+[idx.relative_to(E).as_posix()]
            assert all(z.read(s)==(E/s).read_bytes() for s in z.namelist())
    assert sha(identify('G24'))=='a4a0b614fdec890c7923e02d1279f2d9b2412a438bd95c07a3453ed83a2c188e'
    orig=doc('G00')
    rows=[l.split('\t') for l in doc('G24')[1:]]
    assert [int(l[3].split(' L')[-1]) for l in rows]==[i for i in range(7,46) if orig[i-1]]
    for l in rows:
        assert row('G00',int(l[3].split(' L')[-1]))==l[5] and l[4]==sha(identify('G00'))
    assert {l[0] for l in rows}==set('1234')
    assert min(('L08','L10','L16'),key=lambda x:sha(identify(x)))=='L16'
    initial=[E/'work'/('gate_'+Path(lines(E/'work'/(k+'.in'))[0]).stem+'.txt') for k in accepted+declined]
    assert min(initial,key=sha)==identify('V84')
def checks():
    old()
    for p in E.rglob('*.py'):ast.parse(p.read_text(encoding='utf-8-sig'))
    for p in E.rglob('*.tsv'):
        with p.open(encoding='utf-8-sig',newline='') as f:a=list(csv.reader(f,delimiter='\t'))
        assert len(a)>1 and all(len(r)==len(a[0]) for r in a),p
    for r in tsv(identify('Z03')):
        assert sha(E/'wf142/r3'/r['file'])==r['r3_sha256']
        if r['delta']!='new': assert sha(D/'wf142/r2'/r['file'])==r['r2_sha256']
    assert len(doc('Z21'))==25
    for r in tsv(identify('Z04')):assert sha(T/r['file'])==r['sha256']
    for r in tsv(identify('W02')):
        p=Path(r['path'])
        assert p.is_relative_to(T) and p.suffix.lower() in {'.txt','.md','.log','.sh','.py','.json','.tsv','.out','.csv'},p
        assert sha(p)==r['sha256']
    for r in tsv(identify('W22')):assert sha(Path(r['readback']))==r['excerpt_sha']
    assert len(doc('W02'))==81
    changed=[r for r in tsv(identify('Y16')) if r['old_sha256']!=r['draft_sha256']]
    assert [r['line'] for r in changed]==['5','7','43']
    for r in changed:assert sha(E/'site/b'/r['component'])==r['draft_sha256']
    assert sum(1 for r in tsv(identify('V71')) if r['状态'].startswith('现在'))==2
    for r in tsv(identify('V71')):assert (E/r['文件']).is_file()
    for k in declined:review(k,False)
    assert 3*3139908+26709==9446433 and 2*9446433+3*4081*3==18929595
    assert round((50416*2+1399)/3600,2)==28.40
    for x,expect in [(0,30.38),(36729,30.48)]:
        assert round(14721/3600+(9439*20+(9446433+x)*10)/3600000,2)==expect
    assert round(sum(float(x['hours_at_3150786']) for x in tsv(identify('T13'))),2)==60.25
    assert (63+94+125+156)*25+2==10952
def run(final=None):
    checks()
    rows=[('valid_report','sha256','adjacent_receipt','receipt_sha256','source_bindings','result')]
    refs=[('report','key','claim','role','source_path','sha256')]
    for k in accepted+([final] if final else []):
        p,c,rr=review(k)
        refs.extend(rr)
        rows.append((p.relative_to(E).as_posix(),sha(p),c.name,sha(c),len(rr),'document PASS only'))
    if final:
        assert tsv(identify('V87'))==[dict(zip(rows[0],map(str,r))) for r in rows[1:-1]]
        if not (E/'SOURCES_CL1302.tsv').exists():table('SOURCES_CL1302.tsv',refs)
        assert tsv(E/'SOURCES_CL1302.tsv')==[dict(zip(refs[0],r)) for r in refs[1:]]
    else:table('work/checked.tsv',rows)
    print('reports',len(rows)-1,'bindings',len(refs)-1,'distinct paths',len(set(x[4] for x in refs[1:])),
          'refused retained',len(declined),'CL1301 index 69 verified, archives 2 verified, owner exact 22/22')
    return rows
if __name__=='__main__':run(*sys.argv[1:])
