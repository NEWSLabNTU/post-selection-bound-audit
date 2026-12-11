"""The sole exception eligible for exclusion under CL197 supplement 03."""
def allowed_empty_mask(exc,expected_file):
    if type(exc) is not IndexError or str(exc)!='index 0 is out of bounds for axis 0 with size 0':
        return None
    tb=exc.__traceback__;frames=[]
    while tb is not None:
        frames.append(tb);tb=tb.tb_next
    if not frames:return None
    last=frames[-1]
    if last.tb_frame.f_code.co_filename!=str(expected_file):return None
    matches=[t for t in frames if t.tb_frame.f_code.co_filename==str(expected_file)
             and t.tb_frame.f_code.co_name=='find_true_segments']
    if len(matches)!=1:return None
    mask=matches[0].tb_frame.f_locals.get('mask')
    if getattr(mask,'shape',None)!=(0,):return None
    return dict(exception_type='IndexError',message=str(exc),file=str(expected_file),
                line=last.tb_lineno,function=last.tb_frame.f_code.co_name)
