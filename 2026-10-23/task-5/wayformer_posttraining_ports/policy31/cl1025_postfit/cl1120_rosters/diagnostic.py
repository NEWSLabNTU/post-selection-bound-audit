from inputs import W,json,sys,read
import ntpath,posixpath
sys.path.insert(0,str(W/'entry'))
import entry_config
_,b=read(142)
for d in b[:3]:
    f=json.loads(d)['fields']
    p=f['controlled_stop']['value']['control_path']
    print('raw',p,'NT',ntpath.normpath(p),'POSIX',posixpath.normpath(p),'data order',f['data_order_seed'])
    print('fields',list(f))
