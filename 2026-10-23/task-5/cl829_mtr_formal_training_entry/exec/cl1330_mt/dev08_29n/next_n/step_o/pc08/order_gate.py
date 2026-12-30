"""An object-order receipt over the 1 mm line is accepted only with a finished investigation and the owner's signed disposition, all bound to the same receipt.
Modelled on packing_gate.access_gate.  The 1 mm line and the 'pass' path are unchanged."""
import re

from wfledger.storage import json_verified

HEX = re.compile('[0-9a-f]{64}')
RULES = {'N1': True, 'N2': True, 'N3': True, 'N4': True}


def settled(receipt_ref, receipt, decision):
    """True for a full pass; for 'over_line' the three documents must agree; anything else raises"""
    if receipt['status'] == 'pass':
        if decision is not None:
            raise ValueError('an order disposition was given for a receipt that passed')
        return True
    if receipt['status'] != 'over_line':
        raise ValueError('unknown status of the object-order receipt')
    if decision is None:
        raise ValueError('object order over the line needs the investigation and the owner disposition')
    sha, binding = receipt_ref['sha256'], receipt['binding']
    ruling = json_verified(decision['path'], decision['sha256'])
    if (ruling.get('schema') != 'cl1332-order-disposition-v1' or ruling.get('b10_sha256') != sha or ruling.get('decision') != 'include'
            or not all(isinstance(ruling.get(k), str) and ruling[k].strip() for k in ('reviewer', 'owner', 'rationale'))):
        raise ValueError('order ruling identity or ownership is incomplete')
    evidence = json_verified(ruling['investigation']['path'], ruling['investigation']['sha256'])
    owner = json_verified(ruling['owner_disposition']['path'], ruling['owner_disposition']['sha256'])
    if (evidence.get('schema') != 'cl1332-order-investigation-v1' or evidence.get('b10_sha256') != sha or evidence.get('status') != 'complete'
            or evidence.get('cause_resolved') is not True or evidence.get('rules') != RULES or evidence.get('seed') != binding['seed']
            or evidence.get('checkpoint_sha256') != binding['checkpoint_sha256']
            or not all(HEX.fullmatch(str(evidence.get(k))) for k in ('judgement_sha256', 'geometry_sha256', 'forward_sha256', 'cause_sha256'))):
        raise ValueError('the investigation does not resolve the cause of this receipt')
    if (owner.get('b10_sha256') != sha or owner.get('decision') != 'include' or owner.get('owner') != ruling['owner']
            or owner.get('investigation_sha256') != ruling['investigation']['sha256']):
        raise ValueError('the owner disposition does not bind this receipt and investigation')
    return True
