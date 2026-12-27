exec(compile(open('pairs10.py', encoding='utf-8').read(), 'pairs10.py', 'exec'))
late = [x for x in R[A] if x[0].startswith('先补（第 37 步）') or x[0].startswith('不同就停在 `F_differs`')]
R[A] = [x for x in R[A] if x not in late]
R[B] = R[B] + late
