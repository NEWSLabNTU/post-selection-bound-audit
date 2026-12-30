"""student_bar_check.py's 'step' world, 1,200 dense features, width and penalty picked by the error on the very rows the student was fitted to, as regress() in the executor's book16.py does."""
import student_bar_check as s
from student_bar_check import *
def learn(PH,y,tr,fo,te,als=(3.,30.,300.,3000.)):
    b=min((((p-y[tr])**2).sum(),i,al) for i,P in enumerate(PH) for al,p in zip(als,s.ridge(P,y,tr,tr,als))); return s.ridge(PH[b[1]],y,tr,te,[b[2]])[0]
s.learn=learn
if __name__=='__main__':
    with Pool(4) as pool: x=np.array(pool.map(one,[('step',i,[('dense',1200)]) for i in range(8)],1),float)[:,0]
    print('step, 1200 dense features, settings picked in sample, 8 batches: student recovers %.0f%% of the gain, explains %.0f%% of the movement; swap still better in %d'%(100*x[:,1].sum()/x[:,0].sum(),100*x[:,2].mean(),x[:,4].sum())); y=np.load('student_bar_step.npy')[:8,1]
    print('the same 8 batches, settings picked on a held-out training fold: %.0f%%, %.0f%%, %d'%(100*y[:,1].sum()/y[:,0].sum(),100*y[:,2].mean(),y[:,4].sum())); print('done')
