"""Resolve a digest-bound packing disposition before a later registered access."""
from pathlib import Path

from wfledger.packing import coordinate_status
from wfledger.storage import file_sha, json_new, json_verified


def access_gate(packing_path, packing_sha, formal_sha, certificate_sha, decision=None):
    path = Path(packing_path)
    receipt = json_verified(path, packing_sha)
    if (receipt['schema'] != 'cl787-packing-v1' or receipt['formal_sha256'] != formal_sha
            or receipt['certificate_sha256'] != certificate_sha or receipt['actions'] < 1
            or not 0 <= receipt['max_xy_mm'] < float('inf')
            or receipt['status'] != coordinate_status(receipt['max_xy_mm'])
            or file_sha(path.parent / 'DIFFERENCES.jsonl') != receipt['differences_sha256']):
        raise ValueError('packing integrity receipt does not bind the two ledgers')
    if receipt['status'] == 'ready' and decision is None:
        return dict(status='settled', comparison='include', decision_sha256=None,
                    packing_sha256=packing_sha)
    if decision is None:
        raise ValueError('coordinate investigation needs the reviewer record and owner disposition')
    ruling = json_verified(decision['path'], decision['sha256'])
    required = dict(schema='cl788-packing-disposition-v1', packing_sha256=packing_sha,
                    formal_sha256=formal_sha, certificate_sha256=certificate_sha,
                    differences_sha256=receipt['differences_sha256'])
    if (any(ruling.get(key) != value for key, value in required.items())
            or ruling.get('comparison') not in ('include', 'exclude')
            or not all(isinstance(ruling.get(key), str) and ruling[key].strip()
                       for key in ('reviewer', 'owner', 'rationale'))):
        raise ValueError('ruling identity or ownership is incomplete')
    evidence = json_verified(ruling['investigation']['path'], ruling['investigation']['sha256'])
    owner = json_verified(ruling['owner_disposition']['path'], ruling['owner_disposition']['sha256'])
    if (evidence.get('status') != 'complete' or evidence.get('packing_sha256') != packing_sha
            or owner.get('comparison') != ruling['comparison'] or owner.get('packing_sha256') != packing_sha
            or owner.get('investigation_sha256') != ruling['investigation']['sha256']
            or owner.get('owner') != ruling['owner']):
        raise ValueError('reviewer investigation and owner disposition do not bind this rule')
    if receipt['status'] == 'hold' and ruling['comparison'] == 'include' and not evidence.get('cause_resolved'):
        raise ValueError('the registered coordinate hold requires a resolved cause before inclusion')
    return dict(status='settled', comparison=ruling['comparison'], decision_sha256=decision['sha256'],
                packing_sha256=packing_sha)
