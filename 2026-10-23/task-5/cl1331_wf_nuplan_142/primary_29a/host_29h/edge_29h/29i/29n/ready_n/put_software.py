"""In-memory receiver for a separately approved software-only order.
The uploaded modules are data. Only the pinned initializer is loaded.
No authority data, credentials, application entry, file discovery or recovery.
"""
import hashlib
import json
from pathlib import Path
import sys

INIT = 'acd67501ada8e1a1989ae92b2a36033256935a8862ae44c568178ec7cbc6c926'
PLAN = 'c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2'
OBS = '5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf'
NAME = 'p09_host_29n_a01'
HOST = '10.4.42.241'


def need(value):
    if not value:
        raise ValueError('HOLD')


def pack(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode('ascii')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unpack(raw, length, pin):
    need(type(raw) is bytes and len(raw) == length and digest(raw) == pin)
    packet = json.loads(raw)
    need(pack(packet) == raw and set(packet) == {'init','observation','plan','files'})
    init, prior, plan = (packet[k].encode('utf-8') for k in ('init','observation','plan'))
    need((digest(init),digest(prior),digest(plan)) == (INIT,OBS,PLAN))
    inventory = json.loads(plan)
    need(inventory['host'] == HOST and inventory['directory'] == NAME)
    rows = inventory['entries']
    files = {k:v.encode('utf-8') for k,v in packet['files'].items()}
    need(len(files) == len(rows) == 56 and
         {item['key']:item['sha256'] for item in rows} == {k:digest(b) for k,b in files.items()})
    return init, prior, plan, files


def load_init(data):
    need(digest(data) == INIT)
    space = {'__name__':'p09_software_initializer'}
    exec(compile(data,'init29n2.py','exec',dont_inherit=True),space)
    need((space['NAME'],space['STATION'],space['PLAN']) == (NAME,HOST,PLAN))
    return space


def preserve(api, layout, proof):
    signed = json.loads(proof)
    base = Path(api['PARENT'])/NAME
    store = base/'admin'
    places = json.loads(layout)
    need(signed['state'] == 'SOFTWARE_ONLY' and signed['plan_sha256'] == PLAN and
         signed['observation_sha256'] == OBS and signed['layout_sha256'] == digest(layout))
    need(places['host'] == HOST and places['roots'] == signed['roots'] and
         len(places['software']) == len(signed['entries']) == 56 and
         places['software'] == {e['key']:e['location'][0] for e in signed['entries']})

    def stable():
        need(api['_identity'](base,True) == signed['root'])
        need(api['_identity'](store,True) == signed['store'])

    made = []
    for leaf, data in (('software.layout.json',layout),('software.readback.json',proof)):
        stable()
        path = store/leaf
        ident = api['_write_new'](path,data)
        made.append((path,ident,digest(data)))
    for args in made:
        stable()
        api['_readback'](*args)
    stable()


def receive(raw, length, pin):
    init, prior, plan, files = unpack(raw,length,pin)
    api = load_init(init)
    # Original install rechecks all accepted buffers, compares fresh LF bytes
    # and exclusively creates the root before writing software or the neutral mutex.
    layout, proof = api['install'](plan,files,observed=prior,approved_sha256=OBS)
    preserve(api,layout,proof)
    return pack(dict(state='SOFTWARE_ONLY',count=56,packet_sha256=pin))


def channel(source, sink, length, pin):
    try:
        result = receive(source.read(length+1), length, pin)
    except BaseException:
        sink.write(b'{"state":"HOLD"}\n')
        sink.flush()
        return 1
    need(sink.write(result) == len(result))
    sink.flush()
    return 0


if __name__ == '__main__':
    raise SystemExit(channel(sys.stdin.buffer,sys.stdout.buffer,int(sys.argv[1]),sys.argv[2]))
