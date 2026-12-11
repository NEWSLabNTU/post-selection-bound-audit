"""Build code/config_real.json for CL290 part 1 from CL259's config_real.json (paths on 241).  The timing subcommand uses
the same file (it reads neither the references, the label table nor the H5)."""
import json, os
root = os.path.dirname(os.path.abspath(__file__))
src = r'D:\Codex\2026-10-23\task-5\cl259_direction_prior_selection_controls\code\config_real.json'
base = json.load(open(src, encoding='utf-8'))
S = ('20261006', '20261007', '20261008')
P259 = '/home/thsxw/cl131/cl259_dirprior/real/out'
SH = {'PER_WINDOW_s20261006.csv': 'c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15',
      'PER_WINDOW_s20261007.csv': 'a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025',
      'PER_WINDOW_s20261008.csv': '9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5',
      'SUMMARY.json': '937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b'}   # SHA256SUMS_CL259.txt 45-49
c = {k: v for k, v in base.items() if k not in ('cl253_per_window', 'files', 'bound_code_sha256', 'spec_sha256')}
c['spec_sha256'] = {'SPEC_CL290_PART1_v0_1.md': '5ea0a50c3c4216e4faa27fbf1ae285f44556f560849c2ccff10e49d72a2dfbb6',
                    'SUPPLEMENT_01_CL290_PART1.md': '048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd'}
bound = dict(base['bound_code_sha256'])
bound.pop('cl248_run.py')
bound['cl259_core.py'] = '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'
c['bound_code_sha256'] = bound
c['cl259_per_window'] = {s: '%s/PER_WINDOW_s%s.csv' % (P259, s) for s in S}
c['cl259_summary'] = P259 + '/SUMMARY.json'
c['reference_label'] = 'CL259 real out (/home/thsxw/cl131/cl259_dirprior/real/out)'
f = {k: v for k, v in base['files'].items() if not k.startswith('cl253_')}
for nm, sh in SH.items():
    f['cl259_real_' + nm] = [P259 + '/' + nm, sh]
c['files'] = f
c['pass2_workers'] = 4                 # forked worker processes for pass 2 (same pure per-window function)
c['pick_dhat_chunk'] = 16              # spec section 7: smaller prior batches allowed
c['pass2_pool_check_windows'] = 8      # pooled = sequential, bit for bit, on the first 8 windows
os.makedirs(os.path.join(root, 'code'), exist_ok=True)
with open(os.path.join(root, 'code', 'config_real.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(c, fh, indent=1, sort_keys=True); fh.write('\n')
print(sorted(c)); print(sorted(f))
