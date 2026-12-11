from pathlib import Path
import hashlib
import difflib

d = Path(__file__).resolve().parents[1]
answer = d / 'ANSWER_CL833_S1_PASS_LINE.md'
supplement = d / 'SUPPLEMENT_02B_CL833_R2_GATE_ANNOTATION.md'
def digest(data):
    return hashlib.sha256(data).hexdigest()
expected = '3e6c457087ff8e2ca48e4f9cae73bae3f2dad000ba8f22c6d1bb44a09452c7d4'
receipt = (d / ('CLAIMS_' + supplement.stem + '.txt')).read_text(encoding='utf-8').splitlines()
assert digest(supplement.read_bytes()) == expected and 'draft sha256 after fill: ' + expected in receipt and receipt[-1] == 'RESULT: PASS'
raw = answer.read_bytes()
assert digest(raw) == 'f93aa7e670feda4cee188af3dfa5858ec94df75df7504cdd4b24b17462e96e71'
before = raw.decode('utf-8').splitlines(keepends=True)
after = before.copy()
for line, old, new in [
    (27, 'below the largest finite binary32 value.', 'below the largest finite binary32 value [N01].'),
    (60, 'are exactly representable for any order.', 'can be represented without rounding in any order [N01].'),
]:
    assert before[line-1].count(old) == 1
    after[line-1] = before[line-1].replace(old,new)
assert [i for i,(a,b) in enumerate(zip(before,after),1) if a!=b] == [27,60]
with (d / 'records' / 'supp02b_changes.diff').open('x',encoding='utf-8',newline='') as out:
    out.writelines(difflib.unified_diff(before,after,'first submission','corrected submission',n=0))
answer.write_bytes(''.join(after).encode('utf-8'))
print('receipt', receipt[-1], 'supplement digest', expected, 'changed lines 27, 60', 'answer digest', digest(answer.read_bytes()))
