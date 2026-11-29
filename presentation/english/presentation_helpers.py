"""Course-template drawing primitives shared by the English presentation builder."""
from pathlib import Path
import sys, io, json, copy, os
sys.path.insert(0,str(Path(__file__).resolve().parents[2] / 'artifacts/presentation/python-packages'))
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE,MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN
from pptx.enum.dml import MSO_LINE_DASH_STYLE

OUT=Path(__file__).resolve().parent
template=Path(os.environ.get('AIAA3800_PRESENTATION_TEMPLATE', str(Path(__file__).resolve().parent.parent / 'template/HAI_Course_Project_Presentation_Template.pptx')))
prs=Presentation(template)
original=list(prs.slides)
scale=13.333333/(prs.slide_width/914400)
prs.slide_width=Inches(13.333333);prs.slide_height=Inches(7.5)
C={'red':'94070A','text':'222B34','muted':'596571','rule':'D9DEE3','pale':'F6F7F9','rose':'F8EEEE','blue':'285F91','white':'FFFFFF','amber':'926324'}
FONT='Arial'
manifest=[]
SOURCES={
'H':'https://github.com/MoliaiELS/XIAO_ESP32S3_Stream/tree/c737d07eb4f34dbdf7dfe86a694d31f587b026f4',
'S':'https://github.com/SkylerFeng/3800',
'O':'https://github.com/BasedHardware/omi',
'Q':'https://github.com/OpenSQZ/OpenGlass',
'M':'https://github.com/microsoft/soundscape',
'A':'https://lbs.amap.com/api/amap-mobile/guide/android/walk-navi'
}
def c(v):return RGBColor.from_string(C.get(v,v))
def tx(s,x,y,w,h,t,sz=20,cl='text',bold=False,align=None):
 sh=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=sh.text_frame
 tf.clear();tf.word_wrap=True
 tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
 for i,line in enumerate(t.split('\n')):
  p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
  p.text=line;p.font.name=FONT;p.font.size=Pt(sz);p.font.bold=bold;p.font.color.rgb=c(cl)
  p.space_after=Pt(7)
  if align is not None:p.alignment=align
 return sh
def box(s,x,y,w,h,fill='pale',stroke=None):
 sh=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h))
 sh.fill.solid();sh.fill.fore_color.rgb=c(fill)
 if stroke:sh.line.color.rgb=c(stroke)
 else:sh.line.fill.background()
 return sh
def line(s,x,y,x2,y2,cl='rule',width=1):
 sh=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Inches(x),Inches(y),Inches(x2),Inches(y2))
 sh.line.color.rgb=c(cl);sh.line.width=Pt(width);return sh
def arrow(s,x,y,w=.35,h=.22):
 sh=s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,Inches(x),Inches(y),Inches(w),Inches(h))
 sh.fill.solid();sh.fill.fore_color.rgb=c('blue');sh.line.fill.background();return sh
def template_shape(s,sh):
 if sh.shape_type==13:
  return s.shapes.add_picture(io.BytesIO(sh.image.blob),int(sh.left*scale),int(sh.top*scale),int(sh.width*scale),int(sh.height*scale))
 new=copy.deepcopy(sh._element);s.shapes._spTree.insert_element_before(new,'p:extLst')
 dest=s.shapes[-1]
 dest.left=int(sh.left*scale);dest.top=int(sh.top*scale);dest.width=int(sh.width*scale);dest.height=int(sh.height*scale)
 dest.name='Course template '+str(sh.shape_id)
 return dest
def panel(s,x,y,w,h,title,body):
 box(s,x,y,w,h)
 box(s,x,y,.05,h,'red')
 tx(s,x+.22,y+.20,w-.44,.49,title,21,'red',True)
 tx(s,x+.22,y+.96,w-.44,h-1.0,body,19)
def node(s,x,y,w,h,title,body):
 box(s,x,y,w,h,'pale','rule')
 tx(s,x+.17,y+.19,w-.34,.43,title,21,'red',True)
 tx(s,x+.17,y+.88,w-.34,h-.92,body,17)
def statement(s,t,y=6.15):
 line(s,.65,y-.18,12.7,y-.18)
 tx(s,.73,y,11.95,.45,t,18,'muted')