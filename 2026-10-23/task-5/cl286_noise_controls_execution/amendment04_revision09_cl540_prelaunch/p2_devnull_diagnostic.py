"""Raw native diagnosis of the harness NUL resolve exception; no pass judgment."""
from pathlib import Path
import hashlib,json,os,sys,traceback
C=Path(__file__).resolve().parent;R=C/'records';values=dict(os_name=os.name,python=sys.version,devnull=os.devnull)
try:values['resolved_devnull']=str(Path(os.devnull).resolve())
except BaseException as e:values['resolve_exception']=dict(type=type(e).__name__,message=str(e),winerror=getattr(e,'winerror',None),traceback=traceback.format_exc())
try:
    fd=os.open(os.devnull,os.O_RDWR);values['os_open_devnull_fd']=fd;os.close(fd)
except BaseException as e:values['open_exception']=dict(type=type(e).__name__,message=str(e))
values['source_guard_lines']=(C/'p2_native_driver.py').read_text(encoding='utf-8').splitlines()[10:19]
values['local_after_record']=json.loads((R/'p2_native.after.json').read_bytes())
with (R/'P2_DEVNULL_DIAGNOSTIC.json').open('x',encoding='utf-8') as f:json.dump(values,f,ensure_ascii=False,indent=2)
print(json.dumps(values,ensure_ascii=True))
