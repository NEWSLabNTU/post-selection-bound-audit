date -Iseconds; hostname
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
df -h /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder | tail -1
cd /tmp && CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 nice -n 19 ionice -c2 -n7 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PYX'
import glob, hashlib, json, os, pickle, re
ROOTS = json.loads(r"""[{"root_id": "train-s02-batch-0001-autobot-full", "artifact_sha256": "80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6", "h_count": 15772, "file_list_sha256": "afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861", "key_pattern": "^train-s02-batch-0001_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0002-autobot-full", "artifact_sha256": "72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae", "h_count": 37292, "file_list_sha256": "ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95", "key_pattern": "^train-s02-batch-0002_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0003-autobot-full-r2", "artifact_sha256": "2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5", "h_count": 37194, "file_list_sha256": "417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e", "key_pattern": "^train-s02-batch-0003_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0004-autobot-full", "artifact_sha256": "012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e", "h_count": 33900, "file_list_sha256": "32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d", "key_pattern": "^train-s02-batch-0004_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0005-autobot-full", "artifact_sha256": "ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643", "h_count": 34287, "file_list_sha256": "4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58", "key_pattern": "^train-s02-batch-0005_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0006-autobot-full-r2", "artifact_sha256": "ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468", "h_count": 41600, "file_list_sha256": "d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980", "key_pattern": "^train-s02-batch-0006_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0007-autobot-full", "artifact_sha256": "c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af", "h_count": 38063, "file_list_sha256": "de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770", "key_pattern": "^train-s02-batch-0007_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0008-autobot-full", "artifact_sha256": "2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22", "h_count": 33590, "file_list_sha256": "844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3", "key_pattern": "^train-s02-batch-0008_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0009-autobot-full", "artifact_sha256": "285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e", "h_count": 35485, "file_list_sha256": "2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f", "key_pattern": "^train-s02-batch-0009_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0010-autobot-full", "artifact_sha256": "f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129", "h_count": 35179, "file_list_sha256": "2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785", "key_pattern": "^train-s02-batch-0010_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0011-autobot-full", "artifact_sha256": "1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31", "h_count": 34902, "file_list_sha256": "1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97", "key_pattern": "^train-s02-batch-0011_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0012-autobot-full", "artifact_sha256": "9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46", "h_count": 35005, "file_list_sha256": "b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c", "key_pattern": "^train-s02-batch-0012_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0013-autobot-full", "artifact_sha256": "d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd", "h_count": 33947, "file_list_sha256": "89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8", "key_pattern": "^train-s02-batch-0013_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0014-autobot-full", "artifact_sha256": "2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49", "h_count": 35426, "file_list_sha256": "a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb", "key_pattern": "^train-s02-batch-0014_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0015-autobot-full", "artifact_sha256": "7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc", "h_count": 43764, "file_list_sha256": "6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc", "key_pattern": "^train-s02-batch-0015_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0016-autobot-full", "artifact_sha256": "02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e", "h_count": 31464, "file_list_sha256": "fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994", "key_pattern": "^train-s02-batch-0016_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0017-autobot-full", "artifact_sha256": "c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13", "h_count": 42567, "file_list_sha256": "1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c", "key_pattern": "^train-s02-batch-0017_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0018-autobot-full", "artifact_sha256": "6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0", "h_count": 37754, "file_list_sha256": "548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469", "key_pattern": "^train-s02-batch-0018_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0019-autobot-full", "artifact_sha256": "98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50", "h_count": 37185, "file_list_sha256": "d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8", "key_pattern": "^train-s02-batch-0019_sample-[0-9]+-[0-9]+-[0-9]+$"}, {"root_id": "train-s02-batch-0020-autobot-full", "artifact_sha256": "4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544", "h_count": 31456, "file_list_sha256": "03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52", "key_pattern": "^train-s02-batch-0020_sample-[0-9]+-[0-9]+-[0-9]+$"}]""")
CK = json.loads(r"""{"20261006": ["epoch=100-b067089d59cd14d7d.ckpt", "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"], "20261007": ["epoch=100-b32f9d9371c094e85.ckpt", "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"], "20261008": ["epoch=100-b64f61b32ff894cdf.ckpt", "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"]}""")
H5ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder'
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()
import h5py
ok_all = True
for r in ROOTS:
    d = os.path.join(H5ROOT, r['root_id'])
    row = {'root_id': r['root_id'], 'dir': os.path.isdir(d)}
    if row['dir']:
        names = sorted(os.listdir(d))
        row['files'] = names
        fl = os.path.join(d, 'file_list.pkl')
        row['file_list_sha_ok'] = os.path.isfile(fl) and sha(fl) == r['file_list_sha256']
        if os.path.isfile(fl):
            with open(fl, 'rb') as f:
                L = pickle.load(f)
            keys = list(L.keys()) if isinstance(L, dict) else list(L)
            row['file_list_n'] = len(keys)
            pat = re.compile(r['key_pattern'])
            row['keys_match_pattern'] = all(pat.match(str(k)) for k in keys)
        h5 = os.path.join(d, '0.h5')
        if os.path.isfile(h5):
            row['h5_bytes'] = os.path.getsize(h5)
            with h5py.File(h5, 'r') as f:
                row['h5_groups'] = len(f)
        row['count_ok'] = row.get('file_list_n') == r['h_count'] and row.get('h5_groups') == r['h_count']
    good = bool(row['dir'] and row.get('file_list_sha_ok') and row.get('count_ok') and row.get('keys_match_pattern'))
    ok_all &= good
    print(('OK   ' if good else 'DIFF ') + json.dumps(row, sort_keys=True))
print('ALL 20 ROOTS CONSISTENT:', ok_all, '| sum h_count', sum(r['h_count'] for r in ROOTS))
for seed, (name, want) in sorted(CK.items()):
    found = []
    for cd in '/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17:/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3'.split(':'):
        found += glob.glob(os.path.join(cd, '**', name), recursive=True)
    if not found:
        print('CKPT', seed, 'NOT FOUND')
    for p in sorted(set(found)):
        print('CKPT', seed, 'OK  ' if sha(p) == want else 'DIFF', p, os.path.getsize(p))
p1 = '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/job_payload.json'
if p1 and os.path.isfile(p1):
    d = json.load(open(p1))
    print('seed-1 payload', p1, sha(p1), 'schema', d.get('schema'), 'samples', d.get('samples'), 'host', d.get('host'))
    rr = d.get('roots') or []
    keys = ('root_id', 'artifact_sha256', 'h_count')
    print('seed-1 roots', len(rr), '| root_id/artifact_sha256/h_count identical to seed 2 item by item:',
          [tuple(x.get(k) for k in keys) for x in rr] == [tuple(x[k] for k in keys) for x in ROOTS],
          '| file_list_sha256 identical:', [x.get('file_list_sha256') for x in rr] == [x['file_list_sha256'] for x in ROOTS])
    print('seed-1 h5_dir[0]', rr[0].get('h5_dir') if rr else None)
    print('seed-1 payload keys', sorted(d.keys()))
else:
    print('seed-1 payload: not given / not found', p1)
PYX
date -Iseconds
