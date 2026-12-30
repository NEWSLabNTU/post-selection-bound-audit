"""PC offline readback. Future approved order only. No CLI."""
from datetime import datetime, timedelta
CONTRACT = {'host': 'newslab-server-241', 'version': '3.16.0', 'entry': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/__init__.py', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/__init__.py', 'sha256': 'd4a46803087247cef67ee34a4d98d797be2f55b1f9230bc5f8a1fa358f8d1b87'}, 'available': {'h5py._conv': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_conv.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_conv.cpython-310-x86_64-linux-gnu.so', 'sha256': '5bd86d2b89bd8e5be1b22e779107c2bc96f4c4f64bb5f6ffd580397be78b22a7'}, 'h5py._errors': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_errors.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_errors.cpython-310-x86_64-linux-gnu.so', 'sha256': '9d6c72878cc4f4e9578204af3859acf4410127a55a4929c115ab9785d157195d'}, 'h5py._npystrings': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_npystrings.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_npystrings.cpython-310-x86_64-linux-gnu.so', 'sha256': '42e249b8584516601776cbd73c42b2882465cf13c4798e0ddcd177d380056530'}, 'h5py._objects': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_objects.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_objects.cpython-310-x86_64-linux-gnu.so', 'sha256': '100b9545d5f3fca6abc3ea8a8fb35c6695f278dba76d0654b869204ede5981d9'}, 'h5py._proxy': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_proxy.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_proxy.cpython-310-x86_64-linux-gnu.so', 'sha256': '997d76106a39824bba2a958d09d7118725363cb59b461198e9328a5595748f71'}, 'h5py._selector': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_selector.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_selector.cpython-310-x86_64-linux-gnu.so', 'sha256': '129d80394efc658482d4985b7b73f7fa74a36f9149cbe7680698ec6eec1a9a6d'}, 'h5py.defs': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/defs.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/defs.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c6d19fa8f03b97343a2bf464db8d838a81564bb52199444c4af70643c2d3fd47'}, 'h5py.h5': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c507da682b037863c3b44000392a11d1886461b5eb427d8cfb1761557952a4a8'}, 'h5py.h5a': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5a.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5a.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c4a08fbf3d626893b3bc8c87f5b24f3bce31528b888ec36bc28e23e9cd12a962'}, 'h5py.h5ac': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5ac.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5ac.cpython-310-x86_64-linux-gnu.so', 'sha256': '952771c2b2fe7d2620a2b1080910225d28aaddd3935e476e6042fae9c169e638'}, 'h5py.h5d': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5d.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5d.cpython-310-x86_64-linux-gnu.so', 'sha256': '03a515b43289dd039d2e4aefdeca817b91c546d46bc5cb8b18a4795d4d5cddc2'}, 'h5py.h5ds': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5ds.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5ds.cpython-310-x86_64-linux-gnu.so', 'sha256': '980ccfe5fb79849944978aca9655ca209d0fac803e113cce0fba1c4238255129'}, 'h5py.h5f': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5f.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5f.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c51a597aaf10c3304dae19942743842515226bbdf5a766c00940c0882843a1fd'}, 'h5py.h5fd': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5fd.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5fd.cpython-310-x86_64-linux-gnu.so', 'sha256': 'abcb7dd85ff29add3fbf9e0172c93c64dde06674a994701f7e0e512acb60fbbb'}, 'h5py.h5g': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5g.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5g.cpython-310-x86_64-linux-gnu.so', 'sha256': '9f77d4a74f443abe3a2711264c201058669f127e195845c2da9d9952ac157681'}, 'h5py.h5i': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5i.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5i.cpython-310-x86_64-linux-gnu.so', 'sha256': 'd245a890daf4f09e31259d2ec0753da8e0a714c8d19ea1405c4a0ef5cbe9918d'}, 'h5py.h5l': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5l.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5l.cpython-310-x86_64-linux-gnu.so', 'sha256': 'ae197c60969d9e9cfe1727b210f76e21c6d4a347b70952c4743a215de094047b'}, 'h5py.h5o': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5o.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5o.cpython-310-x86_64-linux-gnu.so', 'sha256': '047666375751a3a872b9939af767d4abe145b7b84488e99d3cf8d661dd89e11a'}, 'h5py.h5p': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5p.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5p.cpython-310-x86_64-linux-gnu.so', 'sha256': '4e8a0e33a9da58a98c2af17371b633f0680f53ff5bee7c464b5362926d8d2b96'}, 'h5py.h5pl': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5pl.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5pl.cpython-310-x86_64-linux-gnu.so', 'sha256': '1e4d02ed39eab3b3f540765b5e08a44be412e006fab358094b162f64c6579a0f'}, 'h5py.h5r': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5r.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5r.cpython-310-x86_64-linux-gnu.so', 'sha256': 'a20d6299dc385ff5dd2217f705b814f1ef97237fa38ebf371cddb1fc991e131f'}, 'h5py.h5s': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5s.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5s.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c05095e6248b9659dac02f0a9655279d1dc3672b01f048cb130a124483fca09c'}, 'h5py.h5t': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5t.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5t.cpython-310-x86_64-linux-gnu.so', 'sha256': '0a133ca076afdc127641621fabd522e1b7bfaaf136f8d70fabfd9b8e78e18fce'}, 'h5py.h5z': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5z.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5z.cpython-310-x86_64-linux-gnu.so', 'sha256': '7df34becf4926b9fc5da179fa37dc18e4f2b2c203479ab89a54a6ec8fb49a637'}, 'h5py.utils': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/utils.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/utils.cpython-310-x86_64-linux-gnu.so', 'sha256': '691357b186fe1deb78e99838eb803e6627dfa2c6d11f1991a72877bd878b16db'}}, 'prior': 'a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf', 'exe': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10', 'sha256': '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'}, 'required': ['h5py._conv', 'h5py._errors', 'h5py._objects', 'h5py._selector', 'h5py.h5', 'h5py.h5a', 'h5py.h5d', 'h5py.h5ds', 'h5py.h5f', 'h5py.h5fd', 'h5py.h5g', 'h5py.h5i', 'h5py.h5l', 'h5py.h5o', 'h5py.h5p', 'h5py.h5pl', 'h5py.h5r', 'h5py.h5s', 'h5py.h5t', 'h5py.h5z'], 'api': {'File': 'h5py._hl.files.File', 'HardLink': 'h5py._hl.group.HardLink', 'Dataset': 'h5py._hl.dataset.Dataset'}, 'wheel': '8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d', 'roster': '800942eb15304bfc1cafb6165662515753f806327c0a9a9f2906923621707508', 'projection': '6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700'}
"""Offline and embedded check of observed software records. No I/O."""
import hashlib
import json


