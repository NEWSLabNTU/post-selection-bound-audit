"""Only compare authorized source text. No imports of the historical programs. No simulation."""
import ast,re,sys
from pathlib import Path
from intake_h import here,t5,bindings,checked,eq,receipt,bound

more={
9: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\p12_source_29h\\intake_h.py","66b6a3157ecdc92e3e4cbc95dce9d63612b54063b5b6a411c7020252fa41f885"],
10: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\ACCEPTANCE_PLAN_PRE06_20261225_r2.md","26557dd4302e867a09a81175c7a36cdb563f3844d6b7f389b32b672332700c2d"],
11: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],
12: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\pre06_54.py","e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363"],
13: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\truths53.py","f8a24cbced751d840d6975f2a76c9a3f97d2dfb9fba04fab1de784756c8cbe2b"],
14: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\try53.py","881603808cdfaa912b755bd8712c93a2f72d39d2efc44408303618bcd58cd6d9"],
15: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\gate54.py","79624d16dd36377794e303732588769fb1ec3b42679fbb9978d6607e6a0be7a7"],
16: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\cut53.py","ff231f7de04baeb04d8a6dc29c8746dbd3841cd2605ec911c85e6be0907a5248"],
}
def line(i,n):
    return doc[i][n-1]
def check(i,n,s):
    eq(f'C{i} L{n} text',s if s in line(i,n) else '<absent>',s)
def tag(i,n):
    return line(i,n).split(' | ')[0]
def clauses(i,rows):
    for n,word in rows:
        check(i,n,word)
def functions(i):
    return {f.name:f.lineno for f in ast.parse('\n'.join(doc[i])).body if isinstance(f,ast.FunctionDef)}
def check_pair(label,observed,expected,ix,replacement):
    eq(label,observed,expected)
    changed=observed[:]
    changed[ix]=replacement
    eq('negative '+label+' one field',sum(x!=y for x,y in zip(changed,observed)),1)
    eq('negative '+label+' equals original',changed==expected,False)

