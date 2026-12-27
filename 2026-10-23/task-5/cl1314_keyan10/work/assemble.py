from c14 import *
import ast,difflib
def generate(folder,sources,code):
    folder.mkdir(exist_ok=False)
    diff=[]
    for f,s in zip(sources,code):
        with (folder/f.name).open('x',encoding='utf-8',newline='\n') as stream:stream.write(s)
        diff.extend(difflib.unified_diff(t(f).splitlines(True),s.splitlines(True),str(f.relative_to(T)),str((folder/f.name).relative_to(T))))
    return diff
if __name__=='__main__':
    base=Y/'wf'
    z0=j(RS/'BINDINGS.json')
    assert h(RS/'BINDINGS.json')=='46d8b53b176955e3bcaca47dcc994454d34125cbee4ca342349dd4b156f60099'
    assert all(h(G/(k+'.py'))==v for k,v in z0['reader'].items())
    f=G/'main.py'
    before='        need(m.ego==m.slots[0] and m.selected_ids is not None)'
    after="""        need(m.ego==m.slots[0])
        if model=='WF':
            need(type(m.has_annotation) is bool)
            need((m.has_annotation and type(m.selected_ids) is frozenset) or
                 (not m.has_annotation and m.selected_ids is None))
        else:need(m.selected_ids is not None)"""
    assert t(f).count(before)==1
    diff=generate(base/'readers39',[f],[t(f).replace(before,after)])
    orig=z0['reader']['main']
    new=h(base/'readers39/main.py')
    f=RS/'use.py'
    k="        check(mod,z['reader'][k])"
    assert t(f).count(k)==1
    change="""        if k=='main':
            need(z['reader'][k]=='%s')
            check(mod,'%s')
        else:check(mod,z['reader'][k])"""%(orig,new)
    diff+=generate(base/'handoff',[f],[t(f).replace(k,change)])
    with (base/'DELTA.diff').open('x',encoding='utf8') as stream:stream.writelines(diff)
