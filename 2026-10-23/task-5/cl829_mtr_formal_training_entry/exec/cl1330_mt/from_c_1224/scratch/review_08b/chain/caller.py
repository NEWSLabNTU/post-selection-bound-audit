"""Reviewed shell launches this parent once. Existence of the parent marker excludes re-entry."""
import os,sys
from site139 import base,CODE
from pair139 import need,create,encode
from control import request

if __name__=='__main__':
    os.umask(0o077)
    s,=sys.argv[1:]
    top=base(s)
    need(CODE==top/'code')
    create(top/'PARENT',encode(os.getpid()))
    try:
        request(s)
    except BaseException as e:
        create(top/'HOLD',encode(dict(category=type(e).__name__,parent=os.getpid())))
        raise
