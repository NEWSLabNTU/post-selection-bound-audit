from intake import *
s=root/'SUPP01_CL1051_DESIGN_PAGE_POSITIVE_CONTROL.md'
rc=lines(s.with_name('CLAIMS_'+s.stem+'.txt'))
check('receipt','RESULT: PASS',rc[-1])
check('receipt digest',rc[1].split()[-1],sha(s))
check('message','85b8f55a3421617fe1482c0efce963f56aa2db1bbe21212f80461331fe1265d2',sha(s))
for l in lines(s):
    if not re.match(r'^C\d+ \| ',l):continue
    k,t,file,*v=l.split(' | ')
    p=Path(file[3:])
    print('SRC','S'+k[1:],p)
    if t=='sha':check(k,v[0],sha(p))
    else:
        r=lines(p)[int(v[0])-1]
        print(k,'expected contains',v[1][10:-1],'observed',r)
        if v[1][10:-1] not in r:raise SystemExit('STOP')
print('PASS supplement')
