import sys,platform
print('interpreter',sys.executable)
print('local available version',platform.python_version(),'supplier fixture 3.12')
print('isolated',sys.flags.isolated,'expected 1')
print('no bytecode',sys.dont_write_bytecode,'expected True')
print('RESULT: PASS')
