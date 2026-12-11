import sys
t=open(sys.argv[1],"rb").read()
i=t.index(b"END_MEASURE")
print(repr(t[i-40:i+12]))
j=t.index(b"BEGIN_MEASURE")
print(repr(t[j:j+30]))
