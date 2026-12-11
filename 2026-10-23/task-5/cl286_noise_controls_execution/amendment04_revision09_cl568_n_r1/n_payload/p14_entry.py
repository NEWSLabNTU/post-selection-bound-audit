"""P14 synthetic entry; cannot run without a separate matching approval."""
import os,subprocess
from p14_runtime import install
T=install()
if __name__=='__main__':
    subprocess.run(['ionice','-c2','-n7','-p',str(os.getpid())],check=True)
    raise SystemExit(T.main())
