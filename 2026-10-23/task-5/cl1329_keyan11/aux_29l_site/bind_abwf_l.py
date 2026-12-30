"""PC only. Bind one formally named shell to the established 29L receiver.
No discovery, I/O, network or execution. A candidate is not a launch order.
Store generated receiver beside this file only after the custodian's review.
"""
import ast
from hashlib import sha256
import re

TEMPLATE = 'e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66'
PRIOR_PIN = '5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5'
WRAPPER = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
ROOT = {'AB': 'cl436_womd_reader_implementation/s12/records/',
        'WF': 'cl1328_wf_origin/'}


def need(test, reason):
    if not test:
        raise ValueError(reason)


def sha(data):
    return sha256(data).hexdigest()


def bind(cell, order, timeout, *, template, path, request, pin,
         handoff, handoff_pin, receipt, receipt_pin):
    """All content arguments are bytes. Pins and T5-relative path come from the reviewer.
    Merely recognizes a reviewed binding. It does not vet the worker's data permissions.
    """
    need(cell in ROOT, 'cell')
    need(re.fullmatch('AUX29L-' + cell + r'[0-9]{2}', order), 'order')
    need(type(timeout) is int and timeout > 0, 'timeout')
    need(sha(template) == TEMPLATE, 'template')
    path = path.replace('\\', '/')
    parts = path.split('/')
    need(path.startswith(ROOT[cell]) and 'aux_29l_envelope' in parts[:-1]
         and all(re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*', x) and not x.endswith('.') for x in parts)
         and path.endswith('.sh'), 'path')
    need(sha(receipt) == receipt_pin, 'receipt bytes')
    rows = receipt.decode('utf-8-sig').splitlines()
    need(len(rows) >= 3 and rows[-1] == 'RESULT: PASS'
         and rows[1] == 'draft sha256 after fill: ' + handoff_pin, 'receipt')
    need(sha(handoff) == handoff_pin, 'handoff')
    text = handoff.decode('utf-8-sig')
    head, mark, table = text.rpartition(chr(96)*3 + 'claims')
    need(mark and table.rstrip().endswith(chr(96)*3), 'claims')
    entries = [l.replace('\\','/').split(' | ') for l in table.splitlines()]
    matches = [r for r in entries if len(r) >= 4 and r[2] == 'T5/' + path]
    need(len(matches) == 1 and matches[0][1] in ('sha','exec')
         and matches[0][3] == pin, 'request claim')
    need(sha(request) == pin and pin != PRIOR_PIN, 'request')
    need(order.encode('ascii') in request, 'order in shell')
    base = template.decode('utf-8')
    target = base.replace("F=D/'request_nd_v2.sh'", "F=D.parents[1]/" + repr(path))
    tag = order.lower().replace('-', '_')
    for old, new in (('AUX29L-ND01', order), (PRIOR_PIN, pin),
                     ('claimed_nd_site.json', 'claimed_' + tag + '.json'),
                     ('admin_nd_site.json', 'admin_' + tag + '.json'),
                     ("'--timeout','3900'", "'--timeout'," + repr(str(timeout)))):
        need(old in target, 'template token')
        target = target.replace(old, new)
    need("F=D.parents[1]/" + repr(path) in target and
         ("WRAP='" + WRAPPER + "'") in target and 'AUX29L-ND01' not in target, 'recipe')
    ast.parse(target)
    return target.encode('utf-8')
