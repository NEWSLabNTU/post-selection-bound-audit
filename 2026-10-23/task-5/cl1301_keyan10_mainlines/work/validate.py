"""Check draft receipts and index for CL1301. Does not execute the reviewed drafts."""
from pathlib import Path
import sys,ast
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
pairs=[('autor2','autobot/REVIEW_CL1301_AUTOBOT_r2.md'),('decisionr2','autobot/DRAFT_CL1301_TWO_BANDS_r2.md'),
       ('site','site/REVIEW_CL1301_SITE.md'),('dense','dense/REVIEW_CL1301_DENSE.md'),
       ('ndp','ndp/REVIEW_CL1301_NDP.md'),('wf','wf142/REVIEW_CL1301_142.md'),('mtr','mtr/REVIEW_CL1301_MTR.md')]
def proof(p):
    return p.with_name('CLAIMS_'+p.stem+'.txt')
def review(k,p):
    receipt=proof(p)
    ls=lines(receipt)
    assert ls[-1]=='RESULT: PASS' and ls[1]=='draft sha256 after fill: '+sha(p)
    assert '{{NOW}}' not in p.read_text(encoding='utf8')
    refs=list(csv.DictReader(lines(D/'work'/(k+'.refs')),delimiter='\t'))
    for r in refs:
        assert sha(Path(r['path']))==r['sha256'],r['path']
    print(k,len(refs),sha(p),ls[-1])
    return refs
def inputs():
    rows=[['review','short_key','claim','path','sha256','role']]
    for k,n in pairs:
        p=D/n
        for r in review(k,p):
            tag=r['key']
            role='governance' if tag in ('Q00','H91','H92','H02','N25','Q01','B05','H15','H16','H17') else 'evidence - scope in cited report'
            rows.append([n,tag,r['claim'],r['path'],r['sha256'],role])
    assert all(len(x)==7 for x in csv.reader(lines(D/'PENDING_CL1301.tsv'),delimiter='\t'))
    for t in sorted(D.glob('*/*.tsv')):
        tab=list(csv.reader(lines(t),delimiter='\t'))
        assert all(len(r)==len(tab[0]) for r in tab),t
    for r in csv.DictReader(lines(D/'wf142/FILES.tsv'),delimiter='\t'):
        p=D/'wf142/r2'/r['draft']
        assert sha(p)==r['after'] and sha(Path(r['origin']))==r['before']
        ast.parse(p.read_text(encoding='utf-8'))
    for p in (D/'autobot/DRAFT_CL1301_TWO_BANDS.md',D/'autobot/REVIEW_CL1301_AUTOBOT.md'):
        assert lines(proof(p))[-1]=='RESULT: REFUSE'
    print('bound sources',len(set(r[3] for r in rows[1:])), 'bindings',len(rows)-1)
    write_table('SOURCES_CL1301.tsv',rows)
if __name__=='__main__':inputs()
