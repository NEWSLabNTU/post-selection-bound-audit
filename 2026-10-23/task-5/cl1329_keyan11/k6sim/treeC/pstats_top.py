"""Research 11, CL1329. Print the top entries of a cProfile file of my synthetic probe.
Usage: python -I -B pstats_top.py <profile file> <how many>
"""
import pstats, sys

p = pstats.Stats(sys.argv[1])
n = int(sys.argv[2])
p.strip_dirs()
print('== by own time')
p.sort_stats('tottime').print_stats(n)
print('== by cumulative time')
p.sort_stats('cumulative').print_stats(n)
