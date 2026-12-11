"""Only external synthetic fixtures alter disk-space readings, or inject a single CL168 write failure."""
from pathlib import Path
import errno
import json
import os
import sys
import time

def install(T,root):
    run=root/'truth_run_01'
    case=root.name
    original=T.shutil.disk_usage
    original_recover=T.recover_role_result
    def generation():
        return T.load(run/'launch.json')['generation']
    def marker(row):
        with (root/'F4_OBSERVATIONS.jsonl').open('a',encoding='utf-8') as f:
            f.write(json.dumps(dict(row,at=time.time(),pid=os.getpid()))+'\n')
    def available(path):
        reading=original(path)
        frame=sys._getframe(1)
        op=frame.f_code.co_name
        if case=='F4old' and op=='run' and frame.f_locals.get('role')=='A3' and generation()==1:
            marker(dict(kind='low',generation=1,role='A3',function='run',path=str(path)))
            return reading._replace(free=0)
        if op not in ('require_role_capacity','persist_role_result'):
            return reading
        gen=generation()
        if op=='require_role_capacity':
            caller=frame.f_back
            role=caller.f_locals.get('role') if caller.f_code.co_name=='run' else 'STAGE'
            fault=(gen==1 and case in ('F4a','F4b','F4c','F4e') and role=='A3' or
                   gen==2 and case=='F4c' and role=='B2' or
                   gen==2 and case=='F4e' and role=='STAGE')
        else:
            role=frame.f_locals.get('role')
            fault=case=='F4b' and gen==1 and role=='A2'
        if not fault:return reading
        if op=='persist_role_result':assert frame.f_locals['synthetic_root'] is None and frame.f_back.f_code.co_name=='run_role'
        row=dict(kind='low',generation=gen,role=role,function=op,path=str(path),caller=frame.f_back.f_code.co_name,synthetic_root_none=frame.f_locals.get('synthetic_root') is None)
        if case=='F4b' and gen==1 and role=='A3' and op=='require_role_capacity':
            stem='%03d_A2'%T.FileJournal.sequence('A2')
            row['pre_refusal_a2']={
                'envelope':T.digest(run/'journal'/(stem+'.receipt.json')),
                'ack':T.digest(run/'journal'/(stem+'.ack.json')),
                'acknowledged':T.digest(run/'A2.acknowledged.json'),
            }
        marker(row)
        return reading._replace(free=0)
    def recover(directory,receipt,cfg,auth):
        result=original_recover(directory,receipt,cfg,auth)
        marker(dict(kind='recovered',generation=generation(),role=receipt['role']))
        return result
    T.shutil.disk_usage=available
    T.recover_role_result=recover
    if case=='F4d':
        from cl286_roles import Roles
        original_cross=Roles.cross
        def cross(self,seed,epsilon):
            if generation()==1 and seed==T.AN.SEEDS[0] and epsilon==T.AN.EPS[0]:
                staging=self.share(seed,epsilon)/'staging'
                staging.mkdir()
                partial=staging/'F4_PARTIAL.txt'
                with partial.open('x') as f:f.write('F4 retained partial synthetic CL168 product\n')
                marker(dict(kind='cross_enospc',generation=1,partial=str(partial)))
                raise OSError(errno.ENOSPC,'F4 injected CL168 write failure')
            return original_cross(self,seed,epsilon)
        Roles.cross=cross


