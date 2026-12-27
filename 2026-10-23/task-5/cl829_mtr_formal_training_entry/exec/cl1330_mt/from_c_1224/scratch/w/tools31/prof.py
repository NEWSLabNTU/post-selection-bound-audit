"""Where a made-up seed's time goes."""
import cProfile, pstats, runpy, sys
sys.argv = sys.argv[1:]
p = cProfile.Profile()
p.enable()
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
except SystemExit:
    pass
p.disable()
pstats.Stats(p).sort_stats('cumtime').print_stats(28)
