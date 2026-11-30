"""Offline structured-brief validation and rendering. No source locators are dereferenced."""
import argparse, html, json, re, sys, tempfile, unicodedata
from pathlib import Path
from xml.sax.saxutils import escape
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).resolve().parents[1]
SCHEMA=json.loads((ROOT/'assets/brief.schema.json').read_text())
ROLES=['change','finding','implication','constraint','decision','alternative','action']
ORDERS={m:ROLES for m in ['daily','session','weekly','engineering','portfolio','learning']}
ORDERS.update({m:['finding','change','implication','constraint'] for m in ['research','experiment','release']})
ORDERS.update(decision=['decision','finding','alternative','implication','constraint'], meeting=['decision','change','finding','constraint'],risk=['constraint','finding','implication','alternative'])
LABELS={
'en':{'change':'Meaningful progress','finding':'Evidence & findings','implication':'Why it matters','constraint':'Constraints & uncertainty','decision':'Decision','alternative':'Alternatives','action':'Next action','current':'Current state','baseline':'Baseline','assumptions':'Assumptions','sources':'Evidence notes','synthetic':'SYNTHETIC DEMONSTRATION','appendix':'Technical appendix','audience':'Audience','as_of':'As of'},
'es':{'change':'Avances relevantes','finding':'Evidencia y hallazgos','implication':'Por qué importa','constraint':'Restricciones e incertidumbre','decision':'Decisión','alternative':'Alternativas','action':'Siguiente acción','current':'Estado actual','baseline':'Estado previo','assumptions':'Supuestos','sources':'Referencias de evidencia','synthetic':'DEMOSTRACIÓN SINTÉTICA','appendix':'Anexo técnico','audience':'Audiencia','as_of':'Al corte del'}}
ES={'observed':'observado','documented':'documentado','inferred':'inferido','proposed':'propuesto','unknown':'desconocido','planned':'planeado','in_progress':'en curso','implemented':'implementado','reviewed':'revisado','tested':'probado','validated':'validado','synthetic_fixture':'prueba sintética','historical':'histórico','controlled_experiment':'experimento controlado','production':'producción','not_deployed':'no desplegado','deployed':'desplegado','operationally_verified':'verificado en operación','none':'sin verificación','personal':'personal','ceo':'dirección','engineering':'ingeniería','data_science':'ciencia de datos','project_management':'gestión de proyectos','external':'externa','inspected':'inspeccionado','reported':'reportado','inaccessible':'inaccesible','daily':'diario','session':'sesión','weekly':'semanal','research':'investigación','experiment':'experimento','decision':'decisión','meeting':'reunión','portfolio':'portafolio','risk':'riesgo','release':'lanzamiento','learning':'aprendizaje','private':'privado','internal':'interno','external_approved':'externo aprobado'}
class BriefError(ValueError): pass

