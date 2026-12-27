import sys
from wf9.parent import run
if __name__=='__main__':
    try:run(*sys.argv[1:])
    except BaseException:raise SystemExit(41) from None
