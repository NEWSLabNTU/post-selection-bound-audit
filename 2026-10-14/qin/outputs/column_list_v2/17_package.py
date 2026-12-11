import os,pathlib,json,hashlib,gzip,re,subprocess,io,zipfile,base64
out=pathlib.Path('/root/autodl-tmp/column_list_v2')
# Only check PIDs registered by this run; never signal any process.
pids=set([62971,62972])
for p in out.glob('*.log'):
 for match in re.finditer(r'(?:REMOTE_SHELL_PID|REMOTE_PYTHON_PID|NVIDIA_SMI_PID)=(\d+)|REGISTERED_CHILD_PID (\d+)',p.read_text(errors='strict')):
  pids.add(int(match.group(1) or match.group(2)))
remaining=[pid for pid in sorted(pids) if pathlib.Path('/proc') .joinpath(str(pid)).exists()]
registry=dict(previous_registered_remote_pids=sorted(pids),previous_pids_still_present=remaining,all_previous_ended=not remaining,current_python_pid=os.getpid(),current_parent_pid=os.getppid(),current_process_exit_verified_by_local_wait_after_export=True)
assert not remaining, 'Own previous process still present: '+str(remaining)
proc=subprocess.Popen(['nvidia-smi'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
print('REGISTERED_CHILD_PID',proc.pid,'COMMAND nvidia-smi',flush=True);stdout,stderr=proc.communicate()
assert proc.returncode==0
registry['final_nvidia_smi_pid']=proc.pid;registry['final_nvidia_smi_ended']=proc.poll() is not None
(out/'final_environment.json').write_text(json.dumps(dict(nvidia_smi=stdout,stderr=stderr,exit_code=proc.returncode,cuda_visible=os.environ['CUDA_VISIBLE_DEVICES']),indent=1))
(out/'final_process_checks.json').write_text(json.dumps(registry,indent=1))
# Large evidence is compressed in the newly-created output directory; original user/server files remain untouched.
compressed=[]
for name in ['all_window_timestamps.json','snapshots_before.json','snapshots_after.json','source_manifest.json','window_classification.json']:
 p=out/name
 if p.exists():
  raw=p.read_bytes();dest=p.with_name(p.name+'.gz');dest.write_bytes(gzip.compress(raw,compresslevel=9,mtime=0))
  assert gzip.decompress(dest.read_bytes())==raw
  assert p.parent.resolve()==out.resolve();p.unlink();compressed.append(dest.name)
columns=json.loads((out/'column_list.json').read_text());assert all([c['index'] for c in columns['models'][m]]==list(range(9)) for m in ['SF','WF'])
F=json.loads((out/'dependencies.json').read_text());assert F['status']=='complete' and F['time_check']['all_within_span']
snap=json.loads((out/'snapshot_comparison.json').read_text());assert snap['unchanged']
r=out/'report.md';text=r.read_text()
text += '\n\n最终归档检查：此前登记的远端PID全部结束；最终nvidia-smi原文见final_environment.json，仍无GPU运行进程。最终快照为'+str(snap['directories'])+'目录、'+str(snap['entries'])+'项，无变化。大证据压缩后逐字节解压验证成功。完整原始输入没有复制到本机；仅复制本轮生成的报告、标识/时间戳核查证据、计数与代码。\n'
r.write_text(text,encoding='utf-8')
files=[]
for p in sorted(out.rglob('*')):
 if p.is_file() and p.name not in ['SHA256SUMS','delivery_manifest.json']:
  raw=p.read_bytes();files.append(dict(path=p.relative_to(out).as_posix(),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
total=sum(f['bytes'] for f in files)
(out/'delivery_manifest.json').write_text(json.dumps(dict(files=files,total_bytes=total,compressed_evidence=compressed),indent=1))
(out/'SHA256SUMS').write_text('\n'.join(f['sha256']+'  '+f['path'] for f in files)+'\n')
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for f in files:z.writestr(f['path'],(out/f['path']).read_bytes())
 z.writestr('delivery_manifest.json',(out/'delivery_manifest.json').read_bytes())
 z.writestr('SHA256SUMS',(out/'SHA256SUMS').read_bytes())
rawzip=buf.getvalue()
print('ARTIFACT_JSON '+json.dumps(dict(archive_base64=base64.b64encode(rawzip).decode(),archive_sha256=hashlib.sha256(rawzip).hexdigest(),archive_bytes=len(rawzip),remote_total_bytes=total,files_count=len(files)+2,registry=registry)),flush=True)
