def emit(reader):
    rows=collect(reader)
    need(validate(rows) is True)
    return (json.dumps(dict(mode=MODE,downstream_release=False,rows=rows),
             sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)+'\n').encode('ascii')

if __name__=='__main__':
    try:
        constrain()
        packet=emit(FixedReader(MODE))
        need(len(packet)<=256*1024)
        need(sys.stdout.buffer.write(packet)==len(packet))
        sys.stdout.buffer.flush()
    except BaseException:
        sys.exit(41)
