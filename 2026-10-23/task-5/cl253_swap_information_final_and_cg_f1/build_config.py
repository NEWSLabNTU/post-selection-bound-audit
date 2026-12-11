import json, os, sys
src = r'D:\Codex\2026-10-23\task-5\cl248_forward_information\code'
dst = os.path.join(sys.argv[1], 'code')
real = json.load(open(os.path.join(src, 'config_real.json'), encoding='utf-8'))
dry = json.load(open(os.path.join(src, 'config_dry.json'), encoding='utf-8'))
print('dry-only keys:', {k: dry[k] for k in dry if k not in real}, 'real-only:', [k for k in real if k not in dry])
print('differing:', [k for k in real if k in dry and real[k] != dry[k]])
print('files diff:', sorted(set(real['files']) ^ set(dry['files'])))
S = ('20261006', '20261007', '20261008')
BOUND = {
 'cl248_run.py': 'c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9',
 'cl248_core.py': '2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de',
 'cl245_run.py': '8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096',
 'cl245_core.py': 'd41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb',
 'cl244_run.py': '667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702',
 'cl244_core.py': '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
 'cl243_core.py': '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
 'cl240_core.py': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
 'cl240_run.py': '59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad',
 'cl247_core.py': '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db'}
T_REAL = {'20261006': '14f7ec3e8be799ee0c27841757620b124fc9366d815c099963ad78bd8235e5f6',
          '20261007': '08a18f67d965f16f76dbe8041014c4c31ea58da96eeedc75da4b6f141e51c4f6',
          '20261008': 'c2734c4fa5b82e02d71283047aaad6ab2f83eed3f066163276bd5bc916ddb074'}
T_DRY = {'20261006': '6bb1a0ae66a3d0cf9625e9f26cde94386805c5db5c386522c1f68ee8be7be877',
         '20261007': 'ccceb8bc10703fb3a0ae2c033c531d4506e031afa79dc6bc73e04d6c9a26ba7e',
         '20261008': '251088acddf8981472e75625e7bc725bed03a1a0d6a5d2a6c13f15cb8c5e0da9'}
PW240 = {'20261006': '3f042395b65268314e3ee9619d716c26eb97ea50dbc1d4073743cc855b10b80b',
         '20261007': '122b91a84f46d4b63600fc1bb923380337e29123ad6f7205c9c79ffdcaadd709',
         '20261008': 'dd79b3366dfceeac89fc6f7f5bb0863458bbca9e05ce7d62f5381a90a88cf28a'}
P248R, P248D = '/home/thsxw/cl131/cl248_fwdinfo/real/out', '/home/thsxw/cl131/cl248_fwdinfo/v2/dry_out'
P240 = '/home/thsxw/cl131/cl240_placebo'
for name, base, isdry in (('config_real.json', real, False), ('config_dry.json', dry, True)):
    c = json.loads(json.dumps(base))
    c.pop('amendment_sha256', None)
    c['spec_sha256'] = '722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154'
    c['bound_code_sha256'] = BOUND
    p248, t = (P248D, T_DRY) if isdry else (P248R, T_REAL)
    c['cl248_totals'] = {s: '%s/PER_WINDOW_TOTALS_s%s.csv' % (p248, s) for s in S}
    c['cl248_summary'] = p248 + '/SUMMARY.json'
    c['cl240_config'] = P240 + '/v1/config_real.json'
    c['cl240_summary'] = P240 + '/real/out/SUMMARY.json'
    c['cl240_per_window'] = {s: '%s/real/out/PER_WINDOW_s%s.csv' % (P240, s) for s in S}
    c['cl247_summary'] = '/home/thsxw/cl131/cl247_bias/real/out/SUMMARY.json'
    c['cl247_summary_dry'] = '/home/thsxw/cl131/cl247_bias/v2/dry_out/SUMMARY.json'
    f = c['files']
    for s in S:
        f['cl248_%s_PER_WINDOW_TOTALS_s%s.csv' % ('dry' if isdry else 'real', s)] = [c['cl248_totals'][s], t[s]]
        f['cl240_PER_WINDOW_s%s.csv' % s] = [c['cl240_per_window'][s], PW240[s]]
    f['cl248_%s_SUMMARY.json' % ('dry' if isdry else 'real')] = [c['cl248_summary'],
        '97b902b90cfed1a8567a5b6bef90edeeea4106b68b9e03975ca7b4e908a99591' if isdry else '63dd90e63592db1629e57b6d230cdaae7ac06e50390185775238732c83a3c65e']
    f['cl240_config_real.json'] = [c['cl240_config'], 'bdbf3f86ae9f74e472d03f67c4c3295a1a7cf517d2b1639f977fd58e192c73a5']
    f['cl240_SUMMARY.json'] = [c['cl240_summary'], '6dbc087dcba853f0f139a8cce5fd977ada5c2572db62f4bffa352212766c40ce']
    if isdry:
        f['cl247_dry_SUMMARY.json'] = [c['cl247_summary_dry'], '8487b3ae293ec52c2f1ad4778c702e7ae163cfc0a1b9551f9be74d9a7ea05eeb']
    else:
        f['cl247_SUMMARY.json'] = [c['cl247_summary'], 'fa78d9fda529a4f5e709f156696712abba6bd14fb72835e96de590d112465bdc']
    with open(os.path.join(dst, name), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(c, fh, indent=1, sort_keys=True); fh.write('\n')
    print(name, sorted(k for k in c if k != 'files'), len(f))