"""A seed whose usability gate fails: F_decision and the verdict; and a stage given again (watch twice in one process). gatefail.py <new folder>"""
import sys
sys.argv = [sys.argv[0], sys.argv[1], '20261008', 'plain']
exec(compile(open(__file__.replace('gatefail', 'faults'), encoding='utf-8').read(), 'faults', 'exec'), dict(__name__='x', __file__=__file__))
