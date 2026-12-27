"""Every manual T: title and first author must occur in the opened page or PDF text."""
import io,os,re,sys,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
import cards
def nz(s):
    s=unicodedata.normalize('NFKD',s); s=re.sub(r'[­-]\s*\n\s*','',s)
    return re.sub(r'[^a-z0-9]','',s.lower().replace('ﬂ','fl').replace('ﬁ','fi').replace('ß','ss'))
bad=0; n=0
for c in cards.load():
    i=c['id_']; body=''
    for f in('text.txt','page.txt','html.txt'):
        p=os.path.join(cards.ROOT,'fulltext',c['key'],f)
        if os.path.exists(p): body+=io.open(p,encoding='utf-8',errors='replace').read()[:12000]+'\n'
    b=nz(body); n+=1
    t=nz(i.get('title','')); a=nz((i.get('author') or '?').split()[-1])
    r=[]
    if not t or t not in b: r.append('TITLE')
    if not a or a not in b: r.append('AUTHOR')
    if r: bad+=1; print(c['key'],r,i.get('title','')[:90],'|',i.get('author'))
print('checked',n,'mismatch',bad)
