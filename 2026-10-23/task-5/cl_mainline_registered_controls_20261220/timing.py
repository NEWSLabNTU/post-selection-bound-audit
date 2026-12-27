from datetime import datetime,timedelta
import hashlib, re, pathlib, sys
p=pathlib.Path(__file__).resolve().parent
t=[];r=['Local receipt-based projection. Python '+sys.version.split()[0]]
for num in ('10203','10282','10285','10286'):
    b=(p.parent/'cl131_post_seed2_tools/phase_b/ssh_log'/f'{num}_10.4.42.241/stdout.txt').read_bytes()
    a=b.decode('utf-8-sig')
    assert "PROCESS 3654495 " in a and "MARK returned -" in a
    tm=datetime.strptime(a.split()[0],'%Y-%m-%dT%H:%M:%S%z')
    n=int(re.search(r'^GROUP_MARKERS (\d+)',a,re.M)[1])
    t.append((tm,n))
    r.append(' '.join([num,hashlib.sha256(b).hexdigest(),str(tm),str(n)]))
r.append('seconds per marker / marker 107 / plus training proxy only (+12h through +16h) excluding all other work')
for start,k in t[:-1]:
    slope=(tm-start).total_seconds()/(n-k);end=tm+timedelta(seconds=(107-n)*slope)
    r.append(f'from {k} : {slope:.4f} {end}, {end+timedelta(hours=12)} to {end+timedelta(hours=16)}')
print(*r[-3:],sep='\n')
(p/'TIMING.txt').write_text('\n'.join(r)+'\n',encoding='utf-8')
