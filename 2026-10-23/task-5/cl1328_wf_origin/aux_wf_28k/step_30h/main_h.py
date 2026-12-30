"""Only entered from the authorized 241 supervisor. No private stdout."""
import os,sys
if __name__=='__main__':
    try:
        from access_h import main
        rc=main()
    except BaseException:
        rc=74
    os._exit(rc)
