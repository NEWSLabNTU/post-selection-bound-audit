"""CL684: WOMD formal ledgers of the three AutoBot seeds - tool identity and batch size, from files on the PC.
(1) digest of the local cl131 tool package by its own tools_sha256 rule; (2) the stored ledger HEADER of seed 20261008;
(3) the HEADER of seeds 20261006/20261007 is not stored locally, only its SHA-256: rebuild it from the stored fields
with batch_size 128 and compare digests; other batch sizes must not match."""
import hashlib, json, os, sys
T5 = sys.argv[1]
here = T5 + '/cl131_post_seed2_tools/tools/cl131'
h = hashlib.sha256()
for name in sorted(os.listdir(here)):
    if name.endswith('.py'):
        h.update(name.encode() + b'\0' + hashlib.sha256(open(os.path.join(here, name), 'rb').read()).digest())
local = h.hexdigest()
print('LOCAL_CL131_TOOLS_SHA256', local)
cj = lambda o: json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=True)
d = T5 + '/cl250_womd_eval_ledger_forward/'
v = json.load(open(d + 'VERIFICATION_PHASE_B_CL250.json', encoding='utf-8'))
s3 = json.load(open(d + 'seed3/records/VERIFICATION_PHASE_B_S3_fetched.json', encoding='utf-8'))
h3 = s3['seeds']['20261008']['header']
print('SEED 20261008 header batch_size=%d tools_equal_local=%s matmul=%s deterministic=%s' % (
    h3['batch_size'], h3['tools_sha256'] == local, h3['matmul_precision'], h3['deterministic']))
b0 = v['B0']
for seed in ('20261006', '20261007'):
    want = v['seeds'][seed]['header_sha256']
    res = {}
    for bs in (1, 32, 64, 128, 256, 512):
        hdr = dict(seed=int(seed), store='xy30', gpu=b0['gpu'], device=b0['uuid'], checkpoint=b0['checkpoints'][seed],
                   batch_size=bs, cache_index_sha256=h3['cache_index_sha256'], tools_sha256=local,
                   matmul_precision='highest', deterministic=True)
        res[bs] = hashlib.sha256((cj(hdr) + '\n').encode()).hexdigest() == want
    print('SEED %s header_digest_match_by_batch_size %s' % (seed, json.dumps(res, sort_keys=True)))