def check(b):
    errors=sorted(Draft202012Validator(SCHEMA,format_checker=FormatChecker()).iter_errors(b),key=lambda e:str(e.path))
    if errors: raise BriefError('; '.join(f'{".".join(map(str,e.path)) or "root"}: {e.message}' for e in errors[:10]))
    def fail(message): raise BriefError(message)
    def strings(v):
        if isinstance(v,str): yield v
        elif isinstance(v,list):
            for x in v: yield from strings(x)
        elif isinstance(v,dict):
            for x in v.values(): yield from strings(x)
    if any(any(unicodedata.category(c) in ('Cc','Cf','Cs','Zl','Zp') for c in s) for s in strings(b)): fail('Use printable single-line strings; controls and invisible formatting are forbidden')
    ev={e['id']:e for e in b['evidence']}; claims={c['id']:c for c in b['claims']}
    if len(ev)!=len(b['evidence']) or len(claims)!=len(b['claims']): fail('Duplicate evidence or claim ID')
    if b['headline'] not in claims or claims[b['headline']]['placement']!='main': fail('Headline must reference a main claim')
    if b['audience']=='external' and b['disclosure']!='external_approved': fail('External output requires explicit approved disclosure classification')
    def resolve(ids):
        if not set(ids)<=ev.keys(): fail('Unknown evidence reference: '+str(set(ids)-ev.keys()))
    for c in b['claims']:
        cid=c['id']; resolve(c['evidence'])
        if c['critical'] and c['placement']!='main': fail(cid+': critical claim cannot be in appendix')
        if c['role']=='constraint' and not c['critical']: fail(cid+': constraints must be critical')
        if c['assertion'] in ('observed','documented','inferred') and not c['evidence']: fail(cid+': factual or inferred claim requires evidence')
        if c['assertion']=='observed' and not any(ev[x]['access']=='inspected' for x in c['evidence']): fail(cid+': observed needs inspected evidence')
        if c['assertion']=='documented' and all(ev[x]['access']=='inaccessible' for x in c['evidence']): fail(cid+': documented claim needs accessible/reported evidence')
        if c['activity'] in ('tested','validated') and c['verification'] in ('none','unknown','not_applicable'): fail(cid+': verification scope required')
        if c['delivery']=='operationally_verified' and c['verification']!='production': fail(cid+': operational verification requires production evidence scope')
        if c['assertion']=='proposed' and (c['activity'] not in ('proposed','planned','not_applicable','unknown') or c['delivery'] in ('deployed','operationally_verified')): fail(cid+': proposed claim cannot assert completed activity/delivery')
    if sum(c['role']=='action' and c['placement']=='main' for c in b['claims'])>1: fail('At most one prioritized main action')
    if b['baseline']:
        resolve(b['baseline']['evidence'])
        if not any(ev[x]['access']=='inspected' for x in b['baseline']['evidence']): fail('Baseline requires inspected evidence; otherwise use null')
    return b

def tr(b,s): return ES.get(s,s.replace('_',' ')) if b['language']=='es' else s.replace('_',' ')
def cite(ids): return ' ['+', '.join(ids)+']' if ids else ''
def claim_text(b,c,headline=False):
    tags=[]
    for k in ['assertion','activity','verification','delivery']:
        v=c[k]
        if v=='not_applicable' or (k=='assertion' and v=='observed'): continue
        if v not in tags: tags.append(v)
    details=' · '.join(tr(b,v) for v in tags)
    return (c['text'] if headline else c['text']+(' — '+'; '.join(c['qualifiers']) if c['qualifiers'] else '')+(' ('+details+')' if details else '')+cite(c['evidence']))
def headline_note(b,c):
    text=claim_text(b,c); return text[len(c['text']):].strip(' —')
def blocks(b,appendix=False):
    l=LABELS[b['language']]; lookup={c['id']:c for c in b['claims']}; head=lookup[b['headline']]
    selected=[c for c in b['claims'] if c['placement']==('appendix' if appendix else 'main')]
    if appendix and not selected: return []
    meta=' / '.join([tr(b,b['mode']).upper(),tr(b,b['audience']),tr(b,b['disclosure']),b['period'],l['as_of']+' '+b['as_of']])
    if b['synthetic']: meta=l['synthetic']+' / '+meta
    out=[('eyebrow',meta),('project',b['project']),('headline',l['appendix'] if appendix else head['text'])]
    ids=set()
    if not appendix:
        ids.update(head['evidence']); note=headline_note(b,head)
        if note: out.append(('note',note))
        if b['baseline']:
            ids.update(b['baseline']['evidence']); out.append(('note',l['baseline']+': '+b['baseline']['text']+cite(b['baseline']['evidence'])))
        else: out.append(('note',l['current']+' — '+('sin línea base verificada' if b['language']=='es' else 'no verified baseline')))
    order=list(dict.fromkeys(ORDERS[b['mode']]+ROLES)); order.remove('action'); order.append('action')
    for role in order:
        group=[c for c in selected if c['role']==role and (appendix or c['id']!=head['id'])]
        if group:
            out.append(('section',l[role]))
            for c in group:
                ids.update(c['evidence']); out.append(('body',claim_text(b,c)))
    if not appendix and b['assumptions']:
        out.append(('section',l['assumptions'])); out.extend(('body',a) for a in b['assumptions'])
    if ids:
        out.append(('source_heading',l['sources']))
        out.extend(('source',e['id']+' · '+e['locator']+' ('+tr(b,e['access'])+')') for e in b['evidence'] if e['id'] in ids)
    return out

