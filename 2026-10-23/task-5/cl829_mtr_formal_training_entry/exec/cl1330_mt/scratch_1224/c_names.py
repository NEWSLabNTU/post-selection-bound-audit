"""Of the 154 entries on C:, read only: links with the read-only mark, names that are no proper text, the greatest depth, files with several names."""
import os,re,stat,sys
from pathlib import Path
E=[m[1] for m in re.finditer(r"\(r'(.+)', (\d+), (\d+), (\d+), (\d+)\),", Path(sys.argv[1]).read_text('utf-8'))]
links=ro=odd=deep=n=0
for e in E:
    todo=['\\\\?\\'+e]; base=e.count('\\')
    while todo:
        with os.scandir(todo.pop()) as it:
            for x in it:
                n+=1; s=os.lstat(x.path); deep=max(deep,x.path.count('\\')-3-base)
                try: x.name.encode('utf-8')
                except UnicodeEncodeError: odd+=1
                if s.st_file_attributes&stat.FILE_ATTRIBUTE_REPARSE_POINT: links+=1; ro+=bool(s.st_file_attributes&stat.FILE_ATTRIBUTE_READONLY)
                elif stat.S_ISDIR(s.st_mode): todo.append(x.path)
print('entries',len(E),'things below',n,'links',links,'with the read-only mark',ro,'names that are no proper text',odd,'greatest depth below an entry',deep)
