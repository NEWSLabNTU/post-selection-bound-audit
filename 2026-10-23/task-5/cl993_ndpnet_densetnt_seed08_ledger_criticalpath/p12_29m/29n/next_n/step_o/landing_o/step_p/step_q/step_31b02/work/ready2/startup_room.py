"""Pure arithmetic on one candidate. The growth calculation is booked once.
These are *fit comparisons* in addition to the offer, never further reservations.
No network, ticket, installer, allocator, files or observed-state defaults.
"""
def headroom(*,resources,control_bytes,frsize,other_bytes,other_inodes):
    """Use the selected row's post-peer resources and the prior all-cost offer.
    The extra same-volume costs are rounded and priced by the owner. We
    conservatively allow them all to be resident already at the second check.
    """
    keys=('scratch','inodes','quota','free_bytes','free_inodes')
    n=[resources[k] for k in keys]
    if not all(type(x) is int and x>=0 for x in (*n,control_bytes,frsize,other_bytes,other_inodes)):
        raise ValueError('unit')
    if not 0<control_bytes<=1048576 or frsize==0:raise ValueError('size')
    scratch,inodes,quota,free,avail=n
    b=max(4096,frsize)
    def alloc(x):return b*((x+b-1)//b)
    # At ticket(parent) there is CONTROL. At ticket(worker) start already
    # exists, but claim has not yet been created. Use the put() maximum
    # for start, not the size from any earlier job or a toy timestamp.
    first=alloc(control_bytes)
    after_start=first+b+alloc(1048575)+other_bytes
    return dict(quota_margin=quota-scratch,
                before_control=(free-scratch-first,avail-inodes-1),
                worker_lower_margin=(free-scratch-after_start,avail-inodes-3-other_inodes))

def enough(margins):
    return min(margins['quota_margin'],*margins['before_control'],*margins['worker_lower_margin'])>=0
