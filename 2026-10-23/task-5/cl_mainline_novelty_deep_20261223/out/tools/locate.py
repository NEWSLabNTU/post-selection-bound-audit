"""Turn line pointers of the saved text into page numbers; borrow the finder's pointer where a card field has none."""
import io,json,os,re,sys,bisect
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cards
R=cards.ROOT; _c={}
MAP={'fz':'c2_fixed','s':'c4_same_info','p':'c5_purpose','r':'result'}
_m=json.load(io.open(os.path.join(R,'records','merged.json'),encoding='utf-8'))
CAND={}
for p in _m['papers'].values():
    for c in p['cands']:
        for k in set(p['keys'])|{c['key']}: CAND.setdefault(k,[]).append(c)
def pages(key):
    if key not in _c:
        p=os.path.join(R,'fulltext',key,'text.txt'); L=[];N=[]
        if os.path.exists(p):
            for n,l in enumerate(io.open(p,encoding='utf-8',errors='replace',newline='\n'),1):
                m=re.match(r'\s*\[\[PAGE (\d+)\]\]',l)
                if m: L.append(n);N.append(int(m.group(1)))
        _c[key]=(L,N)
    return _c[key]
def page(key,line):
    L,N=pages(key); i=bisect.bisect_right(L,line)-1
    return N[i] if i>=0 else None
HAS=re.compile(r'行 ?\d|\d ?节|p\.\d|第 ?\d+ ?页|附录|摘要|Table|Fig|引言|结论')
def addpage(key,s):
    def f(m):
        a=int(m.group(1)); pg=page(key,a)
        return m.group(0)+('〔第 %d 页〕'%pg if pg else '')
    return re.sub(r'行 ?(\d+)(?:-\d+)?',f,s)
def borrow(key,field):
    for c in CAND.get(key,[]):
        v=c.get(MAP[field]) or ''
        m=re.search(r'(?<![\d.])(\d{2,5})\s*[-–]\s*(\d{2,5})(?![\d.])',v)
        if m and int(m.group(1))<=int(m.group(2))<int(m.group(1))+600 and page(key,int(m.group(1))): return int(m.group(1)),int(m.group(2))
    return None
FZ={}
for _l in io.open(os.path.join(R,'records','main','cards','fz_words.txt'),encoding='utf-8'):
    _k,_n,_w=_l.strip().split('|'); FZ[_k]=(int(_n),_w)
NOTE={'fz':'原文未明说，按实验设置判断','s':'按实验设置判断','p':'按实验设置归纳'}
def fix(c):
    out={}
    for f in('fz','i','o','s','p','r','D'):
        v=c.get(f)
        if v is None: continue
        if f in('fz','s','p') and not HAS.search(v):
            b=borrow(c['key'],f)
            if f=='fz' and c['key'] in FZ: v=v.rstrip('。')+'（原文用词 %s，行 %d）。'%(FZ[c['key']][1],FZ[c['key']][0])
            elif b: v=v.rstrip('。')+'（行 %d-%d）。'%b
            else: v=v.rstrip('。')+'（%s）。'%NOTE[f]
        out[f]=addpage(c['key'],v)
    return out
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8'); miss={'fz':[],'s':[],'p':[]}
    cs=cards.load()
    for c in cs:
        x=fix(c)
        for f in miss:
            if '按实验设置' in x[f]: miss[f].append(c['key'])
    for f in miss: print(f,len(miss[f]),'of',len(cs),miss[f])
