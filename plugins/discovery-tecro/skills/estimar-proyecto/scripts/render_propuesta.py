"""Render TECRO Markdown proposals with the observed team format.
Dependencies: reportlab, fonttools. Fonts are local assets, without network calls.
"""
from pathlib import Path
import argparse,json,re,html,tempfile
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,BaseDocTemplate,Frame,PageTemplate,Paragraph,Table,TableStyle,Spacer,PageBreak,HRFlowable
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.utils import ImageReader
HERE=Path(__file__).resolve().parent
ASSETS=HERE.parent/'assets'
INK=colors.HexColor('#2A2A2A');MUTED=colors.HexColor('#6E6E6E');ORANGE=colors.HexColor('#F08305')
PAGE=A4;LEFT=RIGHT=63.8;TOP=56.7;BOTTOM=70.9;WIDTH=PAGE[0]-LEFT-RIGHT

def load_fonts():
    from fontTools.ttLib import TTFont as Font
    from fontTools.varLib.instancer import instantiateVariableFont
    cache=Path(tempfile.gettempdir())/'tecro-proposal-fonts';cache.mkdir(exist_ok=True)
    for w,name in [(400,'Tecro'),(700,'Tecro-Bold')]:
        target=cache/f'SpaceGrotesk-{w}-static-v2.ttf'
        if not target.exists():
            f=instantiateVariableFont(Font(ASSETS/'SpaceGrotesk-Variable.ttf'),{'wght':w},inplace=True,updateFontNames=True)
            subfamily='Regular' if w==400 else 'Bold'
            names={1:'Space Grotesk',2:subfamily,4:'Space Grotesk '+subfamily,6:'SpaceGrotesk-'+subfamily,16:'Space Grotesk',17:subfamily}
            for record in f['name'].names:
                if record.nameID in names:record.string=names[record.nameID].encode(record.getEncoding())
            f.save(target)
        pdfmetrics.registerFont(TTFont(name,str(target)))
    pdfmetrics.registerFontFamily('Tecro',normal='Tecro',bold='Tecro-Bold',italic='Tecro',boldItalic='Tecro-Bold')

def markup(s):
    s=html.escape(s)
    s=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',lambda m:f'<link href="{m[2]}" color="#2A2A2A"><u>{m[1]}</u></link>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    return re.sub(r'\x60([^\x60]+)\x60',r'<font name="Courier" size="9">\1</font>',s)

class SquareBulletParagraph(Paragraph):
    def draw(self):
        self.canv.saveState()
        self.canv.setFillColor(ORANGE)
        self.canv.rect(4,self.height-self.style.fontSize+2.5,2,2,stroke=0,fill=1)
        self.canv.restoreState()
        super().draw()

