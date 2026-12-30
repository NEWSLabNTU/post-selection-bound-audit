"""Pure source transformer. It never imports or runs the original launch program."""
import hashlib
ORIGINAL='a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440'
BODY="""    def failed(self):
        # Failure evidence for the parent. Never expose exception text or members.
        phase,category='read','unknown'
        try:
            error=sys.exc_info()[1]
            category=_error_group(error)
            tb=sys.exc_info()[2]
            while tb is not None:
                code=tb.tb_frame.f_code
                if code is self.r.a.metadata.__code__:phase='metadata'
                elif code is self.r.budget_joint.usable.__code__ or code is room.__code__:phase='budget'
                elif code is self.r._fetch.__code__:phase='fetch'
                elif code is self.b.derive.__code__:phase='axis'
                elif code is self.r.core.assemble.__code__:phase='assembly'
                elif code is self.r.core.shared_axis.__code__:phase='shared-axis'
                elif code is self.r.core.header.__code__:phase='headers'
                elif code is self.r.core.product.__code__:phase='product'
                elif code is self.b.drive.__code__:phase='read-setup'
                elif code is Keeper.reconcile.__code__:phase='open-audit'
                tb=tb.tb_next
            if self.observer.bad:category='guard'
        except BaseException:
            phase,category='read','unknown'
        put('failed',dict(lease=self.lease,phase=phase,category=category))
"""
EXTRA=r"""
_PHASES=('read','metadata','budget','fetch','axis','assembly','shared-axis','headers','product','read-setup','open-audit')
_REASONS={
    'input-limit':('working-set','budget-ram'),
    'disk-limit':('budget-disk',),
    'affinity':('affinity',),
    'time':('budget-time','live','current','allocation'),
    'coverage':('coverage','axes','windows','expected-view','eligible','view-cover'),
    'axis':('independent-B4','B4-order-folds','order-sha','view-order-anchor'),
    'schema':('unregistered-column','native-schema','cache-schema','history-subfields','full-schema'),
    'identity':('private','regular-member','fixed-location','span','aliased-file','changed-size',
                'after-read','before-open','opened-identity','member-length','member-sizes','wire'),
    'guard':('unlisted','open-mode','role-order','role-file','directory','independent-open-audit',
             'enumeration','not-admitted','marker-role','open-audit'),
    'binding':('prefix-binding','independent-proof','member-bytes','axis-bytes','role-map','B1-origin','B4-provenance'),
    'scope':('original-close','scope-bytes','view-method','classification','forbidden-column')}
_CATEGORIES=tuple(_REASONS)+('memory','os','structure','unknown')

def _error_group(e):
    if type(e) is ValueError and len(e.args)==1 and type(e.args[0]) is str:
        for tag,labels in _REASONS.items():
            if e.args[0] in labels:return tag
    if isinstance(e,MemoryError):return 'memory'
    if isinstance(e,OSError):return 'os'
    if isinstance(e,(KeyError,IndexError,TypeError)):return 'structure'
    return 'unknown'

def _failure_notice(parent):
    # Only the current, exclusive parent's own failure marker is eligible.
    if not parent.held:return {'phase':'supervisor','category':'unclaimed'}
    try:
        mark=get(SLOT/'failed')
        if (type(mark) is dict and set(mark)=={'phase','category','lease'} and
            mark['lease']==parent.digest and type(mark['phase']) is str and
            type(mark['category']) is str and mark['phase'] in _PHASES and
            mark['category'] in _CATEGORIES):
            return dict(phase=mark['phase'],category=mark['category'])
    except BaseException:
        pass
    return {'phase':'supervisor','category':'unverified'}
"""
SUPER=r"""        parent=Parent(o,argv[1])
        try:
            receipt=mt.supervise(parent)
        except BaseException:
            try:
                sys.stderr.buffer.write(raw(_failure_notice(parent))+b'\n')
                sys.stderr.buffer.flush()
            except BaseException:
                pass
            raise
"""
BEFORE="    def failed(self):\n        put('failed',dict(lease=self.lease))\n"
CALL="        receipt=mt.supervise(Parent(o,argv[1]))\n"
MAIN="def main(argv):\n"
def new(old):
    if hashlib.sha256(old).hexdigest()!=ORIGINAL:raise ValueError('base')
    s=old.decode('utf8')
    for a,b in ((BEFORE,BODY),(CALL,SUPER),(MAIN,EXTRA+'\n'+MAIN)):
        if s.count(a)!=1 or b in s:raise ValueError('source')
        s=s.replace(a,b)
    return s.encode('utf8')
def restore(b):
    s=b.decode('utf8')
    for a,x in ((BODY,BEFORE),(SUPER,CALL),(EXTRA+'\n'+MAIN,MAIN)):
        if s.count(a)!=1:raise ValueError('not approved change')
        s=s.replace(a,x)
    return s.encode('utf8')
