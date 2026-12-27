import os,sys
if 'WALK_ROOT' in os.environ:
    import posix_on_pc
    sys.executable=os.path.normpath(os.path.join(os.environ['WALK_ROOT'],'vt','thsxw_mtr_womd07_139_20261210','runtime','bin','python'))