if __name__=='__main__':
    me,hplan,hreceipt=sys.argv[1:]
    checked(Path(__file__),me)
    receipt(checked(here/'CLAIMS_PLAN_SOURCE_29H.txt',hreceipt),hplan)
    checked(here/'PLAN_SOURCE_29H.md',hplan)
    receipt(bound(2),bindings[1][1])
    receipt(bound(6),bindings[5][1])
    doc={i:bound(i).decode('utf-8-sig').splitlines() for i in (1,4,5)}
    for i,(path,digest) in more.items():
        doc[i]=checked(t5/path,digest).decode('utf-8-sig').splitlines()
    check(1,5,'仅作代码来源交接')
    check(4,90,'空白、只有不换对象修正够得着的信号、只有真实位移够得着的信号、两样都有')
    clauses(5,[(20,'truths53.py'),(31,'快算法，不走正式入口'),(50,'四份真值')])
    clauses(10,[(12,'before06'),(13,'N6 没有固定的轴'),(19,'都植入、不植入、只 A、只 B')])
    print('HISTORICAL COVERAGE: direct sha or exec in the named delivery; do not follow citations')
    for i in range(10,17):
        f,h=more[i]
        linked=[]
        for n,s in enumerate(doc[5],1):
            cols=s.split(' | ')
            if len(cols)==4 and cols[1] in ('sha','exec') and cols[2].replace('/','\\')=='T5\\'+f:
                eq(f'bound C{i} L{n}',cols[3],h)
                linked.append(n)
        print('C'+str(i),'direct binding L observed=',linked,'expected=coverage only, no presumption')
    print('I - common generator and role boundaries')
    design=[]
    for n,lbl in [(192,'C41'),(181,'C29'),(165,'C11'),(166,'C12')]:
        eq('original citation L'+str(n),tag(5,n),lbl)
        words=line(5,n).partition('contains "')[2].split('"')[0].strip().split(',')
        eq('fields in paper L'+str(n),len(words),6)
        design.append(words)
    eq('all paper prefixes equal',len({tuple(w[:5]) for w in design}),1)
    eq('named stream',design[0][0],'before06')
    eq('static principal axis',design[0][1],'across')
    order=[w[-1] for w in design]
    eq('gate order', re.findall(r"\('([A-Za-z]+)', dict\(W4",line(15,11)+line(15,12)),order)
    clauses(15,[(16,'[:5]'),(18,'design == first and got == [items]')])
    clauses(12,[(28,'import try53'),(31,"dict(planted='AB', blank='none')"),(73,'try53.load(kept)'),(74,'D.ids == list(src.ids) and D.index == src.index'),(75,"design.split(',')"),(86,'ITEMS.items()'),(89,'try53.truth('),(92,'np.array_equal(first, e)'),(94,'np.ones((D.n, 30), bool)'),(101,'pair for s in run41.SEEDS'),(112,"'prelabel', '20261006'"),(116,'code/parent41.py')])
    clauses(14,[(18,'import truths53'),(35,'def truth('),(36,'truths53.noise(of_noise or name, k, metres, axis)'),(37,'truths53.signals(name, axis, size_a / 1000, push_b'),(38,"D.S0 + e + ('A' in items) * A + ('B' in items) * B"),(39,'truths53.rounded(y)'),(53,'truth(DATA, name, axis')])
    check_pair('four tokens',order,['AB','none','A','B'],2,'AB')
    print('II - layout, construction, dimensions and empty menus')
    eq('function map',functions(13),{'stream':23,'noise':27,'sides':36,'nearest':51,'signals':57,'rounded':69})
    clauses(16,[(38,"raw['traj'][0, int(raw['top1'][0])]"),(39,"native.reduce_window(lib, 'MTR'"),(41,'np.array_equal(r.Y[0], s0)'),(42,'[y[:1], y[r.kind == 2]]'),(47,'list(keys) == list(src.ids)')])
    clauses(14,[(28,"d['count'] + 1"),(31,'S0=np.stack([y[0] for y in Y]), menus=[y[1:] for y in Y]'),(32,'features.scenario_fold')])
    clauses(13,[(17,'np.arange(1, 31)'),(18,'(T + T ** 2).mean()'),(19,'along='),(24,'PCG64'),(24,'hexdigest()[:16]'),(29,"stream(name, 'noise', sid)"),(30,'metres * math.exp'),(32,'math.sin(x) * side'),(33,'(30, 2)'),(38,'X[can]'),(40,'sd > 0'),(41,'standard_normal(z.shape[1])'),(42,"side='right'"),(46,'score[m] > np.median(score[m])'),(54,'.mean(1).argmin()'),(59,'len(m) > 0'),(60,'np.full(len(S0), -1)'),(61,"name + '|A'"),(61,"name + '|B'"),(62,'np.flatnonzero(can)'),(63,'size_a * SHAPE[:, None] * AXIS[axis]'),(64,'push_b, OTHER[axis]'),(65,'menus[i][place[i]] - S0[i]'),(70,'np.float32).astype(np.float64)')])
    check_pair('anchor and replacement class',[line(16,41).split('r.kind[0] == ')[1].split()[0],line(16,42).split('r.kind == ')[1][0]],['0','2'],1,'1')
    print('III - scope of the quick view')
    clauses(14,[(44,'repl=D.L >= 1'),(46,"('N6|F0',)"),(47,'cl298_core.score_ext'),(55,"f.totals['S|F0']"),(57,'W4=n6 - base, W2=s - n6, W1=s - base'),(59,'joint.band(v, DRAWS)'),(81,'c.registered(DATA.n)')])
    clauses(11,[(60,'c.registered(D.n)'),(65,"('planted', 'blank')"),(94,'joint.band('),(107,"x['S|F0']"),(126,"x['N6|F0']")])
    check_pair('quick arms',re.findall(r"f.totals\['([^']+)'\]",line(14,55)),['N6|F0','S|F0'],1,'S|F1')
    checked(Path(__file__),me)
    print('PASS STATIC REFERENCES ONLY')
