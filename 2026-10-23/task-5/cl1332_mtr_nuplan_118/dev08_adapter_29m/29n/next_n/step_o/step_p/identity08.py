"""29P. Merge only document identities into a copy of the 118 administrative map.
No site, signature text, issuance, disclosure data or measurement is accepted here.
The source_bytes fragment is not a request and cannot be sent as one.
"""
from copy import deepcopy
from hashlib import sha256
import json

PLAN = '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
RECORD = '52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258'
RECEIPT = 'bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f'
RECEIPT_NAME = 'CLAIMS_SIGNATURE_A_NUPLAN_2.txt'
MAP = 'a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402'


def attach(previous, *, text, record, receipt, receipt_name):
    """Caller supplies hashes verified independently against the 29P order."""
    if sha256(previous).hexdigest() != MAP:
        raise ValueError('118 map')
    if text != PLAN:
        raise ValueError('v2 text')
    if record != RECORD:
        raise ValueError('separate signature')
    if (receipt_name, receipt) != (RECEIPT_NAME, RECEIPT):
        raise ValueError('second receipt')
    original = json.loads(previous)
    c1 = deepcopy(original['C1'])
    c1.update(PLAN_SHA=text, registration_sha256=text)
    return {
        'kind': '118_29P_IDENTITY_ONLY',
        'map_sha256': MAP,
        'C1': c1,
        'registration': {'text': text},
        'source_bytes_fragment': {
            'source': {'C1': {'registration': text}},
            'signature': {'text': text, 'record': record},
        },
        'receipt': {'name': receipt_name, 'sha256': receipt},
    }
