"""CL562 section 4 only: CSV projection, NPZ byte arithmetic, named PID/file stats.
Read-only server script. Never reads scores, predictions, HDF5 or training log contents.
"""
from pathlib import Path
import ast,base64,csv,datetime,hashlib,io,json,os,subprocess,sys,zipfile
import numpy as np
cfg=json.loads(base64.b64decode(sys.argv[1]));binding=json.loads(base64.b64decode(sys.argv[2]))
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p==Path(os.devnull):return
        if args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise RuntimeError('read-only query attempted write: '+str(p))
        if p.suffix.lower() in ('.h5','.hdf5') or p.resolve().is_relative_to(Path('/home/thsxw/cl131/cl286_noise_controls_data')):raise RuntimeError('query forbidden data: '+str(p))
sys.addaudithook(guard)
def stat(path):
    p=Path(path)
    try:s=p.stat();return dict(path=str(p),exists=True,size_bytes=s.st_size,mtime_ns=s.st_mtime_ns,mtime_utc=datetime.datetime.fromtimestamp(s.st_mtime,datetime.timezone.utc).isoformat())
    except FileNotFoundError:return dict(path=str(p),exists=False)
tree=ast.parse(Path(cfg['paths']['forward']).read_bytes());amps=None
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='AMPS' for t in node.targets):amps=ast.literal_eval(node.value)
if amps is None:raise RuntimeError('AMPS literal not found; no inferred amplitudes')
def npy_bytes(shape,dtype):
    stream=io.BytesIO();np.lib.format.write_array_header_1_0(stream,dict(descr=np.dtype(dtype).str,fortran_order=False,shape=shape))
    return len(stream.getvalue())+int(np.prod(shape,dtype=np.int64))*np.dtype(dtype).itemsize
def archive_bytes(arrays):
    # np.savez uses ZIP_STORED and force_zip64 for each local member.
    return 22+sum(30+len((name+'.npy').encode('ascii'))+20+size+46+len((name+'.npy').encode('ascii')) for name,size in arrays)
tiny=io.BytesIO();np.savez(tiny,test=np.array([0.,1.],dtype=np.float64));want=archive_bytes([('test',npy_bytes((2,),'float64'))]);observed=len(tiny.getvalue())
print('NPZ_BYTE_MODEL '+json.dumps(dict(observed=observed,expected=want,numpy=np.__version__)),flush=True)
if observed!=want:raise RuntimeError('NPZ arithmetic model differs on server; stop')
rows=[]
for i,seed in enumerate(sorted(binding['seeds']),1):
    path=Path(binding['seeds'][seed]['windows']);projected=[]
    with path.open(encoding='utf-8',newline='') as f:
        reader=csv.reader(f);header=next(reader);idx=[header.index(k) for k in ('window_id','L_w','n_occ')]
        for row in reader:projected.append((row[idx[0]],int(row[idx[1]]),int(row[idx[2]])))
    positive=sorted((r for r in projected if r[1]>0),key=lambda r:r[0].encode('utf-8'));ids=[r[0] for r in positive];draws=sum(k*L for _,L,k in positive)
    metadata=dict(schema=1,metric='Top-1 ADE gain',units='mm',role='A'+str(i),seed=seed,freeze_sha256='0'*64,bindings_sha256='0'*64,shares=[],window_order='positive-L_w windows in UTF-8 window_id order',draw_order='score_draws score[1] in original ascending q order; values are not sorted')
    sizes=[]
    for method in ('N1','N1b'):
        for j,amp in enumerate(amps[method]):
            key=method+'_'+str(j);metadata['shares'].append(dict(method=method,amplitude_index=j,amplitude=amp,draws=draws,gains_key=key+'_gains',offsets_key=key+'_offsets'))
            sizes.extend([(key+'_gains',npy_bytes((draws,),'float64')),(key+'_offsets',npy_bytes((len(ids)+1,),'int64'))])
    id_bytes=len(json.dumps(ids,ensure_ascii=False).encode('utf-8'));meta_bytes=len(json.dumps(metadata,ensure_ascii=False,sort_keys=True).encode('utf-8'))
    sizes.extend([('window_ids_utf8',npy_bytes((id_bytes,),'uint8')),('metadata_utf8',npy_bytes((meta_bytes,),'uint8'))])
    rows.append(dict(seed=seed,path=str(path),columns_used=['window_id','L_w','n_occ'],windows=len(projected),positive_windows=len(ids),draws_per_share=draws,shares=len(metadata['shares']),gain_array_bytes=8*draws*len(metadata['shares']),offset_array_bytes=8*(len(ids)+1)*len(metadata['shares']),ids_utf8_bytes=id_bytes,metadata_utf8_bytes=meta_bytes,expected_uncompressed_npz_bytes=archive_bytes(sizes),identity_placeholders='64 ASCII hex bytes each; actual values do not change size',prediction_files_read=0,score_values_used=0))
pid=588710;proc=Path('/proc')/str(pid)
if proc.exists():
    cmd=(proc/'cmdline').read_bytes().split(b'\0');rawstat=(proc/'stat').read_text();start_ticks=int(rawstat[rawstat.rfind(')')+2:].split()[19]);boot=int(next(line.split()[1] for line in Path('/proc/stat').read_text().splitlines() if line.startswith('btime ')))
    process=dict(pid=pid,exists=True,argv=[v.decode('utf-8','replace') for v in cmd if v],start_ticks=start_ticks,clock_ticks_per_second=os.sysconf('SC_CLK_TCK'),start_utc=datetime.datetime.fromtimestamp(boot+start_ticks/os.sysconf('SC_CLK_TCK'),datetime.timezone.utc).isoformat())
else:process=dict(pid=pid,exists=False)
result=dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),raw_size=rows,process=process,end_record=stat(cfg['training_watch']['end_record']),timing_log=stat(cfg['training_watch']['path']),training_file_contents_read=False,signals_sent=0,server_writes=0)
print('CL562_READONLY '+json.dumps(result,ensure_ascii=True),flush=True)
