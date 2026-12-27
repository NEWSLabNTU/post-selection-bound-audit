import numpy as np,math,sys
print(sys.version,np.__version__)
print('longdouble',np.finfo(np.longdouble),'number of bits',np.finfo(np.longdouble).bits)
for n in (325,1300):
    a=math.comb(n,n//2)
    print('n',n,'max log10(binomial)',math.log10(a),'float max log10',np.log10(np.finfo(np.longdouble).max),'max log10 times n',math.log10(n*a))
    print('center mass as integer ratio',a/2**n)
