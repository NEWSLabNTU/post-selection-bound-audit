
import sys;sys.path.insert(0,'r19');import width_student as M;from width_student import *
w,drop,s=eval(sys.argv[1]);D=make(4000,1000+s,True,29);old=M.world
if drop:
    def nw(D,w):
        X,t=old(D,w);X=X.copy();X[:,-61:-1]=0;return X,t
    M.world=nw
g=M.run(D,w,77+s,False);print(f"world={w} without_prior={drop} batch={s} recovery={100*g[0]:.2f} imitation={100*g[3]:.2f}",flush=True)
