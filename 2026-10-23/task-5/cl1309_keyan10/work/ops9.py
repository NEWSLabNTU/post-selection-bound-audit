from context9 import *
from statistics import mean
from datetime import datetime as dt,timedelta as td,timezone
import hashlib,json,sys
def verify(local,script):
    assert row(local,1).split()[-1]==sha(identify(script))
    assert doc(local)[-1].endswith(" status 0")
def route(std,req,meta):
    r=json.loads(identify(meta).read_bytes())
    assert r["rc"]==0 and sha(identify(std))==r["stdout_sha256"]
    assert hashlib.sha256(identify(req).read_text("utf8").encode()).hexdigest()==r["request_sha256"]
route("YS15","YS16","YS17")
route("YS09","YS10","YS11")
verify("YS00","YS02")
verify("YS01","YS03")
route("YS05","YS06","YS07")
tz=timezone(td(hours=8))
def stamp(k,i):return dt.fromisoformat(re.search(r'2026-\d\d-\d\dT\S+',row(k,i))[0].replace('+0800','+08:00')).astimezone(tz)
def finish(t,s):return (t+td(seconds=s)).isoformat(timespec='minutes')
rows=[('source','basis','value','units')]
def add(src,formula,value,units='Taipei, proxy only'):
    rows.append((src,formula,value,units))
    print(formula,value)
def mtr(k):
    n=int(row(k,19).split()[3])
    assert row(k,19).split()[0].endswith('C_PROGRESS')
    end=stamp(k,19)
    add(k,'C actions',n,'of 3150786')
    for a,i,m in [('SV11',19,0),(k,13,int(row(k,13).split()[3]))]:
        sec=(end-stamp(a,i)).total_seconds()/(n-m)
        add(a+' L'+str(i)+' + '+k+' L19','last 300 windows' if m else 'cumulative',finish(end,sec*(3150786-n)))
    add(k,'MemAvailable - known HP07 base',int(row(k,7).split()[-1])-74832956439,'B, not a verified margin')
def dense(k):
    times=[stamp(k,n) for n in range(25,37)]
    n=sum(int(row(k,i).split()[0])for i in (21,22))
    for b in (4,8):
        rate=mean((x-y).total_seconds()for x,y in zip(times[-4:],times[-4-b:-b]))/b
        add(k,'4 workers rolling '+str(b),finish(times[-1],(288-n)*rate))
    for src in ('XS00',k):
        f=[int(row(src,i).split()[3])for i in (15,16)]
        for copies in (2,3):
            slack=sum(f)-45_000_000_000-1_024_000_000-896_234_890-2*copies*5858*4095-3299254*copies*5845
            add(src,'provisional slack '+str(copies),slack,'B before B2')
    add('YD02','08 fresh minimum after B2+06+07',45_000_000_000+1_024_000_000+2*5858*4095+3299254*5845,'B incl. floors')
    for rate in (103.23,110.29):
        add('YL01','serial transfer + readback '+str(rate),round(20000*(1/110.34+1/rate),1),'seconds per 20 GB, large-file proxy')
def nu(k):
    def val(i):return float(row(k,i).split(':')[-1])
    for b,i in [(1,31),(4,22)]:
        dur=(val(34)-val(i))/b
        add(k,'MTR07 latest epochs '+str(b),finish(stamp(k,53),31*dur-val(51)+val(34)))
if __name__=='__main__':
    mtr('YS05');dense('YS00');nu('YS01')
    tab("work/OPS9.tsv",rows)
