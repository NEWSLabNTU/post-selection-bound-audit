"""Synthetic entry only; unchanged authenticated production main/transport loop."""
import subprocess,sys
import p2_fixture_bootstrap as B
if __name__=='__main__':
    subprocess.run(['ionice','-c2','-n7','-p',str(__import__('os').getpid())],check=True)
    raise SystemExit(B.T.main())
