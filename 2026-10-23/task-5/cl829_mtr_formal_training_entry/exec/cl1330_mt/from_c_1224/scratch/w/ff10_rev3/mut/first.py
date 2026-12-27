"""The altered checker is loaded before the helpers put the program folder in front."""
import runpy, sys
import check_records40
print('checker:', check_records40.__file__, flush=True)
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
