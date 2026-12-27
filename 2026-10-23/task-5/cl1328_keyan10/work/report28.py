from stage28 import *
links['NOWDT']=D/'cl1324_dense/cl1326_close241.sh'
j=json.loads(admin(9775))
assert j['pid']==531296 and j['original_worker_state'] in ('S','R') and j['absent']==json.loads(authenticated(9768))['absent'] and not j['pending'] and j['cache']['init_seconds']==615.419642186
assert h(links['NOWDT'])==json.loads(t(log(9775,'meta.json')))['request_sha256']
now=datetime.datetime.fromtimestamp(j['at_ns']/1e9).strftime('%H:%M:%S')
k=j['original_memory_kib']
lapse=(j['at_ns']-j['cache']['at_ns'])/1e9
latest=f"{now}，#9775 核符原进程 531296，状态 {j['original_worker_state']}，常驻 {k['VmRSS']/2**20:.3f} GiB，累计峰值 {k['VmHWM']/2**20:.3f} GiB，未释放。主机当时可用 {j['host_memavailable_bytes']/2**30:.3f} GiB。初始化 I＝615.419642186 秒。缓存后 {lapse:,.3f} 秒为观测间隔，"+dt.split('为观测间隔，')[1].replace('{H68 X68','{H75 X75 NOWDT H68 X68')
print(latest)
build(head,section,latest,sys.argv[1] if len(sys.argv)>1 else 'SUMMARY_CL1328')
