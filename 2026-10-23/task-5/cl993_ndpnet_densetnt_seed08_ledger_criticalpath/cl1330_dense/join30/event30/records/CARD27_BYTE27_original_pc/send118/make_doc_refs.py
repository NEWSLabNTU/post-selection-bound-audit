from pathlib import Path
root=Path(__file__).resolve().parent
for current,out in [('readback_hex2','doc_read27'),('terminal','doc_end27')]:
    body=(root/(current+'.py')).read_text('utf8')
    for a,b in [('CARD27_EXEC118','CARD27_SLOTPLAN118'),("'gate.txt'","'docgate.txt'"),("'gate.exit'","'docgate.exit'"),("'original_draft.md'","'slot_draft.md'"),('SUMMARY bound=40 refusals=0','SUMMARY bound=90 refusals=0'),('len(claims),40)','len(claims),90)'),('list(range(1,41))','list(range(1,91))')]:
        body=body.replace(a,b)
    with (root/(out+'.py')).open('xb') as w:w.write(body.encode('utf8'))
