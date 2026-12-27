"""Pre-offer arithmetic. No access, release, wall clock, claims or reservation.
Original 118 and 241 operators bind actual snapshots and competing obligations.
"""
def budget(route, through, free118, free241, load_pin, timing_pin, *, competing, overhead, seconds):
    for x in free118, free241, competing, overhead, seconds:
        if type(x) is not int or x < 0: raise ValueError("capacity evidence")
    for p in (load_pin,timing_pin):
        if len(p)!=64 or bytes.fromhex(p).hex()!=p: raise ValueError("invalid evidence")
    # Extra planning headroom for unlisted writes. Refresh commitment figures at handoff.
    busy=competing+1_000_000_000_000
    extra=max(1_000_000_000,overhead)
    effective=min(free118,free241)
    if effective<51_420_000_000+busy+extra or not 0<seconds<=86400:
        raise ValueError("hold before offers")
    return dict(scope=route,through=through,effective=effective,competing=busy,
                overhead=extra,all_three_seconds=seconds,quota_and_load=load_pin,
                timing_evidence=timing_pin)
