"""Independent in-domain check on the ORIGINAL PaperSummary rows and supplement.
No result fetch, fitting, access, output files, or new scientific acceptance rule.
"""
import csv,io,math
SEEDS=(20261006,20261007,20261008)
FIELDS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')
def need(v):
    if not v: raise ValueError('NDPNet T1 receipt mismatch')
def number(v):
    return type(v) in (float,int) and math.isfinite(v)
def close(x,y):
    need(number(x) and number(y) and abs(x-y)<=1e-9)

def primary(passing,rows,training):
    need(type(passing) is tuple and passing==tuple(s for s in SEEDS if s in passing))
    blocks=[('seed',(s,)) for s in passing]
    if len(passing)>=2: blocks.append(('joint',passing))
    need(type(rows) is tuple and len(rows)==8*len(blocks))
    label='two of three registered seeds pass' if len(passing)==2 else str(len(passing))+' of three registered seeds pass'
    points={}
    for i,(group,members) in enumerate(blocks):
        values={}
        available=all(training[str(s)]=='available' for s in members)
        delta=None
        for row,k in zip(rows[8*i:8*i+8],FIELDS):
            need(len(row)==13 and row[:6]==('NDPNet',label,'F0-29','mm',group,members) and row[7]==k)
            _,point,ci,bad,state,status=row[7:]
            if group=='joint':
                if delta is None:delta=row[6]
                need(number(delta) and delta>=0 and row[6]==delta)
            else:need(row[6] is None)
            if k in ('W3','B_minus_W3') and not available:
                need((point,ci,bad,state,status)==(None,None,None,None,'training unavailable'))
                continue
            need(number(point) and type(bad) is int and bad>=0)
            if bad:need(ci is None and status=='interval unavailable')
            else:
                need(status=='available' and type(ci) is tuple and len(ci)==2 and all(map(number,ci)) and ci[0]<=ci[1])
            if group=='joint' and not bad and k in ('W1','W2','W3','W4'):
                need(state in ('A','B','C','D','E'))
            else:need(state is None)
            values[k]=point
        close(values['N6_S0']-values['B'],values['W4'])
        close(values['S_S0']-values['N6_S0'],values['W2'])
        close(values['S_S0']-values['B'],values['W1'])
        if available:close(values['B']-values['W3'],values['B_minus_W3'])
        if group=='joint':
            for k,v in values.items():close(math.fsum(points[str(s)][k] for s in members)/len(members),v)
        points[str(members[0]) if group=='seed' else 'mean']=values
    return points

def supplemental(text,points,header):
    rows=csv.reader(io.StringIO(text),delimiter='\t',strict=True)
    need(len(header)==len(set(header))==33 and tuple(next(rows))==header)
    rows=list(rows)
    need(len(rows)==len(points))
    complete=True
    for row,(key,v) in zip(rows,points.items()):
        need(len(row)==33 and row[:3]==['NDPNet','WOMD',key])
        # Preserve the original precision, order and explicit absences.
        close(float(row[3]),v['W2'])
        for x in row[3:-1]:
            if x:need(math.isfinite(float(x)))
        need(row[-1]=='same_read' or row[-1].startswith('absent:'))
        if row[-1]!='same_read' or '' in row[4:-1]:complete=False
    return 'complete' if complete else 'partial'

class Receipt:
    def __init__(self,pin,sink,training,header,take_primary,take_supplement):
        self.pin,self.sink,self.training,self.header=pin,sink,training,header
        self.take_primary,self.take_supplement=take_primary,take_supplement
        self.started=False
        self.accepted=False
        self.side='not_called'
    def first(self,scope,pin,model,passing,rows):
        need(not self.started and (scope,pin,model)==('T1',self.pin,'NDPNet'))
        self.started=True
        need(rows is self.sink.rows and passing==self.sink.table.passing)
        self.points=primary(passing,rows,self.training)
        need(self.take_primary(scope,pin,model,passing,rows) is True)
        self.accepted=True
        return True
    def extra(self,text):
        need(self.accepted and self.side=='not_called')
        self.side='checking'
        try:status=supplemental(text,self.points,self.header)
        except (ValueError,TypeError,StopIteration,csv.Error,OverflowError):
            self.side='invalid'
            return False
        self.side='unconfirmed'
        ack=self.take_supplement(text)
        if ack is True:self.side=status
        return ack is True
