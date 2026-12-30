"""Single local custody join. No execution on import. Caller validates the coordinator's
new signed dispatch, custody role and slot independently. No approval or lookup default.
"""
def join(lock, guard, original, once28, receipt28, work, folder, alias, anchor, host,
         release_sha, release_lookup, request_sha):
    guard.require(release_sha!=guard.PREVIOUS,'previous-order-retired')
    guard.require(work==lock.work,'work-anchor')
    if alias=='DENSE_ACK28_PRIVATE_B':
        guard.require(request_sha==guard.REQUEST,'original-only')
        guard.require(folder==work/'access_pc01'/'custody_engineering_am28_02'/'auditB','private-instance')
    else:
        guard.require(alias=='LOCAL_ARTIFICIAL' and request_sha!=guard.REQUEST
                      and work.name=='unrelated' and folder==work/'sandbox','fixture-only')
    lock.chain(work/'records')
    role=guard.validate_domain(lock,folder,alias,request_sha,anchor)
    data=lock.read(work/'ACK28_once.sh',16384)
    guard.require(guard.sha(data)==request_sha,'request-file')
    service=original.Original(guard.Path.cwd().resolve(),work,folder/'ssh_log.py',
                              host,release_sha,request_sha,guard.WRAPPER,release_lookup)
    lock.confirm()
    status=once28.after_release(service,receipt28)
    return guard.reconcile(lock,folder,role,data,host,status,release_sha,work/'records')
