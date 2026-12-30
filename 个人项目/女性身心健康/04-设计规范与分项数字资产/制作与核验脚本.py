from pathlib import Path
from xml.sax.saxutils import escape
import csv, subprocess, math, json, zipfile, shutil
from xml.etree import ElementTree as ET
from decimal import Decimal
root=Path(__file__).resolve().parent.parent; base=root.parent
D=root/'02-数据集与逻辑定稿';N=root/'03-视觉叙事、编码与线框'; A=root/'04-设计规范与分项数字资产'; B=root/'05-装配初稿与12极轮盘终测'; C=root/'06-最终完成稿'; dt=A/'数据轨资产';at=A/'画风轨资产'
with (D/'基础数据集.csv').open(encoding='utf-8-sig') as f: data={r['record_id']:r for r in csv.DictReader(f)}
assert len(data)==11
BG='#F6F3EE'; INK='#202D35'; ROSE='#A14B58'; TEAL='#18736D'; TRACK='#D8E0DF'; WHITE='#FFFFFF'; MUTED='#475B60'; LIGHT_ROSE='#F2E5E4'; LIGHT_TEAL='#E2EEEA'; LINE='#C3CCC8'; F='Noto Sans CJK SC'; MONO='DejaVu Sans Mono'
W,H=1080,1920

def el(tag,attrs='',body=''):return f'<{tag} {attrs}>{body}</{tag}>' if body else f'<{tag} {attrs}/>'
def tx(x,y,t,size=24,bold=False,color=INK,anchor='start',mono=False,attrs=''):
 return f'<text x="{x}" y="{y}" font-family="{MONO if mono else F}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}" text-anchor="{anchor}" {attrs}>{escape(t)}</text>'
