"""Build code/config_real.json and code/config_dry.json for CL1005 from the CL259 configs (inputs unchanged) plus the
CL1005 references.  SHA values of 241-only files are from ssh_log #6757 (2026-12-11 12:36)."""
import hashlib
import json
import os

T5 = r'D:\Codex\2026-10-23\task-5'
HERE = os.path.join(T5, 'cl1005_multi_object_autobot_dev')
CODE = os.path.join(HERE, 'code')
SRC = os.path.join(T5, 'cl259_direction_prior_selection_controls', 'code')
DESIGN = os.path.join(T5, 'cl1005_multi_object_design', 'DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md')
SYS = ('20261006', '20261007', '20261008')
BOUND = ('cl240_core.py', 'cl240_run.py', 'cl243_core.py', 'cl244_core.py', 'cl244_run.py', 'cl245_core.py', 'cl245_run.py',
         'cl247_core.py', 'cl248_core.py', 'cl248_run.py', 'cl253_core.py', 'cl253_run.py', 'cl259_core.py', 'cl259_run.py')
CKPT = {'20261006': ('/home/thsxw/cl131/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt',
                     '84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70'),
        '20261007': ('/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt',
                     'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645'),
        '20261008': ('/home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt',
                     '2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381')}
WQ = {'20261006': ('/home/thsxw/cl131/formal_s20261006/cl182/desc/out/window_quantities.csv',
                   'a76776ad2f557dfaccde9a68a8ff69dc0cfe8858094b2f819e9a5018e462a29a'),
      '20261007': ('/home/thsxw/cl131/cl152_desc/out/window_quantities.csv',
                   'bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767'),
      '20261008': ('/home/thsxw/cl131/formal_s20261008/cl167/desc/out/window_quantities.csv',
                   '31e802aaee06d38600833bd7301904e0680eb16cff7d87a9fff637a99089127d')}
BOUND_JSON_SHA = 'f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6'
CL240_CFG = ('/home/thsxw/cl131/cl240_placebo/v1/config_real.json', 'bdbf3f86ae9f74e472d03f67c4c3295a1a7cf517d2b1639f977fd58e192c73a5')
CL240_PW = {'20261006': '3f042395b65268314e3ee9619d716c26eb97ea50dbc1d4073743cc855b10b80b',
            '20261007': '122b91a84f46d4b63600fc1bb923380337e29123ad6f7205c9c79ffdcaadd709',
            '20261008': 'dd79b3366dfceeac89fc6f7f5bb0863458bbca9e05ce7d62f5381a90a88cf28a'}
CL259_REAL = {'20261006': 'c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15',
              '20261007': 'a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025',
              '20261008': '9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5'}
CL259_DRY = {'20261006': '616bba56a1b62a6a39a84cd78afb40ab1ca555baa284b4f8a61aa8d85de40e70',
             '20261007': 'bf5cd4dddc233b6a8775ba02c94a442ecec4a4299688cc701eeb3238ec987f19',
             '20261008': '681500b4cfc4b98ff4f2caec3f243e5b81811844a12d2550cfcf3496aebd7637'}
CL253_DRY = {'20261006': '40808c85790c3ba5877e11a235c2e4e00ecc2ae5f6542fd002635182f25b9844',
             '20261007': '30b0fe5b0087b5846cc0621ea2278f9fa1d6ce06a9eeccda3a15d6fe83601471',
             '20261008': '6292a77bc51c96d753101271e12520494bc89a29335b94e98b4dd605f5dd0be0'}


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def build(kind):
    cfg = json.load(open(os.path.join(SRC, 'config_real.json'), encoding='utf-8'))
    for k_ in ('cl244_per_window', 'cl253_per_window', 'spec_sha256'):
        cfg.pop(k_, None)
    files = cfg['files']
    for s in SYS:
        files.pop('cl244_PER_WINDOW_s%s.csv' % s, None)
        files.pop('cl253_real_PER_WINDOW_s%s.csv' % s, None)
    cfg['bound_code_sha256'] = {f: sha(os.path.join(CODE, f)) for f in BOUND}
    for f in BOUND:
        if sha(os.path.join(CODE, f)) != sha(os.path.join(SRC, f)):
            raise SystemExit('bound copy differs: ' + f)
    cfg['design_sha256'] = sha(DESIGN)
    cfg['unitraj_root'] = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
    cfg['threads'] = 4
    cfg['batch_size'] = 128
    cfg['tol_m'] = 1e-3
    cfg['cl240_config'] = CL240_CFG[0]
    files['cl240_config_real.json'] = list(CL240_CFG)
    for sd in cfg['seeds']:
        s = str(sd['system'])
        sd['wq'] = WQ[s][0]
        files['%s_wq' % s] = list(WQ[s])
        sd['checkpoint'], sd['checkpoint_sha256'] = CKPT[s]
        sd['bound_json'] = '/home/thsxw/cl131/formal_s%s/code/bound_seed2.json' % s
        files['%s_bound_seed2.json' % s] = [sd['bound_json'], BOUND_JSON_SHA]
    if kind == 'real':
        cfg['cl259_per_window'] = {s: '/home/thsxw/cl131/cl259_dirprior/real/out/PER_WINDOW_s%s.csv' % s for s in SYS}
        cfg['cl253_per_window'] = {s: '/home/thsxw/cl131/cl253_swapinfo/real/out/PER_WINDOW_s%s.csv' % s for s in SYS}
        cfg['cl240_per_window'] = {s: '/home/thsxw/cl131/cl240_placebo/real/out/PER_WINDOW_s%s.csv' % s for s in SYS}
        src253 = json.load(open(os.path.join(SRC, 'config_real.json'), encoding='utf-8'))['files']
        for s in SYS:
            files['cl259_real_PER_WINDOW_s%s.csv' % s] = [cfg['cl259_per_window'][s], CL259_REAL[s]]
            files['cl253_real_PER_WINDOW_s%s.csv' % s] = src253['cl253_real_PER_WINDOW_s%s.csv' % s]
            files['cl240_real_PER_WINDOW_s%s.csv' % s] = [cfg['cl240_per_window'][s], CL240_PW[s]]
    else:
        cfg['dryrun'] = {'note': 'synthetic stand-in truth, identical to the CL245 / CL253 / CL259 dry runs',
                         'forward_windows': 25}
        cfg['cl259_per_window'] = {s: '/home/thsxw/cl131/cl259_dirprior/v1/dry_out/PER_WINDOW_s%s.csv' % s for s in SYS}
        cfg['cl253_per_window'] = {s: '/home/thsxw/cl131/cl253_swapinfo/v1/dry_out/PER_WINDOW_s%s.csv' % s for s in SYS}
        for s in SYS:
            files['cl259_dry_PER_WINDOW_s%s.csv' % s] = [cfg['cl259_per_window'][s], CL259_DRY[s]]
            files['cl253_dry_PER_WINDOW_s%s.csv' % s] = [cfg['cl253_per_window'][s], CL253_DRY[s]]
    out = os.path.join(CODE, 'config_%s.json' % kind)
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(cfg, f, indent=1, sort_keys=True)
        f.write('\n')
    print(sha(out), out)


if __name__ == '__main__':
    build('real')
    build('dry')
