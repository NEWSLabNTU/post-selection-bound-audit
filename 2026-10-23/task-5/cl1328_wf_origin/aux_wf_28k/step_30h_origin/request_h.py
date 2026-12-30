"""Assemble a single script argument for the original audited launcher, never send or sign it."""
from .contract_h import need,sha,pin,ROLES
import json
from .order_h import order_candidate

LAUNCHER='1cd7da983a872e96f5bff6bc0a2af206e4d0b71a5cb103afc33fde68314239b6'
def request_candidate(role,*,order_bytes,approved_sha256,launcher_bytes):
    # The issuing channel supplies the authoritative approval pin independently.
    need(role in ROLES and type(order_bytes) is bytes and pin(approved_sha256)
         and sha(order_bytes)==approved_sha256)
    need(type(launcher_bytes) is bytes and sha(launcher_bytes)==LAUNCHER)
    v=json.loads(order_bytes)
    expected,h=order_candidate(role,custody=v['custody'],start=v['start'],until=v['until'],
        controls={k:v[k] for k in ('once','exclusive','original','unused','unrevoked','offline','downstream_release')})
    need((expected,h)==(order_bytes,approved_sha256))
    # First command stays the fixed administrative device check.
    one,two,rest=launcher_bytes.split(b'\n',2)
    need(one==b'#!/bin/bash' and two.startswith(b'nvidia-smi ') and rest.startswith(b'set -euo pipefail\n'))
    msg=b'\n'.join((one,two,('set -- '+role+' '+approved_sha256).encode('ascii'),rest))
    return msg,sha(msg)