def md_escape(s):
    # Escape HTML and Markdown syntax; do not create active links or headings from input.
    return re.sub(r'([\\`*_{}\[\]()#+.!|~>-])',r'\\\1',html.escape(s,quote=False))
def markdown(bs):
    prefix={'eyebrow':'','project':'**','headline':'# ','section':'## ','source_heading':'## ','body':'- ','note':'','source':'- '}
    return '\n\n'.join(prefix[k]+md_escape(t)+('**' if k=='project' else '') for k,t in bs)+'\n'
def html_doc(bs,lang):
    tags={'eyebrow':'p','project':'p','headline':'h1','note':'p','section':'h2','body':'p','source_heading':'h2','source':'p'}
    content='\n'.join(f'<{tags[k]} class="{k}">{html.escape(t)}</{tags[k]}>' for k,t in bs)
    return f'''<!doctype html><html lang="{lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Executive brief</title><style>body{{margin:0;color:#182b37;background:#fff;font:16px/1.5 system-ui,sans-serif}}main{{max-width:760px;margin:auto;padding:32px 24px}}.eyebrow,.note,.source{{font-size:0.9rem;color:#42545e;overflow-wrap:anywhere}}.project{{font-weight:700;color:#12635f}}h1{{font-size:clamp(1.6rem,4vw,2.3rem);line-height:1.15;margin:12px 0}}h2{{font-size:1rem;color:#12635f;margin:24px 0 6px}}p{{margin:7px 0;overflow-wrap:anywhere}}.source_heading{{border-top:1px solid #cbd5d9;padding-top:12px}}@media print{{main{{padding:0}}}}</style><main>{content}</main></html>'''

