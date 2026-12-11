"""Two local follow-ups: corrected fixture registration and native hardlink."""
import json,os,time,traceback
from pathlib import Path
from test_local import entry,registered,collect,rejects,InventoryRejected
H=Path(__file__).resolve().parent;root=H/'tests_followup'
def main():
    if root.exists():raise RuntimeError('follow-up output exists; no overwrite')
    root.mkdir();source=H/'tests_run/authority.sqlite3';e=entry(source);results=[]
    for name,fn in [('duplicate_authority_reject',lambda:rejects(lambda:collect([e,e],[str(source)],registration=registered([e])),InventoryRejected,'duplicate inventory path'))]:
        results.append({'case':name,'result':fn(),'passed':True})
    alias=root/'authority_alias.sqlite3'
    assert source.is_file() and not alias.exists()
    os.link(source,alias)
    a=entry(alias,'SNAPSHOT')
    result=rejects(lambda:collect([e,a],[str(source),str(alias)]),InventoryRejected,'identity/alias conflict')
    results.append({'case':'live_exclusion_hardlink_alias_reject','passed':True,'result':result,
      'source':str(source),'alias':str(alias),'source_identity':[source.stat().st_dev,source.stat().st_ino],
      'alias_identity':[alias.stat().st_dev,alias.stat().st_ino],'link_count':source.stat().st_nlink})
    record={'status':'PASS_LOCAL_FOLLOWUP_ONLY','at_ns':time.time_ns(),'results':results,'server_operations':0}
    with (root/'RESULT.json').open('x') as f:json.dump(record,f,indent=2)
    print(json.dumps(record));return 0
if __name__=='__main__':raise SystemExit(main())
