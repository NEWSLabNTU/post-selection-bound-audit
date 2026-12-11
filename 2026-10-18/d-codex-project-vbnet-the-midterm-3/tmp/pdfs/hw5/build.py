import hashlib, io, json, math, re
from pathlib import Path
import fitz
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from PIL import Image, ImageOps, ImageDraw

src=Path(r'D:\Machine Learning NTU\hw5\submittion')
out=Path(__file__).resolve().parent
script=TTFont(r'C:\Windows\Fonts\FREESCPT.TTF')
cmap=script.getBestCmap()
glyphs=script.getGlyphSet()
def ref(doc,x,key):
    return int(re.search(r'\d+',doc.xref_get_key(x,key)[1])[0])
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def restyle(doc,page,number):
    trace=page.get_texttrace()
    for x,_,_,full,_,_ in page.get_fonts():
        if 'SegoePrint' not in full: continue
        name=full.split('+')[-1]
        chars={gid:cp for span in trace if span['font']==name for cp,gid,*_ in span['chars']}
        dest=TTFont(io.BytesIO(doc.extract_font(x)[3]))
        for gid,cp in chars.items():
            key=dest.getGlyphName(gid)
            if cp==32: continue
            old=dest['glyf'][key]
            if not getattr(old,'numberOfContours',0):continue
            if cp in cmap:
                model=cmap[cp]
                rec=DecomposingRecordingPen(glyphs)
                glyphs[model].draw(rec)
                sy=dest['head'].unitsPerEm/script['head'].unitsPerEm*1.22
                sx=dest['hmtx'][key][0]/max(1,script['hmtx'][model][0])
            else:
                own=dest.getGlyphSet()
                rec=DecomposingRecordingPen(own)
                own[key].draw(rec)
                sy=sx=1
            pen=TTGlyphPen(None)
            rec.replay(TransformPen(pen,(sx,.025*math.sin(gid),.14,sy*(1+.025*math.sin(cp)),0,16*math.cos(gid))))
            dest['glyf'][key]=pen.glyph()
        buf=io.BytesIO()
        dest.save(buf)
        doc.update_stream(ref(doc,ref(doc,ref(doc,x,'DescendantFonts'),'FontDescriptor'),'FontFile2'),buf.getvalue())
    # Give each run of joined letters a small baseline shift. Math operators and listings retain their original positions.
    for stream in page.get_contents():
        data=doc.xref_stream(stream)
        state={'active':False}
        def shift(m):
            token=m[0]
            if m[1]:
                state['active']=m[1] in (b'F1',b'F3') and any(f[4].encode()==m[1] and 'SegoePrint' in f[3] for f in page.get_fonts())
                return token
            if not state['active'] or len(token)<30 or b'<' not in token:return token
            parts=re.findall(rb'<[0-9A-Fa-f]+>|[-+.\d]+',token)
            result=[]
            for j,t in enumerate(parts):
                if t.startswith(b'<'):
                    rise=.49*math.sin(number+m.start()*.04+j*.89)
                    result.append(b'%.3f Ts %s Tj '%(rise,t))
                else:result.append(b'['+t+b']TJ ')
            return b' '+b''.join(result)+b'0 Ts '
        doc.update_stream(stream,re.sub(rb'/(F\d+) [\d.]+ Tf|\[(?:<[0-9A-Fa-f]+>|[-+.\d]+)+\]TJ',shift,data))
audit=[]
sheet=Image.new('RGB',(4*310,4*360),'white')
for n in range(1,17):
    s=src/f'p{n:02}.pdf'
    target=out/s.name
    with fitz.open(s) as d:
        pg=d[0]
        original=pg.get_text()
        code=[sp for sp in pg.get_texttrace() if 'Mono8' in sp['font'] or 'MonoLt' in sp['font']]
        clip=None
        if code:
            clip=fitz.Rect(0,min(sp['bbox'][1] for sp in code)-1,pg.rect.width,max(sp['bbox'][3] for sp in code)+1)
            pixels=pg.get_pixmap(clip=clip,matrix=fitz.Matrix(2,2)).samples
        restyle(d,pg,n)
        d.save(target,garbage=4,deflate=True)
    with fitz.open(target) as d:
        pg=d[0]
        assert len(d)==1 and re.sub(r'\s','',pg.get_text())==re.sub(r'\s','',original),s
        if clip:assert pixels==pg.get_pixmap(clip=clip,matrix=fitz.Matrix(2,2)).samples,s
        pix=pg.get_pixmap(matrix=fitz.Matrix(1.5,1.5))
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        box=ImageOps.invert(im.convert('L')).getbbox()
        assert box and box[0]>6 and box[2]<im.width-6,s
        im=im.crop(box); im.thumbnail((300,345))
        sheet.paste(im,((n-1)%4*310,(n-1)//4*360))
        if n==1:pg.get_pixmap(clip=(48,120,545,218),matrix=fitz.Matrix(1.5,1.5)).save(out/'detail.png')
    audit.append(dict(name=s.name,source=digest(s),result=digest(target)))
sheet.save(out/'overview.png')
(out/'audit.json').write_text(json.dumps(audit))

