"""student_paired.py's easiest control (two-valued switch, same move): does the student need the inputs themselves beside the cosines?"""
from student_paired import *
if __name__=='__main__':
    K=[('cos',400),('cos',1200),('dense',400)]
    with Pool(3) as pool: o=np.array(pool.map(paired,[('two-valued','same',K,i) for i in range(6)],1))
    print('two-valued switch, same move: recovered cosines alone 400 %.1f%%, cosines alone 1200 %.1f%%, 400 cosines with the inputs %.2f%%'%tuple(100*o.mean(0))); print('done')
