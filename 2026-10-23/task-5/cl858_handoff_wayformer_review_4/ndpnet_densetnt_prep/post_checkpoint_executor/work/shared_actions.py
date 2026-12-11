"""One shared deterministic action representation, with occupied slots numbered 1..n."""
def actions(row, rehearsal=False):
    base=row['roster'];outside=row['outside'];n=len(base)-1
    yield 'S0',base,None,None
    slots=range(1,min(n,1)+1) if rehearsal else range(1,n+1)
    for i in slots:
        yield f'D:{i}',base[:i]+base[i+1:],base[i],None
    for i in slots:
        for j,actor in enumerate(outside[:1] if rehearsal else outside):
            yield f'R:{i}:{j}',base[:i]+base[i+1:]+[actor],base[i],actor
    for i in slots:
        yield f'O:{i}',base[:i]+base[i+1:]+[base[i]],base[i],base[i]
