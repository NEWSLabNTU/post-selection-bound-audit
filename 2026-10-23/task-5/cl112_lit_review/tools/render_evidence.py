# -*- coding: utf-8 -*-
import pathlib, sys, fitz
root=pathlib.Path(__file__).resolve().parents[1]
for spec in sys.argv[1:]:
    name,number=spec.rsplit(':',1)
    with fitz.open(root/'raw'/('paper_'+name+'.pdf')) as document:
        page=document[int(number)-1]
        page.get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(root/'raw'/('evidence_'+name+'_p'+number+'.png'))
