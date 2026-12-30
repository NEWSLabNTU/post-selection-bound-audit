"""P09 host/writer, 29I. Passive in-process locator, no business entry.

Give only already verified ordinary software metadata and public declarations.
Never pass a site, registry, grant, lease, user content, or the reader. Nothing
is imported from the application. The result cannot authorize an operation.
"""
import sys
from hashlib import sha256
from types import ModuleType


VERSIONS_SHA256 = '4bd34c2bff0507e7db8269e95d2fd37143c29796345fc0769465a900887969b8'
SOFTWARE = (
    ('after', '93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d'),
    ('cal2', '12ff8a410d21ca13cd4a7df6aeee421044c397a6deb5a1020a17aa3b2ec99dfa'),
    ('choice', '598be300f1aff40f0e2bf39b0751cc331160c5996860f346cd9c9dd67b119624'),
    ('core', 'bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e'),
    ('cosine_join', 'bd8a1b67344e7ac1233dec681a98d821d783ffc0b36d46ad42ca5a8f7d0ff707'),
    ('daily3', '7d8e77e328fbe96e3f22b2dbaae98fb98b2e684c561b70132750e2e1c7330502'),
    ('final', 'f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e'),
    ('flow', 'd7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee'),
    ('join', '925656842969a3f44a48854f88be8b81adb833bb3b0436d412179746fc5c2ed5'),
    ('joint', 'fdea65e024ab1483a1a8b2cd49f44511a0c9d90beb361e5c7efb436f70c2cce5'),
    ('link', '57ee345ea77774f83d2147d520272a532c47290f3e73fbe795e8b12e3cc167e5'),
    ('parent', '0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd'),
    ('post', 'be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7'),
    ('sections', '8285b66cfc8191fdb0687ae1b584941b5f0d7a176daac66260b11c481a355830'),
    ('six', '2d3380bbf43d14123f3fa9f80ad4aa18c61e85829c8c829f0bbea8605a63e52c'),
    ('three', '089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea'),
    ('transfer_join', 'de9f4c3278981875c0f1bbf4c9e9a6c180014198badce0d060a35732dd91860d'),
    ('wf.cosine22.bands', '8c87627fe90f8eea1f263895095d5db071ededd6f4b44f603e64840f280a086b'),
    ('wf.r2.day_bands', '6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4'),
    ('wf.r2.postlabel_analysis', 'a1bf3cd3927e4b8aec116785ebda99137fd1e5c93163b670c5f7b0383f84ab0f'),
    ('wf.r2.stat_inference', 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'),
    ('wf.secondary22.secondary_r2', '674851b4ae8682205210cdbd7fb201e494c5f8b2be7a6815d8ef54322c656871'),
    ('wire', '3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38'),
    ('host29h', '6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65'),
    ('file29', 'a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205'),
    ('connect29', '60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623'),
    ('service_link', '054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b'),
    ('writer29d_py39', 'e6b345e1fb1efdd564a9cc0429123964cf693f930b5e9031082eae24eefbc300'),
    ('budget29d_py39', '6d1ecf5474cf1f77145e2670c9839ace08a583064b5101cf7a390f7b2ce6d4fa'),
    ('resource29g', '5a200bfd044055cb382b8ca0497634c81e1d0b4a62ba526a903f37efa67d37f5'),
    ('host', 'a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38'),
    ('p7', '5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499'),
)
# Names are local to this report. Do not add them to the original manifest.
SYMBOLS = (
    ('host29h', 'Host241'), ('host', 'Host'), ('p7', 'P7'),
    ('connect29', 'run'), ('file29', 'Writer'), ('service_link', 'consume'),
    ('parent', 'run'), ('writer29d_py39', 'LengthMeter'),
    ('budget29d_py39', 'Shape'), ('resource29g', 'estimate'),
)
# Unbound software declarations only. A declaration is not a lease or liveness.
PORTS = ('current', 'site.enter', 'lease.valid', 'lease.release', 'emit',
         'site.encode', 'site.ret.save', 'site.means.save', 'site.check_saved',
         'site.predictions.check', 'site.open_new', 'site.open_means')


def runtime():
    return {'implementation': sys.implementation.name,
            'python': tuple(sys.version_info[:3]), 'platform': sys.platform,
            'word_bits': sys.maxsize.bit_length() + 1, 'byteorder': sys.byteorder,
            'isolated': sys.flags.isolated, 'no_bytecode': sys.dont_write_bytecode}


def _plain(table, names):
    if type(table) is not dict or any(type(k) is not str or k not in names for k in table):
        raise ValueError('expected a projection onto the named ordinary roles')


def locate(versions, software, installed, declarations, *, site_host=None, site_p7=None):
    """versions: original VERSIONS.json bytes or None, never a path.
    software: {role: (loaded_module, observed_source_sha256)} for 23 + 7 roles.
    installed: original two host/p7 pairs; site_host/site_p7 are just the two
    public module objects, never the site. Missing items may be omitted.
    declarations: a plain projection of public, unbound software symbols.
    No discovery, getattr fallback, invocation, writes, or independent readback.
    """
    _plain(software, tuple(k for k, _ in SOFTWARE[:-2]))
    _plain(installed, ('host', 'p7'))
    _plain(declarations, PORTS)
    if versions is not None and type(versions) is not bytes:
        raise ValueError('manifest bytes or None only')
    manifest = ('MISSING' if versions is None else
                'MATCH' if sha256(versions).hexdigest() == VERSIONS_SHA256 else 'DIFFERENT')
    pairs = {**software, **installed}
    matched = {}
    modules = {}
    for role, expected in SOFTWARE:
        if role not in pairs:
            matched[role] = 'MISSING'
            continue
        pair = pairs[role]
        if (type(pair) is not tuple or len(pair) != 2 or
                type(pair[0]) is not ModuleType or type(pair[1]) is not str):
            matched[role] = 'UNVERIFIED'
        elif pair[1] != expected:
            matched[role] = 'DIFFERENT'
        else:
            matched[role] = 'MATCH'
            modules[role] = pair[0]
    links = {}
    for role, reference in (('host', site_host), ('p7', site_p7)):
        links[role] = ('UNKNOWN' if role not in modules or reference is None else
                       'SAME' if reference is modules[role] else 'DIFFERENT')
    exports = {}
    for role, name in SYMBOLS:
        # Exact module type only. A lazy __getattr__ must never load software.
        exports[role + '.' + name] = (
            'UNKNOWN' if role not in modules else
            'DECLARED' if callable(vars(modules[role]).get(name)) else 'NOT_VISIBLE')
    ports = {n: ('UNKNOWN' if n not in declarations else
                 'DECLARED' if callable(declarations[n]) else 'NOT_CALLABLE') for n in PORTS}
    return {'runtime': runtime(), 'manifest': manifest, 'software': matched,
            'same_module': links, 'symbols': exports, 'ports': ports,
            'registration_live': 'NOT_PROBED', 'deployment': 'NOT_ATTESTED',
            'authority': 'NOT_CHECKED', 'reader': 'OUT_OF_SCOPE'}
