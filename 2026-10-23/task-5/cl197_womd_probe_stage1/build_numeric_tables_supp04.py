"""Use final supplement04 aggregate artifacts with the existing table formatter."""
from pathlib import Path
import build_numeric_tables as tables
tables.RESULT=Path(__file__).resolve().parent/'aggregate_results_supp04'
if __name__=='__main__':tables.main()
