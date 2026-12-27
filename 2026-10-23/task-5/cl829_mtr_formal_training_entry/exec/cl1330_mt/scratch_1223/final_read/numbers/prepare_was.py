"""The folders of a run, made by the delivered parent41. Usage: prepare_was.py <code folder> <release> <sha256>"""
import sys

sys.path.insert(0, sys.argv[1])
import parent41

parent41.prepare(parent41.c.release(sys.argv[2], sys.argv[3]), sys.argv[2])
