guard=Guard(PREVIOUS)
total=0
start=time.monotonic()
for role,name,size,mtime,limit,expected in ROWS:
    p=ROOTS[role]/name
    assert p.parent==ROOTS[role] and p.resolve()==p
    h=hashlib.sha256()
    with p.open('rb') as f:
        st=os.fstat(f.fileno())
        assert (st.st_size,st.st_mtime_ns)==(size,mtime)
        remaining=limit
        while remaining:
            guard.check()
            data=f.read(min(128*1024,remaining))
            assert data
            h.update(data)
            total+=len(data)
            remaining-=len(data)
            time.sleep(max(0,start+total/PER_SECOND-time.monotonic()))
        assert os.fstat(f.fileno()).st_mtime_ns==mtime
    assert h.hexdigest()==expected,(role,name,limit,expected,h.hexdigest())
guard.check()
print('VERIFIED_PREFIX',len(ROWS),total,flush=True)
print('GUARD',json.dumps(guard.state()),flush=True)
