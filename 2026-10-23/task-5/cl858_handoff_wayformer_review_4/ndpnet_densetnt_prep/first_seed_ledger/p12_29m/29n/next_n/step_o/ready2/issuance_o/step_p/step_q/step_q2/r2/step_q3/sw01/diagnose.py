import traceback,json,sys,hashlib
from pathlib import Path
def main():
    payload=json.load(sys.stdin)
    op,name,h,ack,request,rc=payload
    d=Path(__file__).resolve().parent.parent
    p=d/'support_bind.py'
    b=p.read_bytes()
    print('args',op,name,h,ack,rc,flush=True)
    if hashlib.sha256(b).hexdigest()!='d405e04d236f620754ef6a8a545c3f109189e5ddb6ae578361d974c2d1d26336':return 2
    context={'__name__':'diagnosis','__file__':str(p)}
    exec(compile(b,p.name,'exec'),context)
    try:
        context['check_order'](name,h,ack,Path(request))
    except Exception as exc:
        print('class',type(exc).__name__)
        for frame in traceback.extract_tb(exc.__traceback__):
            print('frame',frame.name,frame.lineno)
        print('generator-length',str(exc)=="object of type 'generator' has no len()")
        return 0
    print('no exception')
    return 0
if __name__=='__main__':sys.exit(main())
