"""Private first-decision operations in the live C9243 session. No CLI."""
import json
import os
import stat
import time
from pathlib import Path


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


def handoff(g, event, *, use, maker, evidence, fetch, approved_gate_ref, site,
            issuer, keeper, exchange):
    """Continue the existing generator waiting at use. Never start a second assembly."""
    kind, proposal = use.send_use(g, event, maker=maker, evidence=evidence, fetch=fetch,
                                 approved_gate_ref=approved_gate_ref,
                                 issue_pin=site['issue_pin'], reviewed_site_body=site['reviewed_site_body'],
                                 reviewed_site_pin=site['reviewed_site_pin'])
    # The real admit exchange uses admission() at receipt, then obtains the desk's independent pin.
    issuer.need(kind == 'admit', 'request delivery')
    admitted = exchange(kind, proposal)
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
