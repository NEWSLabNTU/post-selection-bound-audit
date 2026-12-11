#!/usr/bin/env python3
"""Bounded read-only NVIDIA occupancy sampler; does not initialize CUDA."""
import argparse, json, os, pathlib, subprocess, time

INTERVAL_S=300
PLANNED_INTERVALS=864
PLANNED_SAMPLES=PLANNED_INTERVALS+1
QUERY_TIMEOUT_S=20
MAX_LOG_BYTES=32*1024*1024

def atomic_json(path,obj):
    tmp=path.with_suffix(path.suffix+'.tmp')
    with tmp.open('x',encoding='utf-8') as f:
        json.dump(obj,f,sort_keys=True);f.write('\n');f.flush();os.fsync(f.fileno())
    os.replace(tmp,path);fd=os.open(path.parent,os.O_RDONLY);os.fsync(fd);os.close(fd)

def run_query(args):
    try:
        cp=subprocess.run(args,capture_output=True,text=True,timeout=QUERY_TIMEOUT_S,check=False)
        return {'status':'ok' if cp.returncode==0 else 'unknown','returncode':cp.returncode,'stdout':cp.stdout[:65536],'stderr':cp.stderr[:4096]}
    except subprocess.TimeoutExpired:
        return {'status':'unknown','error':'timeout','timeout_s':QUERY_TIMEOUT_S}
    except OSError as e:
        return {'status':'unknown','error':type(e).__name__,'message':str(e)[:500]}

def parse_csv(text):
    return [[x.strip() for x in line.split(',')] for line in text.splitlines() if line.strip()]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--runtime',type=pathlib.Path,required=True);a=ap.parse_args()
    rt=a.runtime.resolve();rt.mkdir(parents=True,exist_ok=True)
    log=rt/'samples.jsonl';status=rt/'status.json';lock=rt/'collector.lock'
    fd=os.open(lock,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600);os.write(fd,f'pid={os.getpid()} start={pathlib.Path("/proc/self/stat").read_text().split()[21]}\n'.encode());os.fsync(fd)
    start_mono=time.monotonic();start_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
    metadata={'schema':'gpu-occupancy-sampler-v1','pid':os.getpid(),'start_identity':int(pathlib.Path('/proc/self/stat').read_text().split()[21]),'server_start_utc':start_utc,'interval_seconds':INTERVAL_S,'planned_intervals':PLANNED_INTERVALS,'planned_samples_including_both_endpoints':PLANNED_SAMPLES,'planned_last_sample_offset_seconds':PLANNED_INTERVALS*INTERVAL_S,'query_timeout_seconds':QUERY_TIMEOUT_S,'max_log_bytes':MAX_LOG_BYTES,'idle_candidate_rule':'compute_process_count == 0 and each GPU memory_used_mib < 200; unknown query is never idle','clock_note':'Prior bounded check found server UTC lagged local UTC by 230.34-230.91 seconds; samples use server UTC plus monotonic offsets.'}
    atomic_json(rt/'metadata.json',metadata)
    outcome='running';actual=0
    try:
        for slot in range(PLANNED_SAMPLES):
            due=start_mono+slot*INTERVAL_S;delay=due-time.monotonic()
            if delay>0:time.sleep(delay)
            qgpu=run_query(['nvidia-smi','--query-gpu=index,uuid,name,utilization.gpu,memory.used,memory.total,pstate','--format=csv,noheader,nounits'])
            qproc=run_query(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_gpu_memory','--format=csv,noheader,nounits'])
            gpu_rows=parse_csv(qgpu.get('stdout','')) if qgpu['status']=='ok' else []
            proc_rows=parse_csv(qproc.get('stdout','')) if qproc['status']=='ok' else []
            idle=None
            if qgpu['status']=='ok' and qproc['status']=='ok':
                try: idle=(len(proc_rows)==0 and all(int(row[4])<200 for row in gpu_rows))
                except (ValueError,IndexError): idle=None
            row={'schema':'gpu-occupancy-sample-v1','slot':slot,'server_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'monotonic_offset_s':time.monotonic()-start_mono,'gpu_query':qgpu,'compute_query':qproc,'idle_candidate':idle}
            data=(json.dumps(row,sort_keys=True)+'\n').encode()
            current=log.stat().st_size if log.exists() else 0
            if current+len(data)>MAX_LOG_BYTES:raise RuntimeError('LOG_CAP_REACHED')
            with log.open('ab') as f:f.write(data);f.flush();os.fsync(f.fileno())
            actual+=1
            atomic_json(status,{'state':'running','pid':os.getpid(),'start_identity':metadata['start_identity'],'actual_samples':actual,'last_slot':slot,'last_server_utc':row['server_utc'],'next_due_monotonic_offset_s':(slot+1)*INTERVAL_S if slot<PLANNED_INTERVALS else None})
        outcome='completed'
    except BaseException as e:
        outcome='failed';atomic_json(rt/'failure.json',{'error':type(e).__name__,'message':str(e)[:1000],'actual_samples':actual,'server_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())});raise
    finally:
        atomic_json(status,{'state':outcome,'pid':os.getpid(),'start_identity':metadata['start_identity'],'actual_samples':actual,'server_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())})
        os.close(fd)
    return 0
if __name__=='__main__':raise SystemExit(main())
