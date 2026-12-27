"""Hand-computed independent answers; no imports from the candidate or case generator."""
from fractions import Fraction as F

# S field, G field, S score, G score, R index, R key, d*, m, h, S inc, CG inc, N6 bit, N6 x, N6 inc.
ARMS={
    '11':(3,1,3,1,1,'乙',3,True,True,3,1,False,0,0),
    '10':(2,2,2,2,0,'甲',2,True,False,0,0,False,0,0),
    '01':(4,2,4,2,1,'乙',4,False,True,0,2,False,0,0),
    '00':(2,2,2,2,0,'甲',2,False,False,0,0,False,0,0),
    'index':(2,1,2,1,0,'甲',2,True,True,2,1,False,0,0),
    'closedG':(4,2,4,2,1,'乙',4,False,False,0,0,True,2,2),
}
BITS={'11':(True,True),'10':(True,False),'01':(False,True),'00':(False,False)}
BOUNDARY=(True,False,True,False,False,False,False,False,False)
# Distances in actual legal order; q_min,q,gap,e,delta; (m,h); A,B,A and B.
DIST={
 'old':((2,4),2,4,2,1,-2,(True,True),(False,False,False)),
 '甲':((3,6),3,6,3,1,-4,(True,True),(True,True,True)),
 '乙':((3,5),3,5,2,1,-3,(True,True),(True,False,False)),
 '丙':((1,4),1,4,3,1,-2,(False,True),(False,True,False)),
 '丁':((2,4),2,4,2,1,-2,(False,True),(False,False,False)),
}
# N, ordered sample, mean minimum, mean gap, share <=e, (n,n/N,mean delta)*3, labelled percentiles
TABLE={
 'both':(2,(3,3),3,F(5,2),0,((2,1,F(-7,2)),(1,F(1,2),-4),(1,F(1,2),-4)),
         (('P10',3),('P25',3),('P50',3),('P75',3),('P90',3))),
 'eligible':(4,(1,2,3,3),F(9,4),F(10,4),F(1,4),((2,F(2,4),F(-7,2)),(2,F(2,4),-3),(1,F(1,4),-4)),
             (('P10',None),('P25',None),('P50',None),('P75',None),('P90',None))),
}
