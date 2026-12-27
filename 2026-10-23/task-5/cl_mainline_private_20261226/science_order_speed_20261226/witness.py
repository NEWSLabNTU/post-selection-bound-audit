"""Pure finite examples for the B4 proof. Units arbitrary, no files, no data, no random choices."""
import itertools as it
# Zero is abstention. Every other tuple is (switch, native-query error under edit, ordinary edited error).
e=3
actions=[(0,x,x) for x in range(5)]+[(1,x,y) for x in range(5) for y in range(5)]
n=tight=negative=0
print("alphabet observed",len(actions),"expected",30)
for sample in it.product(actions,repeat=3):
    menu=((0,e,e),)+sample
    M=[e-x for w,x,y in menu]
    K=[x-y for w,x,y in menu]
    d=[e-y for w,x,y in menu]
    H=max(d)
    Hsame=max(d[i] for i in range(4) if not menu[i][0])
    HQ=max(M)
    h=d.index(H)
    f=M.index(HQ)
    for g in range(4):
        n+=1
        z=H-HQ
        if not(K[f]<=z<=min(K[h],H-Hsame,H-M[g]) and z==K[h]-(HQ-M[h]) and H-d[g]==M[h]-M[g]+K[h]-K[g]):
            raise ValueError((sample,g,h,f))
        tight+=int(H-M[g]<min(K[h],H-Hsame))
        negative+=int(K[h]>0 and z<0)
print("identity, sandwich and witness bound observed",n,"expected",30**3*4)
print("witness strictly tightens",tight,"expected >0")
print("positive winner K with negative net",negative,"expected >0")
if not(n==108000 and tight>0 and negative>0):raise ValueError('counts')
print("Admissible synthetic example G=B, constant E=100. A, B switch. C unchanged.")
H,Hsame,Kh,Mg,K_g,HQ=60,20,50,95,-90,95
print("observed K_H, H-Hsame, H-M_G, H-HQ",Kh,H-Hsame,H-Mg,H-HQ,"expected 50 40 -35 -35")
if (Kh,H-Hsame,H-Mg,H-HQ)!=(50,40,-35,-35):raise ValueError("witness")
print("RESULT: PASS")
