import json, sys
json.dump(dict(parts=json.load(open(sys.argv[1], encoding='utf-8'))), open(sys.argv[2], 'x', encoding='utf-8'))
