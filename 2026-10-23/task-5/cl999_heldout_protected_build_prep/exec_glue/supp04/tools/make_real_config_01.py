"""Write config/config_ho7b_real.json (CL999A supplement 03 section 1 / supplement 04 section 3): the real-mode run
configuration for apply_heldout_r3.py on 241. Deterministic; every digest below is a value read back on 241 or
from the published copies (records ssh_6466 probe, ssh_6468-6470 handoff copies, ssh_6471 input copies).
usage: python -I -B tools/make_real_config_01.py   (run from exec_glue/supp04)
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
W = '/home/thsxw/cl999_ho7b_decision'
I = W + '/inputs'
FINAL = '/home/thsxw/cl131/policy_real_cl231/runs/own/final'
SPLIT = 'ho7b'
SYSTEMS = ('20261006', '20261007', '20261008')
RECEIPT = {'20261006': 'bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317',
           '20261007': '2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7',
           '20261008': '1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4'}
BINDING = {'20261006': '531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41',
           '20261007': '491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0',
           '20261008': '1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca'}
HANDOFF = {'20261006': '22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269',
           '20261007': '49459486355102a0cc6abd630f13ba7ec777f367f5b6028cf4cd2ddb2c52bcf0',
           '20261008': '90ef12f61ab6f8273b2df7656b0975303b69f6a06071dc971a8da92cac0c8212'}
LEDGER = {'20261006': ('c1378fc1e19e4d6ab94b2c760795c3fda3ae85d28dada25fd1c9131485643df1',
                       '5659bad53f3b471cd2f90871fd66a13d74012cf4a0ebc63efa28021386ff54e6',
                       '84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70',
                       'epoch=100-b067089d59cd14d7d.ckpt'),
          '20261007': ('ee086a113088769c8a163dccfbe37a649cbea828b63b42804ee84388e93aed16',
                       'adbab74fa1d110fd28a398e85be296db8dec40e9336e8e828b1fd839471b7e68',
                       'e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645',
                       'epoch=100-b32f9d9371c094e85.ckpt'),
          '20261008': ('2811533823f15f897f31c5ddfaafcf2ca0183e6c64be3cb3a36eefa7a04fc05b',
                       '144379305b9b2312f26ada55512b8aa9eef06ebca61bdac728ab803889204a6b',
                       '2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381',
                       'epoch=100-b64f61b32ff894cdf.ckpt')}
CACHE_HEADER = 'edccc2b6ba953d6e57efedcb2c611b7155dd6ae8d96986f382694b62ce5ef8a8'
CACHE_HEADER_CANONICAL = '0d8a16bff873df7f83af6394a8a54a8555418d132a4060c9c0ecc94cd634db03'
CACHE_WINDOWS = '908f3340ca55cbdef27df7dc4adb7659daffffa0a7667bcb768604c2f378ad88'
TOOLS = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
ATTRIBUTES = 'c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430'
# supplement 02 answer 1: protected-receipt role -> field name
FIELDS = {'safe_keys_sha256': 'safe_keys_sha256', 'coverage': 'coverage_receipt_sha256',
          'source': 'input_manifest_sha256'}


def entry(path, sha):
    return {'path': path, 'sha256': sha}


def main():
    systems = {}
    for s in SYSTEMS:
        header, index, ckpt, ckpt_name = LEDGER[s]
        spec = {'cache_dir': W + '/cache', 'cache_header_sha256': CACHE_HEADER,
                'cache_header_canonical_sha256': CACHE_HEADER_CANONICAL, 'cache_windows_sha256': CACHE_WINDOWS,
                'ledger_dir': f'{W}/ledger_s{s}', 'ledger_header_sha256': header, 'ledger_index_sha256': index,
                'ledger_batch_size': 128, 'split': SPLIT, 'tools_sha256': TOOLS, 'checkpoint_sha256': ckpt,
                'checkpoint_filename': ckpt_name, 'window_attributes_sha256': ATTRIBUTES}
        systems[s] = {'binding': entry(f'{I}/public/cl977_s{s}.json', BINDING[s]),
                      'handoff': entry(f'{I}/handoffs/s{s}.bin', HANDOFF[s]),
                      'receipt': entry(f'{I}/public/CL984_s{s}_a1_RECEIPT.json', RECEIPT[s]),
                      'heldout_inputs': spec}
    config = {
        'schema': 'cl999a-apply-config-v2', 'input_mode': 'heldout', 'handoff_mode': 'real',
        'authorized_split': SPLIT,
        'approval': {'draft': entry(W + '/approval/APPROVAL_RECORD_7B_DRAFT_v3.md',
                                    '816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f'),
                     'signed': entry(W + '/approval/APPROVAL_RECORD_7B_SIGNED.md',
                                     '14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a')},
        'systems': systems,
        'references': entry(I + '/references_cl965.json',
                            'c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a'),
        'reference_assets_dir': FINAL,
        'safe_keys': entry(I + '/safe_keys_ho7b.json', 'a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c'),
        'protected_receipt': entry(I + '/build_receipt_cl999b.json',
                                   '332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721'),
        'protected_receipt_fields': FIELDS,
        'exposure': entry(I + '/exposure_ho7b.json', '9d2ff9bd7b8f09fb79576e3ed1960c003c0a9d2987a2c5c9ab927908cb1f3ec6'),
        'window_attributes': entry(I + '/window_attributes.csv', ATTRIBUTES),
        'read_roots': sorted([W + '/cache'] + [f'{W}/ledger_s{s}' for s in SYSTEMS]),
        'denied_probe': I + '/denied_probe_cl999a.txt',
    }
    raw = json.dumps(config, indent=1, sort_keys=True).encode('utf-8')
    out = HERE / 'config/config_ho7b_real.json'
    out.parent.mkdir(exist_ok=True)
    if out.exists() and out.read_bytes() != raw:
        raise SystemExit('config_ho7b_real.json exists with other bytes; write a new name instead')
    out.write_bytes(raw)
    digest = hashlib.sha256(raw).hexdigest()
    (HERE / 'config/config_ho7b_real.sha256').write_text(digest + '\n', encoding='ascii')
    print(digest, out.name)


if __name__ == '__main__':
    main()