def render(src,out,meta):
    load_fonts()
    def style(name,size=10.5,leading=13.65,**kw):
        return ParagraphStyle(name,fontName=kw.pop('fontName','Tecro'),fontSize=size,leading=leading,textColor=kw.pop('textColor',INK),**kw)
    styles={
    'body':style('body',spaceAfter=7,splitLongWords=True),
    'title':style('title',22,26.4,spaceAfter=7,keepWithNext=True),
    'eyebrow':style('eyebrow',9,12,textColor=colors.HexColor('#808080'),spaceAfter=15,keepWithNext=True),
    'h1':style('h1',19,23,spaceBefore=6,spaceAfter=7,keepWithNext=True),
    'h2':style('h2',13,17,fontName='Tecro-Bold',spaceBefore=11,spaceAfter=7,keepWithNext=True),
    'small':style('small',9,12,textColor=MUTED,spaceAfter=7),
    'bullet':style('bullet',leftIndent=14,firstLineIndent=0,spaceAfter=5),
    'cell':style('cell',9.5,12.2,spaceAfter=0,splitLongWords=True),
    'num':style('num',9.5,12.2,spaceAfter=0,alignment=TA_RIGHT),
    'whitehead':style('whitehead',9.5,12,fontName='Tecro-Bold',textColor=colors.white,spaceAfter=0),
    'meta':style('meta',10.5,13.65,spaceAfter=0),
    'head':style('head',9,12,fontName='Tecro-Bold',spaceAfter=0)}
    def p(s,role='body'):return Paragraph(markup(s),styles[role])
    def tbl(lines):
        rows=[]
        for ln in lines:
            cs=[c.strip() for c in ln.strip().strip('|').split('|')]
            if all(re.fullmatch(':?-+:?',c.replace(' ','')) for c in cs):continue
            rows.append(cs)
        n=len(rows[0]);assert all(len(r)==n for r in rows)
        headers=rows[0]
        if n==2 and headers==['Rol','Participación prevista']:
            cards=[]
            for role,description in rows[1:]:
                content='<b>'+markup(role)+'</b><br/>'+markup(description)
                content=re.sub(r'(\d+ hs de tareas y \d+ hs de reserva)',r'<font color="#F08305">\1</font>',content)
                cards.append(Paragraph(content,styles['cell']))
            t=Table([cards],colWidths=[WIDTH/len(cards)]*len(cards),hAlign='LEFT')
            t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.5,colors.HexColor('#DDDDDD')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
            return t
        if headers==['#','TAREA','HORAS']:weights=[.07,.79,.14]
        elif n==2:weights=[.27,.73]
        elif n==3:weights=[.22,.48,.30]
        elif n==4:weights=[.46,.18,.18,.18]
        else:weights=[1/n]*n
        vals=[]
        for i,row in enumerate(rows):
            cells=[]
            for j,c in enumerate(row):
                numeric=(headers==['#','TAREA','HORAS'] and j==2) or (n==4 and j>0 and re.fullmatch(r'\d+(?:\s*h)?',c))
                role='whitehead' if i==0 and headers==['#','TAREA','HORAS'] else 'head' if i==0 else 'num' if numeric else 'cell'
                if headers==['#','TAREA','HORAS'] and 'Total de tareas pendientes' in row[1]:
                    c='<font color="'+('#F08305' if j==2 else '#FFFFFF')+'">'+markup(c)+'</font>'
                    cells.append(Paragraph(c,styles['num' if j==2 else 'cell']))
                else:cells.append(p(c,role))
            vals.append(cells)
        t=Table(vals,colWidths=[WIDTH*w for w in weights],repeatRows=1,hAlign='LEFT',splitByRow=1)
        commands=[('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#F6F6F4')),('LINEBELOW',(0,0),(-1,0),.8,ORANGE),('LINEBELOW',(0,1),(-1,-1),.35,colors.HexColor('#DDDDDD')),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]
        if headers==['#','TAREA','HORAS']:
            commands.extend([('BACKGROUND',(0,0),(-1,0),INK),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#D3D3D3'))])
            for i,row in enumerate(rows[1:],1):
                key=row[0].replace('**','')
                if i==1:commands.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#D5D5D5')))
                elif key in ['1','2','3']:commands.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#F5F5F5')))
                elif 'Total de tareas pendientes' in row[1]:commands.append(('BACKGROUND',(0,i),(-1,i),INK))
                elif 'Total de horas restantes' in row[1]:commands.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#FCE7CA')))
        if n==2:commands.append(('BACKGROUND',(0,1),(0,-1),colors.HexColor('#FAFAF8')))
        t.setStyle(TableStyle(commands));return t
    lines=src.read_text('utf-8').splitlines()
    story=[Spacer(1,33),p('DOCUMENTO DE ESTIMACIÓN   /   PROPUESTA TÉCNICA','eyebrow'),p(meta['title'],'title'),p('Estimación de esfuerzo, alcance y planificación.'),Spacer(1,8)]
    md=[['Cliente',meta.get('cliente','Banco de La Pampa')],['Proyecto',meta['proyecto']],['Preparado por','Tecro'],['Fecha de emisión',meta['fecha']],['Versión',meta['version']]]
    t=Table([[p(a,'head'),p(b,'meta')] for a,b in md],colWidths=[WIDTH*.35,WIDTH*.65],hAlign='LEFT')
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#DDDDDD')),('LEFTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('BACKGROUND',(0,0),(0,-1),colors.HexColor('#FAFAF8'))]))
    story.extend([t,Spacer(1,8)]);i=0
    while i<len(lines):
        s=lines[i].strip()
        if not s or s.startswith('# '):i+=1;continue
        if s=='<!-- PAGEBREAK -->':story.append(PageBreak());i+=1;continue
        if s.startswith('## '):
            title=s[3:]
            if title.startswith('08_') or title.startswith('Anexo técnico'):story.append(PageBreak())
            m=re.match(r'(\d\d_)\s+(.+)',title)
            story.append(Paragraph(f'<font color="#F08305" size="11">{m[1]}</font>   {html.escape(m[2])}',styles['h1']) if m else p(title,'h1'))
            rule=HRFlowable(width='100%',thickness=.45,color=INK,spaceBefore=0,spaceAfter=8);rule.keepWithNext=True;story.append(rule)
        elif s.startswith('### '):story.append(p(s[4:],'h2'))
        elif s.startswith('> '):story.append(p(s[2:],'small'))
        elif s.startswith('- '):story.append(SquareBulletParagraph(markup(s[2:]),styles['bullet']))
        elif s.startswith('|'):
            ls=[]
            while i<len(lines) and lines[i].strip().startswith('|'):ls.append(lines[i]);i+=1
            story.extend([tbl(ls),Spacer(1,9)]);continue
        else:
            para=[s]
            while i+1<len(lines) and lines[i+1].strip() and not lines[i+1].strip().startswith(('#','> ','- ','|','<!--')):
                i+=1;para.append(lines[i].strip())
            story.append(p(' '.join(para)))
        i+=1
    banner=ASSETS/'tecro-banner.png'
    def footer(c,d):
        c.saveState()
        if d.page==1 and banner.exists():
            im=ImageReader(str(banner));iw,ih=im.getSize();h=PAGE[0]*ih/iw;c.drawImage(im,0,PAGE[1]-h,width=PAGE[0],height=h,mask='auto')
        c.setStrokeColor(INK);c.setLineWidth(.6);c.line(LEFT,53,PAGE[0]-RIGHT,53)
        c.setFillColor(MUTED);c.setFont('Tecro',8);c.drawString(LEFT,40,'tecro.dev · Documento confidencial');c.drawRightString(PAGE[0]-RIGHT,25,str(d.page));c.restoreState()
    out.parent.mkdir(parents=True,exist_ok=True)
    d=BaseDocTemplate(str(out),pagesize=PAGE,leftMargin=LEFT,rightMargin=RIGHT,topMargin=TOP,bottomMargin=BOTTOM,title=meta['title'],author='Tecro')
    frame=Frame(LEFT,BOTTOM,WIDTH,PAGE[1]-TOP-BOTTOM,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id='content')
    d.addPageTemplates(PageTemplate(id='main',frames=[frame],onPage=footer))
    d.build(story)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('markdown');ap.add_argument('metadata');ap.add_argument('pdf');a=ap.parse_args()
    render(Path(a.markdown),Path(a.pdf),json.loads(Path(a.metadata).read_text('utf-8')))