def need(ok, name):
    if not ok:
        raise ValueError(name)


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(',', ':'))+'\n').encode('ascii')


def hx(data):
    return hashlib.sha256(data).hexdigest()


def selected(contract, names):
    need(type(names) is list and all(type(n) is str for n in names), 'names')
    need(names == sorted(set(names)), 'ordering')
    need(set(contract['required']) <= set(names), 'required')
    need(set(names) <= set(contract['available']), 'unlisted')
    return {n: contract['available'][n] for n in names}


def attest(c, observed):
    names = sorted(observed['native'])
    rows = selected(c, names)
    need(observed['entry'] == c['entry'], 'entry')
    need(observed['native'] == rows, 'extension')
    need(observed['version'] == c['version'], 'version')
    need(observed['api'] == c['api'], 'api')
    need(observed['exe'] == c['exe'] and observed['host'] == c['host'], 'host/exe')
    need(set(observed) == {'entry','native','version','api','exe','host'}, 'unexpected')
    return canon(dict(kind='P06_H5PY_LOAD_30F', contract=hx(canon(c)),
                      observed=hx(canon(observed)), loaded=names, authorization=False))


def expected(c, names):
    return attest(c, {**{k:c[k] for k in ('entry','version','api','exe','host')},
                      'native':selected(c,names)})

REQUEST='8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c'
WRAPPER='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
COMMAND='python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh --timeout 90'
def check(ok,label):
    if not ok:
        raise ValueError(label)


def sha(b):
    check(type(b) is bytes,'bytes')
    return hashlib.sha256(b).hexdigest()


def read_json(raw):
    def unique(items):
        obj=dict(items)
        check(len(items)==len(obj),'duplicate')
        return obj
    return json.loads(raw.decode('utf-8'),object_pairs_hook=unique)


def receive(request,wrapper,files,terminal,*,number,start,until,log):
    """start inclusive, until exclusive, both explicit Taipei timestamps from the future order.
    The caller separately holds the authorized number, slot and original process exit.
    """
    def equal(k,observed,expected):
        log(k,'observed=',observed,'expected=',expected)
        check(type(observed) is type(expected) and observed==expected,k)
    equal('wrapper',sha(wrapper),WRAPPER)
    equal('request',sha(request),REQUEST)
    equal('files',sorted(files),['meta.json','request.txt','stderr.txt','stdout.txt'])
    meta=read_json(files['meta.json'])
    equal('fields',sorted(meta),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    equal('given number',type(number) is int and number>0,True)
    equal('number',meta['n'],number)
    equal('host',meta['host'],'10.4.42.241')
    a,b,c,d=map(datetime.fromisoformat,(start,meta['start'],meta['end'],until))
    equal('timezone',[v.utcoffset() for v in (a,b,c,d)],[timedelta(hours=8)]*4)
    equal('window',a<=b<=c<d,True)
    equal('command',terminal['cmd'],COMMAND)
    equal('wrapper exit',terminal['exit_code'],0)
    equal('real exit',meta['rc'],0)
    equal('sent',meta['request_sha256'],REQUEST)
    equal('saved copy',sha(files['request.txt']),sha(request.replace(b'\n',b'\r\n')))
    out,err=files['stdout.txt'],files['stderr.txt']
    equal('stdout',sha(out),meta['stdout_sha256'])
    equal('stderr',sha(err),meta['stderr_sha256'])
    equal('error size',len(err),0)
    suffix='\n[ssh_log] #%d host=10.4.42.241 rc=0\n'%number
    equal('terminal',sha(terminal['output'].replace('\r\n','\n').encode('utf8')),sha(out+suffix.encode()))
    check(number>12875,'fresh number')
    return finish(files,meta,number,log)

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
