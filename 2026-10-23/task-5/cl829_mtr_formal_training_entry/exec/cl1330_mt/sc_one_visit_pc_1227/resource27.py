# Executed once in the original interpreter. No access to the store or alternate paths.
EXPECTED_EXECUTABLE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
def resource_entry():
    try:
        actual=hashlib.sha256()
        with open('/proc/self/exe','rb') as f:
            for chunk in iter(lambda:f.read(1024*1024),b''):
                actual.update(chunk)
        if actual.hexdigest()!=EXPECTED_EXECUTABLE:return 91
    except BaseException:
        return 91
    try:
        with open('/proc/meminfo','rb') as f:
            fields=[line for line in f if line.startswith(b'MemAvailable:')]
        if len(fields)!=1:return 92
        field=re.fullmatch(rb'MemAvailable:[ \t]+([0-9]+)[ \t]+kB[ \t]*\n?',fields[0])
        if not field or int(field[1])<2*1024*1024:return 92
    except BaseException:
        return 92
    try:
        if len(os.sched_getaffinity(0))<1:return 93
    except BaseException:
        return 93
    return station()
