"""PC side, offline. Writes the ticket of 08B and the two grants from saved administrative streams, so that no digest is typed by hand.
It sends nothing and decides nothing; the senders check every field again. Each document is written once, into tail08/issue/.
  tickets.py 08b CLASSIFY_OUT REVIEW
  tickets.py 07  OLD07_COLLECT_OUT true|false      (true: an 08 number is still to come)
  tickets.py 08  OLD08_COLLECT_OUT COLLECT08B_OUT TICKET08B"""
import sys,json,hashlib,re,types
from pathlib import Path
D=Path(__file__).resolve().parent;T=D.parent
RULING=T/'RULING_08B_OCERT_20261222.md';REQUEST=T/'REQUEST_08B_TAIL_CHECK_20261222_r2.md'
DELEGATED='99b858a540cd844dd75b61ed31eb9501efb3dea8036fb4dbfef15e3db3746562'
def need(ok,why):
    if not ok:raise ValueError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def only(raw,start):
    line,=[l for l in raw.splitlines(True) if l.startswith(start)];return line
def old_mark(raw):
    """The stop mark of an old number as its own collector printed it. Its bytes are rebuilt and carry the digest."""
    need(only(raw,b'CHAIN ').startswith(b'CHAIN 1 EXIT 1 '),'the old number has not ended with 1')
    text=only(raw,b'HOLD ')[5:];z=json.loads(text);need(enc(z)==text and z['phase']=='certificate_admission','stop mark')
    need(not any(l.startswith(b'certificate ') for l in raw.splitlines()),'the old certificate had begun');return sha(text)
def grant(s,**k):
    package=sha((T/('ocert'+s+'_r4')/'FILES').read_bytes())
    return dict(attempt='ORDERCERT139_'+s,seed=s,verdict='PASS',package=package,from_ns=1797784341835774059,until_ns=1798473540000000000,k6_active=False,
        other_ram_bytes=0,other_gpu_mib=0,ruling=sha(RULING.read_bytes()),**k)
def main(kind,*a):
    if kind=='08b':
        out,review=map(Path,a);w=types.ModuleType('wire08b');w.__file__=str(T/'b08_r3/wire08b.py');exec(compile(Path(w.__file__).read_bytes(),w.__file__,'exec'),w.__dict__)
        z=dict(attempt='08B',run=w.RUN,scope='08B_SUPPLEMENT_ONLY',verdict='PASS',request=sha(REQUEST.read_bytes()),ruling=sha(RULING.read_bytes()),
            implementation=sha(w.listing()),independent_review=sha(review.read_bytes()),classified=w.classified(out.read_bytes()),original=w.original());name='ticket08b.json'
    elif kind=='07':
        out,expected=a;need(expected in ('true','false'),'true or false');z=grant('07',old_hold=old_mark(Path(out).read_bytes()),s08_expected=expected=='true');name='grant07.json'
    elif kind=='08':
        out,result,ticket=map(Path,a);v=json.loads(only(result.read_bytes(),b'{'));need(v['state']=='SEALED' and sha(enc(v['supplement']))==v['sha'],'08B has not passed')
        pin=sha(ticket.read_bytes());need(v['supplement']['authority']==pin,'another ticket')
        z=grant('08',old_hold=old_mark(out.read_bytes()),supplement=v['sha'],authority=pin,delegated=DELEGATED);name='grant08.json'
    else:raise ValueError('unknown')
    (T/'issue').mkdir(exist_ok=True)
    with (T/'issue'/name).open('xb') as f:f.write(enc(z))
    print(T/'issue'/name,sha(enc(z)));print(json.dumps(z,sort_keys=True,indent=1))
if __name__=='__main__':main(*sys.argv[1:])
