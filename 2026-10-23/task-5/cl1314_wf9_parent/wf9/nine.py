"""Proposed WF-9 admin input exception evidence. Not a launcher or permission."""
from .item7 import need
from contextlib import redirect_stdout,redirect_stderr
import os

def check_nine(authority,original,exclusions,ds,writer,exceptions,build,common):
    # Original P5 namespace, interpreter, config, sources and common_utils
    # must be checked externally before any deserialization. No raw future
    # inspection; identity checks on authenticated descriptors precede reads.
    need(len(original)==5867 and len(exclusions)==len(set(exclusions))==9)
    need(list(exclusions)==sorted(exclusions) and ds.starting_frame==0 and writer.HISTORY==21)
    need(all(type(i) is int and 0<=i<5867 for i in exclusions))
    need(authority.precheck_all(original,exclusions,ds,writer,build,common) is True)
    need(authority.prelog_once('WF9-CL1314-a01',exclusions) is True)
    count=0
    traces={}
    try:
        with open(os.devnull,'w') as quiet,redirect_stdout(quiet),redirect_stderr(quiet):
            for i in exclusions:
                authority.at(i,'SOURCE')
                sid=original[i]['sid']
                scene=authority.read_one_original(i,sid)
                count+=1
                writer.clear_future(scene)
                writer.assert_cleared(scene,sid)
                authority.at(i,"IDENTITY")
                need(scene['id']==sid and str(scene['metadata']['sdc_id'])==original[i]['source_sdc'])
                authority.at(i,"EXCEPTION_MISMATCH")
                try:
                    ds.process(ds.preprocess(scene))
                except IndexError as e:
                    need(type(e) is IndexError)
                    ev=authority.empty_mask_only(e,common)
                    need(ev is not None and ev['file']==str(common) and ev['line']==197)
                    stack=[];tb=e.__traceback__
                    while tb is not None:
                        stack.append(tb.tb_frame.f_code.co_name)
                        tb=tb.tb_next
                    need(stack.count('find_true_segments')==1)
                    event=dict(ev,model='Wayformer',build=build,file='unitraj/datasets/common_utils.py',
                               phase='dataset.process(dataset.preprocess(scene))',original_stack=stack)
                    traces[i,sid]=event
                    need(exceptions.matches(dict(sid=sid,native_exception=event),i,
                         expected_build=build,original_rows=traces))
                    authority.verified(i,sid,event)
                else:
                    authority.at(i,'UNEXPECTED_SUCCESS')
                    raise ValueError('unexpected native success')
                del scene
        authority.at(None,"FINAL_CHECK")
        need(count==len(traces)==9)
        need(authority.keep_private_records_once(traces) is True)
    finally:
        need(authority.close_actual_read_count(count) is True)
