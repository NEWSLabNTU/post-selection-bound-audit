"""Look up a digest prefix, CL number, basename fragment or kind."""
import argparse
import csv
from pathlib import Path
import re
import sqlite3
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    query = parser.parse_args().query.strip()
    if not query:
        parser.error("empty search")
    database = Path(__file__).resolve().with_name("QUERY.sqlite3")
    db = sqlite3.connect(database.as_uri()+"?mode=ro",uri=True)
    try:
        if re.fullmatch(r"cl[0-9]+",query,re.I):
            where, param = "instr('|' || cls || '|', ?) > 0", "|"+query.upper()+"|"
        elif db.execute("SELECT 1 FROM files WHERE kind=? LIMIT 1",(query.lower(),)).fetchone():
            where,param = "kind=?",query.lower()
        elif re.fullmatch(r"[a-f0-9]{1,64}",query,re.I):
            where,param = "(digest GLOB ? OR instr(name,?)>0)",(query.lower()+"*",query.casefold())
        else:
            where,param = "instr(name,?)>0",query.casefold()
        if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(errors="backslashreplace")
        out = csv.writer(sys.stdout,delimiter="\t",lineterminator="\n")
        out.writerow(("相对路径","SHA-256","种类","状态词","引用它的文件数","层"))
        statement = "SELECT path,name,digest,kind,status,layer FROM files WHERE "+where+" ORDER BY (layer='doc') DESC, path"
        for path,name,digest,kind,flags,layer in db.execute(statement,param if isinstance(param,tuple) else (param,)):
            keys = ("p:"+path.casefold(), "n:"+name if digest!="PROTECTED_NOT_OPENED" else "", "h:"+digest)
            n = db.execute("SELECT count(DISTINCT source) FROM refs WHERE ref IN (?,?,?)",keys).fetchone()[0]
            out.writerow((path,digest,kind,flags,n,layer))
    finally:
        db.close()


if __name__=="__main__":
    main()

