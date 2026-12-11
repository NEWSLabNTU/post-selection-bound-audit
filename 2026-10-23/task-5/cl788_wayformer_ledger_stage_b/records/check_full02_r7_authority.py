"""Read and check the user's explicit optional-r7 scope and the proposed bundle identities."""

from hashlib import sha256
from pathlib import Path


TASK = Path(__file__).resolve().parents[1]
RECORDS = TASK / 'records'


def pinned(path, expected):
    data = path.read_bytes()
    value = sha256(data).hexdigest()
    print(f'{path.name} observed={value} expected={expected}', flush=True)
    if value != expected:
        raise ValueError(path.name)
    return data


release_sha = 'a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea'
name = 'GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2'
doc = pinned(TASK / (name + '.md'), release_sha).decode('utf-8')
claim = (TASK / ('CLAIMS_' + name + '.txt')).read_text(encoding='utf-8').splitlines()
if claim[-1] != 'RESULT: PASS' or claim[1] != 'draft sha256 after fill: ' + release_sha:
    raise ValueError('user-provided release receipt is not bound')
clauses = ('种子 20261006、20261007 现在开始', '正式账本与证书账本必须在同一张卡上算',
           '证书的并发（可选，代码记为 r7）', '每个动作独立做批 1 前向',
           '分窗先落分片再写回执', '用串行另算一次 4 个演练窗', '中位步时升幅超过 10%')
for clause in clauses:
    claimed, = [(number,line) for number,line in enumerate(doc.splitlines(),1) if clause in line]
    print(f'release line {claimed[0]}: {claimed[1]}', flush=True)
pinned(TASK / 'SHA256SUMS_CL788_CODE_r7.txt', 'e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4')
pinned(RECORDS / 'full02_r7_package/CL788_FULL02_R7.tar', '6f2e30f62c8edde742e47d2e61039ecc07b6dd9b2426665c05f8bb119d5d9950')
pinned(RECORDS / 'coordinate_full02.py', '237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518')
print('FULL02_R7_EXPLICIT_SCOPE_PASS')
