# Recomputes the answerers' sign-agreement probabilities from the stored AutoBot development theta output.
# conditional: new estimate ~ N(point, se)        (Codex addendum: truth equals AutoBot's observed point)
# predictive : difference of two estimates, sd = se*sqrt(2) (matches the Fable table)
import re,sys,math
Phi=lambda z:0.5*(1+math.erf(z/math.sqrt(2)))
t=open(sys.argv[1],encoding='utf-8').read()
rows=re.findall(r'mean3 pt=(\S+) band=\[(\S+),(\S+)\] half=(\S+) se=(\S+) q=(\S+)',t)
assert len(rows)==4
pc=pp=1.0
for i,(pt,lo,hi,half,se,q) in enumerate(rows,1):
    pt,half,se,q=float(pt),float(half),float(se),float(q)
    z=abs(pt)/se
    c=Phi(z); p=Phi(z/math.sqrt(2))
    neg=Phi((-half-pt)/se)      # new band wholly negative, width held fixed (conditional scenario)
    pos=1-Phi((half-pt)/se)     # new band wholly positive
    pc*=c; pp*=p
    print('theta%d point_over_se=%.2f same_sign_conditional=%.3f opposite_conditional=%.3f same_sign_predictive=%.3f band_wholly_negative=%.3f band_wholly_positive=%.4f'%(i,-z,c,1-c,p,neg,pos))
print('ALL_FOUR_SAME_SIGN conditional=%.3f predictive=%.3f'%(pc,pp))
print('AT_LEAST_ONE_OPPOSITE conditional=%.3f predictive=%.3f'%(1-pc,1-pp))
print('AT_LEAST_ONE_OPPOSITE_IN_FOUR_MODELS conditional=%.3f predictive=%.3f'%(1-pc**4,1-pp**4))
s=[float(x) for x in re.findall(r'theta1 row_line.*?\n\s+sys1\s+pt=(\S+).*?\n\s+sys2\s+pt=(\S+).*?\n\s+sys3\s+pt=(\S+)',t)[0]]
m=sum(s)/3; sd=math.sqrt(sum((x-m)**2 for x in s)/2)
print('THETA1 between_seed_sd=%.3f se_of_three_seed_mean=%.3f'%(sd,sd/math.sqrt(3)))
