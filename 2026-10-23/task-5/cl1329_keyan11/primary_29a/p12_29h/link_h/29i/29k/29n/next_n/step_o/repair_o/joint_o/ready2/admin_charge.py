"""Control-side arithmetic only. No probe, quota inference, signing or grants.
Count potential usage once. Reserve for newly created output directories too.
"""
ND_FILES=('reserved','began','end','hold','limits')
DT_FILES=('start','claim','opened','returned','wait','administrative','failed','incomplete')

def _need(ok,code):
    if not ok:raise ValueError(code)

def _ceil(n,unit):
    return ((n+unit-1)//unit)*unit

def limits(cell,*,max_decimal_digits=None):
    if cell=='DenseTNT':
        return {k:(1<<20)-1 for k in DT_FILES}
    _need(cell=='NDPNet','cell')
    # Authenticated bound on integer rendering for this Python deployment.
    # A zero/unlimited digit setting alone is not such a bound.
    _need(type(max_decimal_digits) is int and max_decimal_digits>0,'width')
    width=max(32,max_decimal_digits)+1
    little=_ceil(1024+3*width,16384)
    end=_ceil(8192+80*width,524288)
    return {k:end if k=='end' else little for k in ND_FILES}

def charge(cell,*,unit,directory_and_metadata_bytes,max_decimal_digits=None):
    _need(type(unit) is int and unit>0 and type(directory_and_metadata_bytes) is int
          and directory_and_metadata_bytes>=0,'volume')
    caps=limits(cell,max_decimal_digits=max_decimal_digits)
    blocks=sum(_ceil(n,unit) for n in caps.values())
    return dict(logical_bytes=sum(caps.values()),rounded_files=blocks,
                scratch=blocks+directory_and_metadata_bytes,inodes=len(caps)+1)

def covers(required,*,spare_bytes,spare_inodes):
    _need(type(spare_bytes) is int and type(spare_inodes) is int
          and spare_bytes>=required['scratch'] and spare_inodes>=required['inodes'],'short')
    return True
