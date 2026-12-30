"""Exactly one owner batch. Never print private exceptions."""
import os
if __name__=='__main__':
    try:
        import parent_k
        rc=parent_k.main()
    except BaseException:rc=74
    os._exit(rc)
