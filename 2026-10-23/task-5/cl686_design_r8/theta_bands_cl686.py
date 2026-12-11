# Reads theta1-4 point values and nominal 98.75% bands from REPORT_CL231.md (AutoBot nuPlan dev, R-own)
# and prints band half-widths per system and for the three-system mean. Stored result file only; no truth read.
import re,sys,hashlib
p=sys.argv[1]
raw=open(p,'rb').read()
print('SOURCE_SHA256',hashlib.sha256(raw).hexdigest())
L=raw.decode('utf-8').replace('\r','').split('\n')
num=r'(-?[0-9.]+(?:e-?[0-9]+)?)'
DELTA=None
for i,l in enumerate(L,1):
    m=re.search(r'Δ = ([0-9.]+) mm',l)
    if m: DELTA=float(m.group(1)); print('DELTA line',i,DELTA); break
# A.3 table: three-system theta values
A3={}
for i,l in enumerate(L,1):
    m=re.match(r'\| (theta[1-4]) \| '+num+r' \| \['+num+', '+num+r'\]',l)
    if m: A3[m.group(1)]=(i,float(m.group(2)),float(m.group(3)),float(m.group(4)))
ALLH=[]
rows={'theta1':'4_theta1','theta2':'4_theta2','theta3':'4_F_excess','theta4':'4_F'}
for th,key in rows.items():
    for i,l in enumerate(L,1):
        m=re.match(r'\| '+re.escape(key)+r' \|(.*)\|\s*$',l)
        if not m: continue
        pts=[float(x) for x in re.findall(num,m.group(1))]
        if len(pts)!=4 or abs(pts[3]-A3[th][1])>0: continue   # the row whose mean equals the A.3 theta exactly
        bands=[tuple(map(float,b)) for b in re.findall(r'\['+num+', '+num+r'\] se '+num+', q '+num,L[i])]
        assert len(bands)==4,(th,i,len(bands))
        assert abs(bands[3][0]-A3[th][2])==0 and abs(bands[3][1]-A3[th][3])==0
        print('%s row_line=%d (key %s) A3_line=%d mean_equal_A3=True'%(th,i,key,A3[th][0]))
        for k,(lo,hi,se,q) in enumerate(bands):
            h=(hi-lo)/2
            if k<3: ALLH.append(h)
            print('   %-5s pt=%+.3f band=[%+.3f,%+.3f] half=%.3f se=%.3f q=%.3f half_over_DELTA=%.2f upper_minus_DELTA=%+.3f lower_gt_0=%s'%(['sys1','sys2','sys3','mean3'][k],pts[k],lo,hi,h,se,q,h/DELTA,hi-DELTA,lo>0))
        break
    else:
        print(th,'NOT FOUND')
print('PER_SYSTEM_HALF min=%.3f max=%.3f max_over_DELTA=%.2f n=%d'%(min(ALLH),max(ALLH),max(ALLH)/DELTA,len(ALLH)))
