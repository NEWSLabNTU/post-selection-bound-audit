"""Parent-only interception before CPython removes native main metadata."""
import os,sys
from pathlib import Path
DEATH_BOUND=False
if os.environ.get('CL286_S11_CASE'):
    try:
        from linux_lifetime import arm_parent_death
        arm_parent_death(int(os.environ['S13_EXPECT_PARENT']))
        DEATH_BOUND=True
    except BaseException:
        os._exit(92)
ARMED=False
ACTIVATIONS=0
root=os.environ.get('CL286_S11_CASE')
if root and Path(sys.argv[0]).resolve()==Path(root).resolve()/'amendment04/cl286_truth.py':
    ARMED=True
    original_exit=sys.exit
    def parent_exit(status=0):
        global ACTIVATIONS
        sys.exit=original_exit
        if status not in (None,0):return original_exit(status)
        ACTIVATIONS+=1
        import f4_main_auth
        f4_main_auth.parent(Path(root))
        return original_exit(status)
    sys.exit=parent_exit

