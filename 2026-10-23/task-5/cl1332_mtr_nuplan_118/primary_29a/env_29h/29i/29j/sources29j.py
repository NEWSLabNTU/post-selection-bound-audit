"""P06 29J, in-memory binding of previously reviewed ordinary program bytes.
The caller supplies only the files needed by its own branch. No file lookup,
sys.modules registration, generated business request, or CLI.
"""
import builtins
from hashlib import sha256
from types import ModuleType

PINS = {
    "prepare.py": "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423",
    "desk29j.py": "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad",
    "entry29.py": "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8",
    "admin_link.py": "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649",
    "receive06.py": "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33",
    "disks06.py": "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6",
    "BINDINGS_0607.in.json": "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32",
    "01_s06_f3.in": "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd",
    "02_s06_score.in": "3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3",
    "03_s07_f3.in": "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f",
    "04_s07_score.in": "9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76",
    "runtime06.py": "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996",
    "witness.py": "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
}

def checked(files, name):
    data = files[name]
    if type(data) is not bytes or sha256(data).hexdigest() != PINS[name]:
        raise ValueError('source.' + name)
    return data

def module(files, name):
    if name not in PINS or not name.endswith('.py'):
        raise ValueError('module')
    data = checked(files, name)
    m = ModuleType(name[:-3])
    m.__file__ = '/pc/inert/ordinary/' + name
    if name == 'desk29j.py':
        prepare = module(files, 'prepare.py')
        def frozen_import(n, g=None, l=None, fromlist=(), level=0):
            if n == 'prepare' and level == 0:
                return prepare
            return builtins.__import__(n, g, l, fromlist, level)
        m.__builtins__ = dict(vars(builtins), __import__=frozen_import)
    exec(compile(data, m.__file__, 'exec', dont_inherit=True), m.__dict__)
    return m
