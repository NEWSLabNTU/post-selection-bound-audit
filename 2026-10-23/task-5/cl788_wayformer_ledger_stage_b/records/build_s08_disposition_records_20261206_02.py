"""Dispatch aa4a2da6 Part B: fill the three 08 templates from the owner's recorded words and the reviewer record.

Reads (PC): OWNER_S08_DISPOSITION_TEMPLATE_20261206.json, S08_PACKING_DISPOSITION_TEMPLATE_20261206.json,
CONTINUATION_S08_DISPOSITION_TEMPLATE_20261206_02.json, records/continue_s08_disposition_20261206_02.py,
records/S08_PACKING_INVESTIGATION_20261206_01.json (must be dfdcc552...), and the files named on the command line.
Writes (PC, mode "x", into a new folder --out): owner.json, decision.json, investigation.json (byte copy),
reviewer_record.md (byte copy), continue_s08_disposition_20261206_02.py (byte copy), continuation.json.
Only values equal to a FILL_ placeholder are replaced; any placeholder left, or any unknown one, is refused.
The owner's ruling text is taken word for word from a UTF-8 file (trailing line breaks removed, nothing else).
Comparison exclude is built but printed as EXCLUDE_REPORT_BEFORE_RUNNING (dispatch section 2).
usage: python -I -B build_s08_disposition_records_20261206_02.py --comparison include|exclude --owner NAME
       --owner-ruling FILE --reviewer NAME --rationale FILE --reviewer-record FILE --out DIR
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
CONTROLLER = HERE / 'continue_s08_disposition_20261206_02.py'
INVESTIGATION = HERE / 'S08_PACKING_INVESTIGATION_20261206_01.json'
INVESTIGATION_SHA = 'dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb'
TEMPLATES = dict(owner=TASK / 'OWNER_S08_DISPOSITION_TEMPLATE_20261206.json',
                 decision=TASK / 'S08_PACKING_DISPOSITION_TEMPLATE_20261206.json',
                 configuration=TASK / 'CONTINUATION_S08_DISPOSITION_TEMPLATE_20261206_02.json')


def digest(data):
    return sha256(data).hexdigest()


def fill(value, values):
    if isinstance(value, dict):
        return {k: fill(v, values) for k, v in value.items()}
    if isinstance(value, list):
        return [fill(v, values) for v in value]
    if isinstance(value, str) and value.startswith('FILL_'):
        if value not in values:
            raise ValueError('placeholder without a value: ' + value)
        return values[value]
    return value


def placeholders(value):
    if isinstance(value, dict):
        return [p for v in value.values() for p in placeholders(v)]
    if isinstance(value, list):
        return [p for v in value for p in placeholders(v)]
    return [value] if isinstance(value, str) and 'FILL_' in value else []


def dump(doc):
    return (json.dumps(doc, indent=2, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')


def write_new(path, data):
    with Path(path).open('xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if digest(Path(path).read_bytes()) != digest(data):
        raise ValueError('readback differs: ' + str(path))


def build(comparison, owner, ruling, reviewer, rationale, reviewer_bytes, controller_bytes, investigation_bytes,
          templates, replace=None):
    """Return {name: bytes}. `replace` maps exact template strings to stand-in strings (stand-in rehearsal only)."""
    if comparison not in ('include', 'exclude'):
        raise ValueError('comparison must be include or exclude')
    for name, text in (('owner', owner), ('owner ruling', ruling), ('reviewer', reviewer), ('rationale', rationale)):
        if not text.strip():
            raise ValueError(name + ' is empty')

    def load(name):
        doc = json.loads(templates[name])
        return fill_strings(doc, replace) if replace else doc

    values = dict(FILL_OWNER=owner, FILL_COMPARISON=comparison, FILL_RAW_OWNER_RULING=ruling)
    owner_bytes = dump(fill(load('owner'), values))
    values.update(FILL_REVIEWER=reviewer, FILL_RATIONALE=rationale, FILL_OWNER_SHA256=digest(owner_bytes))
    decision_bytes = dump(fill(load('decision'), values))
    values.update(FILL_DECISION_SHA256=digest(decision_bytes), FILL_REVIEWER_RECORD_SHA256=digest(reviewer_bytes),
                  FILL_CONTROLLER_SHA256=digest(controller_bytes))
    configuration_bytes = dump(fill(load('configuration'), values))
    out = {'owner.json': owner_bytes, 'decision.json': decision_bytes, 'investigation.json': investigation_bytes,
           'reviewer_record.md': reviewer_bytes, 'continue_s08_disposition_20261206_02.py': controller_bytes,
           'continuation.json': configuration_bytes}
    for name in ('owner.json', 'decision.json', 'continuation.json'):
        left = placeholders(json.loads(out[name]))
        if left:
            raise ValueError(f'placeholder left in {name}: {left}')
    cfg = json.loads(configuration_bytes)
    for ref in cfg['payloads'].values():
        if digest(out[Path(ref['path']).name]) != ref['sha256']:
            raise ValueError('payload digest differs from the configuration: ' + ref['path'])
    return out


def fill_strings(value, replace):
    if isinstance(value, dict):
        return {k: fill_strings(v, replace) for k, v in value.items()}
    if isinstance(value, list):
        return [fill_strings(v, replace) for v in value]
    if isinstance(value, str):
        for old, new in replace.items():
            value = value.replace(old, new)
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--comparison', required=True, choices=('include', 'exclude'))
    p.add_argument('--owner', required=True)
    p.add_argument('--owner-ruling', required=True, type=Path)
    p.add_argument('--reviewer', required=True)
    p.add_argument('--rationale', required=True, type=Path)
    p.add_argument('--reviewer-record', required=True, type=Path)
    p.add_argument('--out', required=True, type=Path)
    a = p.parse_args()
    investigation_bytes = INVESTIGATION.read_bytes()
    if digest(investigation_bytes) != INVESTIGATION_SHA:
        raise ValueError('investigation differs from dfdcc552')
    inv = json.loads(investigation_bytes)
    if (inv['status'], inv['seed'], inv['cause_resolved']) != ('complete', 20261008, False):
        raise ValueError('investigation status, seed or cause_resolved differs')
    ruling = a.owner_ruling.read_bytes().decode('utf-8').rstrip('\r\n')
    rationale = a.rationale.read_bytes().decode('utf-8').strip()
    templates = {k: v.read_bytes() for k, v in TEMPLATES.items()}
    out = build(a.comparison, a.owner, ruling, a.reviewer, rationale, a.reviewer_record.read_bytes(),
                CONTROLLER.read_bytes(), investigation_bytes, templates)
    a.out.mkdir()
    for name, data in out.items():
        write_new(a.out / name, data)
        print('WROTE', name, digest(data), len(data))
    print('TEMPLATES', json.dumps({k: digest(v) for k, v in templates.items()}, sort_keys=True))
    print('CONFIGURATION_SHA256', digest(out['continuation.json']))
    if a.comparison == 'exclude':
        print('EXCLUDE_REPORT_BEFORE_RUNNING: the owner ruled exclude; report before any deployment (dispatch section 2)')


if __name__ == '__main__':
    main()
