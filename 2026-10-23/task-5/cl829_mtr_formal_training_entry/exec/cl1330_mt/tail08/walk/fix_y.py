from fix_q import edit,W
if __name__=='__main__':
    # The real old folders hold the controller log that their job opened; the synthetic ones lacked it.
    edit(W/'intake_walk3.py',("    b=sub('collect.py',(M/('order139s'+s)/'collect.py').read_bytes());","    log=H/f'MT_CL1330_ORDER_HIGH_S{s}_{s}_code/controller.log'\n    if not log.exists():log.write_bytes(b'')\n    b=sub('collect.py',(M/('order139s'+s)/'collect.py').read_bytes());"))
    print('ok')