def font_paths():
    candidates=[('/usr/share/fonts/truetype/lato/Lato-Regular.ttf','/usr/share/fonts/truetype/lato/Lato-Bold.ttf'),('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),('/System/Library/Fonts/Supplemental/Arial.ttf','/System/Library/Fonts/Supplemental/Arial Bold.ttf'),('C:/Windows/Fonts/arial.ttf','C:/Windows/Fonts/arialbd.ttf')]
    for pair in candidates:
        if all(Path(p).is_file() for p in pair): return pair
    raise BriefError('No supported TrueType family found; install Lato/DejaVu or use Markdown/HTML')

def render_pdf(bs,path,paper):
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4,letter
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.colors import HexColor
    from reportlab.platypus import Paragraph
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    import fitz
    fonts=font_paths(); pdfmetrics.registerFont(TTFont('BriefRegular',fonts[0])); pdfmetrics.registerFont(TTFont('BriefBold',fonts[1]))
    w,h=letter if paper=='letter' else A4; margin=44; width=w-2*margin
    specs={'eyebrow':(9,12,'BriefBold','#42545e',0,12),'project':(12,15,'BriefBold','#12635f',0,6),'headline':(22,26,'BriefBold','#182b37',0,8),'note':(9,12,'BriefRegular','#42545e',0,5),'section':(11,14,'BriefBold','#12635f',11,4),'body':(11,15,'BriefRegular','#182b37',0,6),'source_heading':(9,12,'BriefBold','#42545e',12,3),'source':(9,12,'BriefRegular','#42545e',0,3)}
    y=h-margin-7; layout=[]
    for kind,t in bs:
        size,leading,font,color,before,after=specs[kind]; y-=before
        font_obj=pdfmetrics.getFont(font)
        if any(ord(ch) not in font_obj.face.charWidths for ch in t if not ch.isspace()): raise BriefError('Unsupported glyph in '+kind+'; use another font or Markdown/HTML')
        para=Paragraph(escape(t),ParagraphStyle(kind,fontName=font,fontSize=size,leading=leading,textColor=HexColor(color),splitLongWords=1))
        _,height=para.wrap(width,h); y-=height
        if y<margin: raise BriefError('One-page overflow at '+kind+'; revise noncritical wording or create appendix; no truncation or font shrinking')
        layout.append((para,y)); y-=after
    c=canvas.Canvas(str(path),pagesize=(w,h),invariant=1); c.setTitle('Executive brief'); c.setAuthor('Executive Briefing Skill')
    c.setStrokeColor(HexColor('#12635f')); c.setLineWidth(3); c.line(margin,h-margin+5,w-margin,h-margin+5)
    for p,y in layout:p.drawOn(c,margin,y)
    c.showPage();c.save()
    with fitz.open(path) as doc:
        if len(doc)!=1: raise BriefError('Expected exactly one PDF page')
        page=doc[0]; actual=page.get_text()
        norm=lambda s: re.sub(r'\s+','',unicodedata.normalize('NFC',s))
        if norm(actual)!=norm(''.join(t for _,t in bs)): raise BriefError('PDF text coverage/order mismatch')
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line['spans']:
                    x0,y0,x1,y1=span['bbox']
                    if x0<margin-2 or x1>w-margin+2 or y0<margin-4 or y1>h-margin+2 or span['size']<8.9: raise BriefError('PDF text bounds or font size failed')
        page.get_pixmap(matrix=fitz.Matrix(1.6,1.6),alpha=False).save(str(path.with_suffix('.png')))

def load(path):
    if Path(path).stat().st_size>1_000_000: raise BriefError('Input exceeds 1 MB')
    def unique(pairs):
        out={}
        for k,v in pairs:
            if k in out: raise BriefError('Duplicate JSON key: '+k)
            out[k]=v
        return out
    return check(json.loads(Path(path).read_text(encoding='utf-8'),object_pairs_hook=unique))
def render(b,out,fmt='all',paper='letter'):
    check(b); out=Path(out); out.mkdir(parents=True,exist_ok=True); bs=blocks(b); appendix=blocks(b,True)
    # Stage all outputs; a failure never publishes a new partially rendered set.
    with tempfile.TemporaryDirectory(dir=out) as d:
        tmp=Path(d)
        if fmt in ('md','all'): (tmp/'brief.md').write_text(markdown(bs),encoding='utf-8')
        if fmt in ('html','all'): (tmp/'brief.html').write_text(html_doc(bs,b['language']),encoding='utf-8')
        if fmt in ('pdf','all'): render_pdf(bs,tmp/'brief.pdf',paper)
        if appendix: (tmp/'appendix.md').write_text(markdown(appendix),encoding='utf-8')
        (tmp/'brief.json').write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        files=list(tmp.iterdir())
        targets=[out/p.name for p in files]
        if any(p.exists() or p.is_symlink() for p in targets): raise BriefError('Output files already exist; choose a fresh directory to preserve earlier reports')
        for p in files:p.replace(out/p.name)
    return sorted(str(p) for p in targets)
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    for command in ('validate','render'):
        q=sub.add_parser(command); q.add_argument('input')
        if command=='render':q.add_argument('--out',required=True);q.add_argument('--format',choices=['md','html','pdf','all'],default='all');q.add_argument('--paper',choices=['letter','a4'],default='letter')
    a=p.parse_args()
    try:
        b=load(a.input)
        if a.command=='validate': print('PASS: structural checks; semantic source review still required')
        else: print('\n'.join(render(b,a.out,a.format,a.paper)))
    except (BriefError,ValueError,OSError,ImportError) as exc: print('FAIL: '+str(exc),file=sys.stderr);return 2
    return 0
if __name__=='__main__':sys.exit(main())
