#!/usr/bin/env python3
"""CL680: write the MTR read config for the CL678 pilot build (scheme B).

Rule (dispatch CL678 section 0, design r5 section 3, ruling CL679 item 2):
  start from the Wayformer formal read config (the effective data config of the Wayformer build, W.CONFIG + 4 fields),
  replace every key that UniTraj's MTR.yaml sets at top level and that the read config holds (UniTraj train.py:20
  merges cfg.method over the top-level config), set method.model_name to MTR.yaml's model_name,
  then apply scheme B: max_num_agents 64 -> 32.  Nothing else changes.
Inputs are read from files; nothing is typed by hand except the scheme-B value 32 (dispatch line 12).
usage: python make_mtr_config.py OUT_JSON
"""
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
WF_READ = T5 / 'cl447_wayformer_train_h5_build/evidence/inputs/wayformer_read_config.json'
WF_READ_SHA = 'e53e3ffaaf333fa1507d08b1d7628de89673b3be49ebf56bfe5bf6f9ed3fc3fd'   # = 243 file, receipt #3044
MTR_YAML = T5 / 'cl649_three_model_tech_survey/repos/UniTraj/unitraj/configs/method/MTR.yaml'
MTR_YAML_LF_SHA = '19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74'  # = 243 and 142 copies, #3044 / #39
SCHEME_B = {'max_num_agents': 32}


def scalar(text):
    if text in ('True', 'False'):
        return text == 'True'
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        return text.strip('\'"')


def top_level(yaml_text):
    """Top-level `key: scalar` lines (no indentation, not opening a block), with line numbers."""
    out = {}
    for no, line in enumerate(yaml_text.split('\n'), 1):
        if not line or line[0] in ' \t#':
            continue
        head = line.split('#', 1)[0].rstrip()
        if ':' not in head:
            continue
        k, v = head.split(':', 1)
        v = v.strip()
        if v == '' or v.startswith(('{', '[')):
            continue
        out[k.strip()] = (scalar(v), no)
    return out


def build():
    raw = WF_READ.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == WF_READ_SHA, 'wayformer read config SHA'
    wf = json.loads(raw)
    lf = MTR_YAML.read_bytes().replace(b'\r\n', b'\n')
    assert hashlib.sha256(lf).hexdigest() == MTR_YAML_LF_SHA, 'MTR.yaml (LF) SHA'
    yml = top_level(lf.decode('utf-8'))
    cfg = json.loads(json.dumps(wf))
    sources = {}
    for k, (v, no) in yml.items():
        if k == 'model_name':
            cfg['method'] = {'model_name': v}
            sources['method.model_name'] = 'MTR.yaml line %d' % no
        elif k in cfg:
            cfg[k] = v
            sources[k] = 'MTR.yaml line %d' % no
    for k, v in SCHEME_B.items():
        cfg[k] = v
        sources[k] = 'scheme B (dispatch CL678 line 12): MTR.yaml line %d value %r -> %r' % (yml[k][1], yml[k][0], v)
    return wf, yml, cfg, sources


def main(argv):
    wf, yml, cfg, sources = build()
    out = Path(argv[1])
    text = json.dumps(cfg, indent=1, sort_keys=True) + '\n'
    out.write_bytes(text.encode('utf-8'))
    print('WROTE', out, hashlib.sha256(text.encode('utf-8')).hexdigest())
    for k in sorted(sources):
        print('SOURCE', k, sources[k])
    ignored = sorted(k for k in yml if k != 'model_name' and k not in wf)
    print('MTR_YAML_TOP_LEVEL_KEYS_NOT_IN_READ_CONFIG', ignored)


if __name__ == '__main__':
    main(sys.argv)