def rect(x,y,w,h,col,rx=0,attrs=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{col}" {attrs}/>'
def line(x1,y1,x2,y2,col=LINE,width=1.5,attrs=''):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{width}" {attrs}/>'
def path(d,stroke,col='none',width=3):return f'<path d="{d}" fill="{col}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
def group(id,body,x=0,y=0):return f'<g id="{id}" transform="translate({x} {y})">{body}</g>'
def svg(id,w,h,body):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(id)}</title>{body}</svg>'
def put(p,s):p.write_text(s,encoding='utf-8')
def save_svg(path_,w,h,body):put(path_,svg(path_.stem,w,h,body));ET.parse(path_)
def export(s,p,w):subprocess.run(['inkscape',str(s),'--export-type=png',f'--export-filename={p}',f'--export-width={w}'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def val(id):return Decimal(data[id]['value'])
def pv(id):return f'{val(id):.1f}%'
# Original nonquantitative conversation visual asset: two speech forms, tiny olive lines, no numerical mapping.
icon=path('M22 18 H105 Q124 18 124 37 V62 Q124 82 105 82 H66 L44 96 V82 H22 Q6 82 6 62 V37 Q6 18 22 18 Z',ROSE,LIGHT_ROSE,3.5)+path('M91 77 H153 Q170 77 170 95 V119 Q170 136 153 136 H144 V152 L122 136 H91 Q73 136 73 119 V95 Q73 77 91 77 Z',TEAL,LIGHT_TEAL,3.5)+line(26,42,98,42,ROSE,4,'stroke-linecap="round"')+line(26,57,80,57,ROSE,4,'stroke-linecap="round"')+line(94,101,151,101,TEAL,4,'stroke-linecap="round"')+line(94,116,132,116,TEAL,4,'stroke-linecap="round"')
save_svg(at/'对话与支持-原创非定量图符.svg',180,164,icon)
export(at/'对话与支持-原创非定量图符.svg',at/'对话与支持-原创非定量图符.png',360)
# Go beyond palette declaration: a content-free visual style proof (no topic, no fake stats).
style=rect(0,0,780,420,BG)+rect(42,42,334,336,WHITE,18)+rect(42,42,334,8,ROSE,4)+rect(404,42,334,336,LIGHT_TEAL,18)+rect(404,42,334,8,TEAL,4)
# type/line rhythm visual placeholder forms; no data, no letterforms
for x,c in [(70,ROSE),(432,TEAL)]:
 style+=rect(x,88,65,9,c,4)+rect(x,120,220,25,INK,5)+rect(x,165,171,10,MUTED,4)+rect(x,190,205,10,TRACK,4)+rect(x,215,148,10,TRACK,4)+rect(x,262,232,1,LINE)+rect(x,296,84,44,c,8)+rect(x+102,296,84,44,TRACK,8)
save_svg(A/'风格试片.svg',780,420,style); export(A/'风格试片.svg',A/'风格试片.png',1560)
# Data trajectory: 4 assets with fully editable text/group named per ID.
# Module 1 two standalone direct-read cards.
card=''
for id,x,title,descr in [('MH01',0,'严重心理困扰筛查','K6 量表分数 13–24'),('MH02',496,'孤独感筛查阳性','ULS3 量表分数 6–9')]:
 body=rect(0,0,456,170,WHITE,14)+rect(0,0,456,7,ROSE,3)+tx(24,44,title,26,True)+tx(24,114,pv(id),68,True,ROSE,mono=True)+tx(24,148,descr,20,color=MUTED)
 card+=group(id,body,x)
save_svg(dt/'01-心理状态双指标.svg',952,170,card)
# bars with exact geometry (not rounded pixels in vector), no visual overclaim. bar bars from 0–100.
metrics=[]
def bars(ids,col,display):
 out=''; xs=302; scale=540
 out+=line(xs,27,xs+scale,27,MUTED,1.4)
 for tick in [0,25,50,75,100]:
  x=xs+scale*tick/100
  out+=line(x,24,x,31,MUTED,1.4)+tx(x,17,str(tick)+'%' if tick==100 else str(tick),18,color=MUTED,anchor='middle',mono=True)
 for j,id in enumerate(ids):
  y=48+62*j;w=val(id)*Decimal(scale)/100; ss=f'{w:.2f}'
  o=tx(0,y+26,display.get(id,data[id]['indicator_name']),25,bold=id=='AC01')+rect(xs,y+5,scale,26,TRACK,3)+rect(xs,y+5,ss,26,col,3,attrs=f'id="bar-{id}" data-value="{val(id)}"')+tx(952,y+26,pv(id),27,True,col,anchor='end',mono=True)
  out+=group(id,o); metrics.append([id,ss,str(val(id)),scale,ss,0])
 return out
b1=bars(['AC01','AC02','AC03','AC04'],ROSE,{})
b2=bars(['SC01','SC02','SC03','SC04'],TEAL,{'SC02':'可公开讨论健康与福祉','SC04':'校园成员互相关照'})
save_svg(dt/'02-学业负面影响横条.svg',952,290,b1);save_svg(dt/'03-校园支持感知横条.svg',952,290,b2)
# Service independent not used as support coverage or unmet need
service=rect(0,0,952,125,LIGHT_TEAL,16)+tx(23,47,'过去12个月曾接受心理健康服务',27,True)+tx(23,85,'自报接受心理或精神健康服务',22,color=MUTED)+tx(926,80,pv('SV01'),65,True,TEAL,anchor='end',mono=True)
service=group('SV01',service)
save_svg(dt/'04-心理健康服务使用.svg',952,125,service)
for q in dt.glob('*.svg'):export(q,q.with_suffix('.png'),1904)
# Assemble editable SVG by direct composition of independently saved groups. No rasterized type or external assets.
header=rect(0,0,W,H,BG)+rect(64,60,48,8,ROSE,4)+rect(116,60,48,8,TEAL,4)+tx(64,103,'校园心理健康 · 调查数据观察',23,True,MUTED)+tx(64,188,'压力与支持',76,True)+tx(64,249,'高校女性心理健康观察',43,True)+tx(64,295,'ACHA 2024 春季本科参考组 · 顺性别女性类别',25,color=MUTED)+tx(64,327,'类别总体 n = 51,844；各题有效分母未单独列示',22,color=MUTED)+group('conversation-icon',icon,829,112)+line(64,351,1016,351,INK,2)
# Section hierarchy uses small vertical color marks as section grouping not decorative badges.
def sect(y,color,title,sub=None):
 s=rect(64,y-28,7,33,color,3)+tx(87,y,title,34,True,INK)
 if sub:s+=tx(64,y+37,sub,22,color=MUTED)
 return s
poster=header+sect(399,ROSE,'心理状态：两个独立筛查指标')+group('psychological-state',card,64,420)+tx(64,620,'两种量表不合计；筛查结果不等同临床诊断。',22,color=MUTED)+line(64,644,1016,644)
poster+=sect(691,ROSE,'学业影响：所选四项因素','过去12个月报告对学业产生负面影响的比例（%）')+group('academic-effects',b1,64,750)+tx(64,1062,'所选四项中，压力报告比例最高；并非全部因素排名。',22,color=MUTED)+line(64,1085,1016,1085)
poster+=sect(1131,TEAL,'校园支持感知','同意或非常同意各校园陈述的比例（%）')+group('campus-support',b2,64,1190)+line(64,1489,1016,1489)
poster+=sect(1536,TEAL,'心理健康服务使用')+group('service-use',service,64,1555)+tx(64,1712,'不同题意、不同时间口径；不能相减推算未满足的服务需求。',22,color=MUTED)
poster+=rect(0,1740,W,180,INK)+tx(64,1774,'数据边界',21,True,WHITE)+tx(64,1803,'群体汇总，不能代表所有女性；无个体交叉数据，不作因果推断。',20,color=WHITE)+tx(64,1832,'来源：ACHA-NCHA IIIb Spring 2024 Undergraduate Executive Summary',18,color=WHITE)+tx(64,1860,'报告印刷页 3、4、6、12  |  其他性别及题目未纳入  |  作者：待本人填写',18,color=WHITE)+tx(64,1890,'条形均为 0–100% 线性标尺；图符仅示意对话，并非计数。',18,color=WHITE)
save_svg(B/'P003-女性心理压力与社会支持-初稿V1.svg',1080,1920,poster)
export(B/'P003-女性心理压力与社会支持-初稿V1.svg',B/'P003-女性心理压力与社会支持-初稿V1.png',2160)
# Source verification: actual written SVG data marks against original CSV, data modules and assembly exactly match
ns={'s':'http://www.w3.org/2000/svg'}
rt=ET.parse(B/'P003-女性心理压力与社会支持-初稿V1.svg').getroot()
byid={e.get('id'):e for e in rt.iter() if e.get('id')}
assert len(byid)==len([e for e in rt.iter() if e.get('id')]),'duplicate id'
checks=[]
for id,r in data.items():
 g=byid[id]; labels=' '.join(''.join(t.itertext()) for t in g.findall('.//s:text',ns)); assert pv(id) in labels,(id,labels)
 v=val(id); m=byid.get('bar-'+id)
 if m is not None:
  actual=Decimal(m.get('width')); expected=v*Decimal('540')/Decimal('100'); assert actual==expected
  typ='横条+标数'; act=f'{actual:.2f}'; exp=f'{expected:.2f}'
 else:typ='直标';act=exp='不适用'
 checks.append([id,r['indicator_name'],str(v),'%',typ,act,exp,pv(id),'通过（程序核对）'])
with (A/'资产数值核验明细.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['record_id','指标','原报告值','单位','编码类型','实际bar宽px','预期bar宽px','图面直标','程序核对']);w.writerows(checks)
# contrast ratio for palette; report role-based

def luminance(h):
 x=[int(h[i:i+2],16)/255 for i in (1,3,5)]; x=[t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4 for t in x]; return .2126*x[0]+.7152*x[1]+.0722*x[2]
def ratio(a,b):
 x,y=sorted([luminance(a),luminance(b)]); return (y+.05)/(x+.05)
print('contrast',[(a,b,round(ratio(a,b),2)) for a,b in [(INK,BG),(MUTED,BG),(ROSE,WHITE),(TEAL,LIGHT_TEAL),(ROSE,BG),(TEAL,BG),(WHITE,INK)]])
from PIL import Image
im=Image.open(B/'P003-女性心理压力与社会支持-初稿V1.png'); assert im.size==(2160,3840)
# Make a grayscale inspection proof (technical color-blind/conversion diagnostic, not an edit to an image supplied by user).
im.convert('L').resize((1080,1920),Image.Resampling.LANCZOS).save(B/'初稿V1-灰度检查图.png')
print('PNG',im.size,'verified',len(checks),'data values')
