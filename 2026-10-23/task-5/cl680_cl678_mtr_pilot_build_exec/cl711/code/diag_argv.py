#!/usr/bin/env python3
"""CL711 diagnostic: print the raw argv the interpreter receives (to see shell path conversion)."""
import sys
for i, a in enumerate(sys.argv[1:], 1):
    print("ARGV", i, repr(a))
