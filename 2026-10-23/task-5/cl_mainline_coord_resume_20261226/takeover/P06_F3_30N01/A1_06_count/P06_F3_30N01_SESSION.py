"""01_s06_f3. Load in the one protected 241 process only. No I/O on import."""
import base64
import hashlib
import json
import os
import pwd
import stat
import time
from pathlib import Path
from types import ModuleType


def send_use(g, event, *, maker, evidence, fetch, approved_gate_ref, issuer,
             issue_pin, reviewed_site_body, reviewed_site_pin):
    """Consume the pending use event of this same C9243 generator, once."""
    kind, choice = event
    maker.need(kind == 'use' and choice['primary'] in ('home', 'evo'), 'use event')
    common = maker.checked_module('common', evidence['common'])
    entry = issuer.Sources(Path(issuer.__file__).parent, fetch).load(1397)
    # Software comes from the original cached provider. No separate request or pair.
    join = entry.load_join(fetch)
    q = json.loads(join.source(fetch, 1215))['UNISSUED_TEMPLATE']
    bound = json.loads(join.source(fetch, 1216))
    fixed = bound['fixed']
    maker.need(bound['step'] == '01_s06_f3' and fixed['seed'] == 20261006
               and q['split'] == 'dev' and q['formal'] == fixed['formal'], '06 selection')
    a1 = fixed['full'] + '/A1.primary/A1.json'
    groups = fixed['full'] + '/groups.json'
    maker.need((a1, groups) == (q['a1']['path'], q['groups']['path']), '06 pair')

    def take(name, pin):
        raw = common.read_bytes(name)
        actual = maker.digest(raw)
        maker.need(actual == pin, '06 original')
        return raw, actual

    s03path = q['f3_inputs']['path']
    members = fixed['members']
    maker.need(q['f3_inputs']['sha256'] == members['S03_INPUTS.json'], '06 S03')
    s03, _ = take(s03path, members['S03_INPUTS.json'])
    dev, _ = take(str(Path(s03path).with_name('dev_bindings.json')), members['dev_bindings.json'])
    manifest_path, manifest_pin = json.loads(s03)['files']['scene_manifest']
    prov = json.loads(dev)['provenance']

    # Read the bound INDEX itself. No header, shard, full input loader or H5.
    formal_path = fixed['formal']['path']
    index, index_pin = take(str(Path(formal_path) / 'INDEX.json'), fixed['formal']['sha256'])
    keys = ('recording_id', 'anchor_us', 'center_id')
    windows = [dict(window_id=w['window_id'], key={k:w['key'][k] for k in keys})
               for w in json.loads(index)['windows']]
    del index
    # Same key conversion as cl131.cache_build.read_manifest, on the hashed bytes.
    scene_bytes, scene_pin = take(manifest_path, manifest_pin)
    scenes = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])):
              dict(scenario_id=s['scenario_id']) for s in json.loads(scene_bytes)['scenes']}
    del scene_bytes
    provenance, _ = take(prov['path'], prov['sha256'])
    verified = dict(a1=(a1, common.read_bytes(a1)), groups=(groups, common.read_bytes(groups)),
                    formal=(formal_path, index_pin, windows),
                    manifest=(manifest_path, scene_pin, scenes),
                    provenance=(prov['path'], provenance), s03=s03, dev_bindings=dev)
    reply = g.send(dict(verified_buffers=verified, approved_gate_ref=approved_gate_ref,
                       issue_pin=issue_pin, reviewed_site_body=reviewed_site_body,
                       reviewed_site_pin=reviewed_site_pin))
    return reply, verified['a1'][1]


def admission(event, choice, *, issuer, issue_pin, desk_pin, reviewed_request_pin,
              reviewed_site_file_pin):
    """118 holder during admit, after independent request and complete site review."""
    kind, proposal = event
    issuer.need(kind == 'admit' and issuer.digest(proposal['request']) == reviewed_request_pin
                and issuer.digest(proposal['site']) == reviewed_site_file_pin, 'admit originals')
    issuer.need(proposal['expected_station'] == choice['expected_station']
                and proposal['reference'] == choice['reference'], 'selected admission')
    return issuer.encode(dict(scope=issuer.BASE, issue_pin=issue_pin, owner_pin=proposal['owner_pin'],
                              desk_pin=desk_pin, keeper_pin=issuer.PINS['9068'][1],
                              request=reviewed_request_pin, reference=proposal['reference'],
                              site=reviewed_site_file_pin, station=choice['expected_station'], prior=[]))


def deliver(event, *, keeper):
    """Only after First06.issue has received the independent approval, on its 241 control root."""
    kind, issued = event
    root = keeper.CONTROL
    keeper._need(kind == 'readback' and Path(issued['control_root']) == root
                 and root.resolve(strict=True) == root, 'issued control')
    custody = root / 'custody'
    custody.mkdir(mode=0o700, exist_ok=True)
    st = custody.lstat()
    keeper._need(stat.S_ISDIR(st.st_mode) and st.st_uid == os.geteuid()
                 and stat.S_IMODE(st.st_mode) == 0o700, 'private custody')
    for name, body in issued['controls'].items():
        path = root / name
        keeper._need(path.parent in (root, custody) and not Path(name).is_absolute(), 'fixed control')
        with path.open('xb') as dst:
            keeper._need(dst.write(body) == len(body), 'control write')
            dst.flush()
            os.fsync(dst.fileno())


def readback(*, issuer, keeper, received_launch, received_bindings):
    """From the receiving side only; the two separate originals come from actual delivery."""
    result = {role:keeper._read(name) for role,name in issuer.ROLES.items()}
    result.update(launch=received_launch, bindings=received_bindings)
    return result


