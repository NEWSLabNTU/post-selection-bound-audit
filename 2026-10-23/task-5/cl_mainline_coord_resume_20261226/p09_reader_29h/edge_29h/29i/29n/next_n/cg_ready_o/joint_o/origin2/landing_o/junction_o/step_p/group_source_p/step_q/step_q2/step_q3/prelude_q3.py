"""Called by the independent protected launcher. No command entry or site defaults."""
import os
import sys

_child=None


def _need(ok):
    if not ok:
        raise RuntimeError('trusted bootstrap')


def load(host,routes,*,role,index,files,installation,runtime,approved,actual,
         addition,attest_loaded,attest_origins):
    """host and routes are the independently pinned original software modules."""
    _need(role in ('parent','child','source','holder') and
          routes.HOST_INDEX=='47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
          and routes.SUP_INDEX=='09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f')
    _need(approved==actual and approved[0]==(host.ROOT/host.CODE).as_posix()
          and not set(approved).intersection(sys.path))
    before=tuple(sys.path)
    graph=host.activate(role=role,index=index,files=files,expected=routes.HOST_INDEX,
                        installation=installation,runtime=runtime,attest=attest_loaded)
    if role=='parent':
        # Do not let multiprocessing propagate the temporary resolver path to a clean child.
        _need(tuple(sys.path)==before+(str(host.LIB),))
        sys.path.pop()
    h,sup=routes.bind(role=role,runtime=runtime,approved=approved,actual=actual,index=index,
                      files=files,graph=graph,addition=addition,attest=attest_origins)
    _need(sys.modules['live_q2'] is h)
    if role!='holder':
        _need(sys.modules['cl812_live_q2'] is sup and sup.run.bounded_q is sys.modules['bounded_q']
              and sup.s is graph['cg_supervisor_o'] and sup._boot.__module__=='cl812_live_q2')
    return h,sup


def preload_child(host,routes,*,supply,**image):
    """Only in the new child's trusted __mp_main__, before resolving _boot."""
    global _child
    _need(_child is None and __name__=='prelude_q3')
    h,sup=load(host,routes,role='child',**image)
    _child=(os.getpid(),routes,h,sup,supply)


def loader(seed):
    """Top-level spawn reference. Only the child ever receives its own capabilities."""
    global _child
    slot,_child=_child,None
    _need(slot is not None and slot[0]==os.getpid())
    _,routes,h,sup,supply=slot
    _need(sys.modules['cl812_live_q2'] is sup and sys.modules['live_q2'] is h)
    fields=supply(seed)
    _need(type(fields) is dict and 'seed' not in fields)
    return routes.child_fields(h,seed=seed,**fields)


def supervise(sup,plan,seed,*,watch,lifetime,grace,prepared,prior,accepted,
              original_code,review_bytes,channels):
    _need(_child is None and sys.modules['cl812_live_q2'] is sup and
          sys.modules['live_q2']._IMAGE==('parent',
          '47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542',
          plan.runtime,os.getpid()) and loader.__module__=='prelude_q3')
    return sup.parent(plan,seed,loader=loader,watch=watch,lifetime=lifetime,grace=grace,
                      prepared=prepared,prior=prior,accepted=accepted,
                      original_code=original_code,review_bytes=review_bytes,channels=channels)
