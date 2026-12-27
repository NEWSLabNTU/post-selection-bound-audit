from pathlib import Path
f=Path(__file__).resolve().parents[1]/'drafts/B55_draft.md'; t=f.read_bytes().decode('utf-8')
def r(a,b):
    global t
    assert t.count(a)==1,a
    t=t.replace(a,b)
r("I expect it to run longer than segment 1, so it meets the other user for longer [N01]","It probably runs longer than segment 1, so it meets the other user for longer; I have no timing on the card [N01]")
r("the step reads the card every 5 s | - |","the step reads the card every 5 s [C12] | - |")
r("That needs a release that names only the rest.","After such a failure you would have to release the remaining segments anew.")
f.write_bytes(t.encode('utf-8'))