def handoff(g, event, *, maker, evidence, fetch, approved_gate_ref, site,
            issuer, keeper, exchange):
    """Continue the existing generator waiting at use. Never start a second assembly."""
    (kind, proposal), a1_raw = send_use(g, event, maker=maker, evidence=evidence, fetch=fetch, issuer=issuer,
                                 approved_gate_ref=approved_gate_ref,
                                 issue_pin=site['issue_pin'], reviewed_site_body=site['reviewed_site_body'],
                                 reviewed_site_pin=site['reviewed_site_pin'])
    # The real admit exchange uses admission() at receipt, then obtains the desk's independent pin.
    issuer.need(kind == 'admit', 'request delivery')
    admitted = exchange(kind, proposal, a1_raw=a1_raw)
    kind, review = g.send(admitted)
    issuer.need(kind == 'approve', 'control review')
    approved = exchange(kind, review)
    kind, issued = g.send(approved)
    deliver((kind, issued), keeper=keeper)
    # The receiver uses readback() with its own two delivered originals and independent receipt.
    last = dict(exchange(kind, issued))
    q = json.loads(last['readback']['request'])
    issuer.need(issuer.digest(last['readback']['request']) == admitted['reviewed_request_pin']
                and q['h5_path'] == keeper_history_path(fetch, issuer), 'bound current path')
    st = os.stat(q['h5_path'], follow_symlinks=False)
    issuer.need(stat.S_ISREG(st.st_mode), 'current metadata')
    last['current'] = dict(path=q['h5_path'], size=st.st_size, mtime_s=st.st_mtime_ns // 1000000000)
    last['now_ns'] = time.time_ns()
    try:
        g.send(last)
    except StopIteration as end:
        return end.value
    raise ValueError('unexpected assembly event')


def keeper_history_path(fetch, issuer):
    name, pin = issuer.PINS['1216']
    body = fetch(name)
    issuer.need(issuer.digest(body) == pin, 'first binding')
    return json.loads(body)['fixed']['h5']['path']


def continue_30n01(data, g, event, *, fetch, issuer, keeper, site, exchange):
    """data is the original private r2 input object. event is the unconsumed next(g) result."""
    if event[0] != 'use' or event[1]['primary'] not in ('home','evo'):
        raise ValueError('use event')
    if not callable(exchange) or not callable(fetch):
        raise ValueError('private delivery')
    site = {k:site[k] for k in ('issue_pin','reviewed_site_body','reviewed_site_pin')}
    progress = 'BIND'
    try:
        evidence={k:base64.b64decode(v,validate=True) for k,v in data['evidence'].items()}
        reg=base64.b64decode(data['reg'],validate=True)
        if {k:hashlib.sha256(b).hexdigest() for k,b in evidence.items()}!=data['pins'] or hashlib.sha256(reg).hexdigest()!=data['regpin']:
            raise ValueError
        programs={}
        for name in ('purpose06_k','review06_k'):
            encoded,expected=data['programs'][name]
            b=base64.b64decode(encoded,validate=True)
            if hashlib.sha256(b).hexdigest()!=expected:
                raise ValueError
            m=ModuleType(name)
            exec(compile(b,name+'.py','exec',dont_inherit=True),vars(m))
            programs[name]=m
        maker=programs['purpose06_k']
        checker=programs['review06_k']
        holder,desk=data['holder'],data['desk']
        progress='SITE'
        path=Path(maker.absolute(holder['registration_path']))
        target=Path(maker.absolute(holder['gate_path']))
        if maker.local_host()!=maker.HOST or maker.HOST!=holder['host'] or pwd.getpwuid(os.geteuid()).pw_name!=path.parts[2]:
            raise ValueError
        if holder!=desk or 'existing_sha256' in holder:
            raise ValueError
        maker.current(holder,maker.now())
        if target.parent.resolve(strict=True)!=target.parent or path.parent.parent.resolve(strict=True)!=path.parent.parent:
            raise ValueError
        ctrl=target.parent.stat()
        if ctrl.st_uid!=os.geteuid() or stat.S_IMODE(ctrl.st_mode)!=0o700:
            raise ValueError
        progress='ATTEMPT'
        try:
            (target.parent/'attempt').lstat()
        except FileNotFoundError:
            pass
        else:
            raise ValueError
        progress='PRIOR'
        for actor in (holder,desk):
            try:
                Path(actor['gate_path']).lstat()
            except FileNotFoundError:
                actor['existing_sha256']=None
            else:
                raise ValueError
        progress='REGISTER'
        path.parent.mkdir(mode=0o700,exist_ok=True)
        parent=path.parent.lstat()
        if not stat.S_ISDIR(parent.st_mode) or parent.st_uid!=os.geteuid() or stat.S_IMODE(parent.st_mode)!=0o700:
            raise ValueError
        with path.open('xb') as f:
            f.write(reg)
            f.flush()
            os.fsync(f.fileno())
        progress='ISSUE'
        packet=maker.issue(evidence,holder=holder,desk=desk)
        progress='REVIEW'
        approved_gate_ref=checker.review(packet,desk=desk,evidence=evidence)
        progress = 'HANDOFF'
        return handoff(g, event, maker=maker, evidence=evidence, fetch=fetch,
                       approved_gate_ref=approved_gate_ref, site=site, issuer=issuer,
                       keeper=keeper, exchange=exchange)
    except BaseException:
        raise RuntimeError('P06_30N01 HOLD ' + progress) from None
