"""Same selector embedded in each sealed package. Units are bytes after quota."""
def local23(free):
    if len(free)!=2 or any(type(x)!=int or x<=0 for x in free):
        raise ValueError('volume evidence')
    if free[1]>=17_000_000_000+512_000_000+19_296_333_824:
        return 'whole'
    caps=[(v-floor-512_000_000-5858*4095)//5845
          for v,floor in zip(free,(32_000_000_000,17_000_000_000))]
    if min(caps)>0 and sum(caps)>=3_299_254+65_536:
        return 'split'
    return None

# Either bound preserves the authorized per-batch maxima. At most 2*k+1
# groups because the sum of each adjacent pair exceeds the local cap.
PROFILES={'sealed':(3_000_000_000,3_100_000_000,13),
          'compact':(500_000_000,600_000_000,77)}
def choose23(free):
    local=local23(free)
    if local:return local
    for name,(windows,bundle,count) in PROFILES.items():
        if free[1]>=17_000_000_000+1_024_000_000+windows+bundle:
            return name
    return None
