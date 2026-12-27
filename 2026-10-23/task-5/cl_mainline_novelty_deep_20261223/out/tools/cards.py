"""Parse the card data files and attach the identity taken from the opened page."""
import io, json, os, re, glob
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS=['fz','i','o','s','p','r','d']
def meta(key):
    p=os.path.join(ROOT,'fulltext',key,'meta.json')
    if not os.path.exists(p): return {}
    m=json.load(io.open(p,encoding='utf-8'))
    out={'url':'','title':'','author':'','year':'','venue':'','id':''}
    for r in m.get('requests',[]):
        if r.get('status')==200 and not out['url']: out['url']=r.get('final') or r['url']
    for k,v in m.get('citation_meta',[]):
        if k=='citation_title': out['title']=out['title'] or v
        if k in('citation_author','citation_authors') and not out['author']: out['author']=v.split(';')[0]
        if k in('citation_date','citation_publication_date','citation_online_date') and not out['year']: out['year']=v[:4]
        if k in('citation_journal_title','citation_conference_title','citation_inbook_title') and not out['venue']: out['venue']=v
        if k=='citation_arxiv_id': out['id']='arXiv:'+v
        if k=='citation_doi' and not out['id']: out['id']='doi:'+v
    a=out['author']
    if ',' in a:
        l,f=a.split(',',1); out['author']=(f.strip()+' '+l.strip()).strip()
    return out
def load(files=None):
    cards=[]; cur=None
    for f in files or sorted(glob.glob(os.path.join(ROOT,'records','main','cards','c*_*.txt'))):
        for n,line in enumerate(io.open(f,encoding='utf-8'),1):
            line=line.rstrip('\n').strip()
            if not line: continue
            if line[0]=='@':
                p=line[1:].split('|')
                if len(p)==4: p=[p[0],p[1],'',p[2],p[3]]
                cur=dict(key=p[0],level=p[1],sub=p[2],scope=p[3],field=p[4],src=os.path.basename(f),line=n); cards.append(cur)
            else:
                k,v=line.split(':',1); k=k.strip()
                assert k in FIELDS+['T','D'],(f,n,line[:60])
                assert k not in cur,(f,n,k)
                cur[k]=v.strip()
    for c in cards:
        m=meta(c['key'])
        if 'T' in c:
            t=[x.strip() for x in c['T'].split('|')]; t+=['']*(6-len(t))
            c['id_']=dict(title=t[0],author=t[1],year=t[2],venue=t[3],id=t[4],url=t[5] or m.get('url',''))
            c['id_src']='T'
        else: c['id_']=m; c['id_src']='meta'
    return cards
import sys
sys.stdout.reconfigure(encoding="utf-8")
if __name__=='__main__':
    cs=load(); seen={}
    print(len(cs),'cards')
    for c in cs:
        i=c['id_']; bad=[]
        if c['key'] in seen: bad.append('DUP '+seen[c['key']])
        seen[c['key']]=c['src']
        for f in FIELDS:
            if not c.get(f): bad.append('no '+f)
        if not i.get('title'): bad.append('no title')
        if not i.get('author'): bad.append('no author')
        if not i.get('year'): bad.append('no year')
        if not i.get('url') and not i.get('id'): bad.append('no link')
        if '以 meta 为准' in str(i) or '见 fulltext' in str(i): bad.append('placeholder')
        if bad: print(c['src'],c['key'],'|',i.get('title','')[:70],'|',i.get('author'),'|',i.get('year'),'|',i.get('venue'),'|',i.get('id'),'|',i.get('url','')[:90],'|',bad)
