"""Offline 30F receiver suffix. The evidence envelope uses the Q7 wrapper checks."""
def frame(raw):
    check(type(raw) is bytes and 0<len(raw)<=131072 and raw.count(b'\n')==1,'frame')
    data = read_json(raw)
    check(type(data) is dict and 'loaded' in data,'keys')
    check(raw == expected(CONTRACT, data['loaded']), 'load proof')
    return data


def finish(files, meta, number, log):
    data = frame(files['stdout.txt'])
    log('observation',data['loaded'],'expected=required subset of published catalogue only')
    return dict(number=number,start=meta['start'],end=meta['end'],raw=sha(files['stdout.txt']),
                observation=data,required_pin=CONTRACT['projection'],authorization=False)


def attach(origin, contact, original, prior, projection, external_pin):
    """The independent reviewer, never the running host, supplies external_pin."""
    check(external_pin == CONTRACT['projection'] == sha(projection),'projection pin')
    check(sha(original) == CONTRACT['wheel'] and sha(prior) == CONTRACT['prior'],'reference')
    result = contact.independent(origin, 'h5py', original, projection, external_pin, prior,
                                 source='ORIGINAL_WHEEL')
    check(result['value'] == dict(version=CONTRACT['version'],entry=CONTRACT['entry'],
                                 native=selected(CONTRACT, CONTRACT['required'])),'role')
    return result
