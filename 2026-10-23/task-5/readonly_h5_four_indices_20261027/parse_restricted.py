"""Four SHA-bound index files only. No imports/globals/object constructors."""
import collections,hashlib,io,json,pickle,pickletools,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
SAFE=set(('PROTO FRAME STOP MARK POP POP_MARK DUP NONE NEWTRUE NEWFALSE INT BININT BININT1 BININT2 LONG LONG1 LONG4 FLOAT BINFLOAT STRING BINSTRING SHORT_BINSTRING UNICODE BINUNICODE SHORT_BINUNICODE BINUNICODE8 BINBYTES SHORT_BINBYTES BINBYTES8 BYTEARRAY8 EMPTY_LIST LIST APPEND APPENDS EMPTY_TUPLE TUPLE TUPLE1 TUPLE2 TUPLE3 EMPTY_DICT DICT SETITEM SETITEMS EMPTY_SET ADDITEMS FROZENSET PUT BINPUT LONG_BINPUT MEMOIZE GET BINGET LONG_BINGET').split())
def sha(raw):return hashlib.sha256(raw).hexdigest()
def put(name,value):
    with (HERE/name).open('x',encoding='ascii') as f:json.dump(value,f,ensure_ascii=True,indent=2);f.write('\n')
class Restricted(pickle.Unpickler):
    def find_class(self,module,name):raise pickle.UnpicklingError('globals forbidden: '+module+'.'+name)
    def persistent_load(self,pid):raise pickle.UnpicklingError('persistent ID forbidden')
def inspect(raw):
    counts=collections.Counter();bad=[];strings=[];last=None;n=0
    for op,arg,pos in pickletools.genops(raw):
        n+=1;counts[op.name]+=1;last=(op.name,pos)
        if n>15000000:raise ValueError('opcode count limit')
        if op.name in ('UNICODE','BINUNICODE','SHORT_BINUNICODE','BINUNICODE8','STRING'):
            strings.append({'position':pos,'text':arg if len(arg)<512 else '<long string omitted>'});strings=strings[-3:]
        if op.name not in SAFE and len(bad)<12:
            bad.append({'opcode':op.name,'position':pos,'argument':arg if isinstance(arg,(str,int,type(None))) else '<nonprimitive>',
                        'preceding_strings':list(strings)})
    if last is None or last[0]!='STOP' or last[1]+1!=len(raw):raise ValueError('missing STOP or trailing bytes')
    return {'opcode_count':n,'counts':dict(counts),'forbidden':bad,'safe':not bad}
def shape(value,depth=0):
    if depth>2:return {'type':type(value).__name__,'len':len(value) if isinstance(value,(dict,list,tuple,set)) else None}
    if isinstance(value,dict):return {'type':'dict','len':len(value),'first_items':[[str(k),shape(v,depth+1)] for k,v in list(value.items())[:2]]}
    if isinstance(value,(list,tuple,set)):return {'type':type(value).__name__,'len':len(value),'first_items':[shape(v,depth+1) for v in list(value)[:2]]}
    if type(value) in (str,int,float,bool,type(None)):return value if not isinstance(value,str) or len(value)<300 else '<long string>'
    return {'type':type(value).__name__,'len':len(value)}
def main():
    read=json.loads((HERE/'READBACK.json').read_text(encoding='utf-8'));assert read['accepted']
    rows=[];raws=[]
    for r in read['records']:
        raw=(HERE/r['local_path']).read_bytes()
        if sha(raw)!=r['sha256']:raise RuntimeError('local SHA mismatch')
        info=inspect(raw);rows.append({'path':r['local_path'],'sha256':r['sha256'],'bytes':len(raw),**info});raws.append(raw)
    put('OPCODE_AUDIT.json',{'allowed_opcodes':sorted(SAFE),'allowed_globals':[],'files':rows})
    if any(not r['safe'] for r in rows):
        result={'status':'STOPPED_FORBIDDEN_OPCODE_NO_UNPICKLE','files':rows,'objects_constructed':0}
        put('PARSE_RESULT.json',result);print(json.dumps({'status':result['status'],'files':[{'path':r['path'],'forbidden':r['forbidden']} for r in rows]}));return 2
    objects=[]
    for raw in raws:objects.append(Restricted(io.BytesIO(raw)).load())
    result={'status':'PRIMITIVE_INDEX_PARSE_COMPLETE','files':[{'path':r['path'],'sha256':r['sha256'],'structure':shape(o)} for r,o in zip(rows,objects)],
            'globals_called':0,'external_resources_called':0,'scenes_opened':0}
    put('PARSE_RESULT.json',result)
    # Preserve only primitive index metadata, not scene contents. Not a target registry.
    for i,obj in enumerate(objects):put('parsed_%d.json'%i,obj)
    print(json.dumps(result,ensure_ascii=True));return 0
if __name__=='__main__':raise SystemExit(main())
