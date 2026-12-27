"""seed41.unlike / gives_back when the only difference between the two stages of C is F_decision."""
import sys, shutil
from pathlib import Path
A = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / 'pkg/code')]
import seed41 as S
one = A / 'faults_1/plain'
for name in ('plain', 'array_1', 'begin', 'array_4_once'):
    a, b = S.sealed([one]), S.sealed([A / 'faults_1' / name])
    print(name, 'first whole, second', name, S.unlike(a, b), S.gives_back(a, b), '| the other way', S.unlike(b, a), S.gives_back(b, a))
d = A / 'sign_1/one_sign'
print('another F_decision', S.unlike(S.sealed([one]), S.sealed([d])), S.gives_back(S.sealed([one]), S.sealed([d])))
