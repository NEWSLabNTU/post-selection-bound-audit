"""CL308 common constants (synthetic stand-in of the pinned wave file)."""
import os
import sys


def install_guards():
    for b in BLOCKED:
        sys.modules.setdefault(b, None)
    patch_h5py()                     # w1r4


SEEDS = ('20261006', '20261007', '20261008')                            # wave seeds
ALL_SEED_SLOTS = ('20261006', '20261007', '20261008')
LEDGER_SHA = {
    '20261006': {'HEADER.json': '74394b36e0a204ec7ec7b150a817f8bed27bf83909e1b1d35bf91780d0cc2308', 'INDEX.json': '5e1794d3e8e71b1502fec518edb1b4c030521555c76aa2a7a88f952171229823', 'ACTION_IDENTITIES.jsonl': '77ab690807c7603aa3b5bcd3398d59140dc9d16835348f41a8763916c56ba7a2'},
    '20261007': {'HEADER.json': '8fc5039520fb2fead33d45135a5f2744ac98d744620c741ba17846b023645ced', 'INDEX.json': 'ab399069afa66c3165d9972eedc310cbd05c5ff7c0065d370aca4d4a00d4baf9', 'ACTION_IDENTITIES.jsonl': '77ab690807c7603aa3b5bcd3398d59140dc9d16835348f41a8763916c56ba7a2'},
    '20261008': {'HEADER.json': '59cf44300a9ff45ccb9259c25f11e2dcf093c2ae4ce19a6b49bccd6c3aeca5c8', 'INDEX.json': 'af8883bd1092a67afcef542aa13fff27a29600152df108c2afd68aff37dc2a4f', 'ACTION_IDENTITIES.jsonl': '77ab690807c7603aa3b5bcd3398d59140dc9d16835348f41a8763916c56ba7a2'}}
CHECKPOINT = {
    '20261006': {'path': '/synthetic/s20261006/'
                         'epoch=100.ckpt',
                'sha256': '6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567',
                'lineage_sha256': '277ab312436242845fedf3d6b4cbb4d230f986fc074218bf9e40bd0650cbdad4'},
    '20261007': {'path': '/synthetic/s20261007/'
                         'epoch=100.ckpt',
                'sha256': '980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d',
                'lineage_sha256': '781beab6f30b27d1dae0b8c1a51b241aad385ac8b5bdaa5bc878bb57aac15347'},
    '20261008': {'path': '/synthetic/s20261008/'
                         'epoch=100.ckpt',
                'sha256': '240f55a9597592490e21ed548f21d09f71cc95c390746cc15467f2db9bb7b5a5',
                'lineage_sha256': '136f40997e4c4a3305254aa3594e8f98e269fc20d07241b9556ffce7c382a4f4'}}
TRAIN_CONFIG = {
    '20261006': ('/synthetic/configs/womd-s20261006-v2.json',
                 'b481900b1dd7284c6bd7b578c0fc58b772515a5412218b3794d953d79142b3eb'),
    '20261007': ('/synthetic/configs/womd-s20261007-v2.json',
                 'fef57038f7ab9320bb05fc300452dc41efeff89fa83d7c4461303cb756c56aa4'),
    '20261008': ('/synthetic/configs/womd-s20261008-v2.json',
                 'ce4dd0859450164c1f46bab9176aaadbd3e1d4b305ed5c2f243200b5130742b4')}
ROOT_SEED = 20261117
EXP = {'N1': 1, 'N2': 2, 'N1b': 3}
