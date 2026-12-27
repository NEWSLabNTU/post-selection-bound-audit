from c16 import *
for f,d in [(F,'4beef19cd963e7143df066746afe76fb41d43602fda7c0d788a8b0c252592148'),(R,'1c330bcb808e59985fbd5569a56d2a18898e23c01be8c277ac1499663a9ba55b')]:
 print(f.name,'expected',d,'observed',h(f));assert h(f)==d
fullcheck(F)
fullcheck(q(3))
