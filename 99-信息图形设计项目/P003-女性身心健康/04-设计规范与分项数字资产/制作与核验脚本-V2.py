from pathlib import Path
import csv, math, subprocess, shutil
from decimal import Decimal
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
root=Path(__file__).resolve().parent.parent; base=root.parent
D=root/'02-数据集与逻辑定稿'; A=root/'04-设计规范与分项数字资产'; B=root/'05-装配初稿与12极轮盘终测'; dt=A/'数据轨资产'/'V2'; at=A/'画风轨资产'/'V2'; dt.mkdir(exist_ok=True); at.mkdir(exist_ok=True)
with (D/'基础数据集.csv').open(encoding='utf-8-sig') as f: data={r['record_id']:r for r in csv.DictReader(f)}
BG='#F6F3EE'; INK='#202D35'; ROSE='#A14B58'; TEAL='#18736D'; TRACK='#D8E0DF'; WHITE='#FFFFFF'; MUTE='#475B60'; LR='#F2E5E4'; LT='#E2EEEA'; LINE='#C3CCC8'; GOLD='#D5A96F'; SKIN1='#D89B81'; SKIN2='#AE705A'; DARK='#2F3C44'; CJK='Noto Sans CJK SC'; NUM='DejaVu Sans Mono'
def text(x,y,t,s=20,b=False,c=INK,anchor='start',mono=False):return f'<text x="{x}" y="{y}" font-family="{NUM if mono else CJK}" font-size="{s}" font-weight="{700 if b else 400}" text-anchor="{anchor}" fill="{c}">{escape(t)}</text>'
def rect(x,y,w,h,c,rx=0,attrs=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{rx}" {attrs}/>'
def circle(x,y,r,c,attrs=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {attrs}/>'
def path(d,c,stroke='none',sw=1):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def line(x1,y1,x2,y2,c=LINE,sw=1.5):return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
def grp(id,s,x=0,y=0):return f'<g id="{id}" transform="translate({x} {y})">{s}</g>'
def svg(w,h,s,title):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title>{s}</svg>'
def save(p,w,h,s):p.write_text(svg(w,h,s,p.stem),encoding='utf-8'); ET.parse(p)
def export(src,dst,width):subprocess.run(['inkscape',str(src),'--export-type=png',f'--export-filename={dst}',f'--export-width={width}'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def v(i):return Decimal(data[i]['value'])
def pct(i):return f'{v(i):.1f}%'
# Original illustrated scene: two women facing in conversation. Flat shapes, neutral expressions, nonquantitative imagery.
illustration=path('M7 148 C4 78 53 23 119 17 C194 5 275 42 308 112 C338 174 297 241 229 246 L67 246 C26 246 8 213 7 148 Z',LT)
# soft bands behind figures
illustration+=path('M30 156 C65 98 112 62 174 53 C233 46 277 67 304 116 L304 145 C260 98 223 91 180 99 C115 110 75 146 53 188 Z',WHITE)
# conversation speech bubbles
illustration+=path('M94 19 H160 Q173 19 173 32 V55 Q173 68 160 68 H143 L129 83 V68 H94 Q81 68 81 55 V32 Q81 19 94 19 Z',ROSE)+line(97,40,153,40,WHITE,3)+line(97,51,139,51,WHITE,3)
illustration+=path('M203 37 H255 Q268 37 268 50 V72 Q268 85 255 85 H241 V96 L229 85 H203 Q190 85 190 72 V50 Q190 37 203 37 Z',TEAL)+line(204,55,252,55,WHITE,3)+line(204,67,240,67,WHITE,3)
# left seated body, neck, facial silhouette, hair
illustration+=path('M16 246 L22 202 Q30 175 66 166 L102 159 Q132 164 146 187 L173 246 Z',ROSE)+path('M74 158 L77 133 L98 130 L109 164 Q94 181 74 158 Z',SKIN1)
illustration+=path('M57 83 Q71 65 93 75 Q117 81 121 104 L121 114 L132 123 Q134 129 122 130 L118 144 Q111 155 93 151 L75 143 Q56 133 53 112 Z',SKIN1)
illustration+=path('M50 123 Q40 109 43 88 Q48 66 68 59 Q100 47 119 70 Q134 87 121 109 Q112 100 107 86 Q84 109 66 113 L65 144 Q46 144 42 164 Q23 153 36 135 Z',DARK)
illustration+=circle(112,118,2.3,INK)+path('M117 138 Q123 137 125 134','none',INK,1.6)
# right facing left seated brown-skinned figure in teal
illustration+=path('M164 246 L183 199 Q196 168 232 162 L260 165 Q292 172 309 199 L330 246 Z',TEAL)+path('M227 166 L229 141 L253 139 L260 169 Q244 185 227 166 Z',SKIN2)
illustration+=path('M260 81 Q238 64 219 82 Q205 92 205 111 L196 121 Q193 126 207 130 L210 142 Q217 153 235 151 L254 143 Q267 136 272 117 Z',SKIN2)
illustration+=path('M206 101 Q200 75 218 64 Q244 46 264 65 Q284 79 280 105 Q275 123 280 142 Q265 150 252 138 L252 97 Q229 104 216 87 Z',DARK)+circle(210,118,2.3,INK)+path('M204 137 Q209 140 214 138','none',INK,1.5)
# arm gestures, no touch imposed; palm open
illustration+=path('M128 190 Q153 199 168 214 L178 201 L188 190 Q196 182 202 186 Q205 190 198 195 L191 202 Q207 197 212 201 Q215 205 207 210 L190 219 Q179 237 165 232 L125 217 Z',SKIN1)+path('M113 180 Q134 181 148 198 L163 211 L146 231 L112 216 Q100 205 113 180 Z',ROSE)
illustration+=path('M225 193 Q207 202 194 218 L184 216 L175 208 Q167 202 163 207 Q161 211 168 217 L176 223 Q160 219 156 224 Q154 228 163 231 L183 238 Q192 239 201 231 L236 211 Z',SKIN2)+path('M228 181 Q242 184 245 199 Q245 208 231 220 L205 236 L188 216 L209 193 Q220 182 228 181 Z',TEAL)
# bottom edge to close bodies, fine textile seams
illustration+=path('M43 210 Q51 219 54 246','none','#773946',2.3)+path('M285 210 Q280 227 279 246','none','#105650',2.3)
save(at/'双人交流-原创主题插画.svg',340,252,illustration);export(at/'双人交流-原创主题插画.svg',at/'双人交流-原创主题插画.png',680)
# two rings with same circumference, exact dash lengths and labels. Distinct measures, not parts of same whole.
checks=[];screen=''
for id,x,lab1,lab2,sub in [('MH01',0,'严重心理困扰','筛查','K6 量表 13–24分'),('MH02',492,'孤独感','筛查阳性','ULS3 量表 6–9分')]:
 radius=58; length=2*math.pi*radius; share=float(v(id))/100; colored=length*share
 o=rect(0,0,460,184,WHITE,18)+circle(90,93,radius,'none',f'stroke="{TRACK}" stroke-width="16"')+circle(90,93,radius,'none',f'id="ring-{id}" stroke="{ROSE}" stroke-width="16" stroke-dasharray="{colored:.9f} {length-colored:.9f}" stroke-linecap="butt" transform="rotate(-90 90 93)"')+text(90,105,pct(id),30,True,ROSE,'middle',True)+text(174,59,lab1,28,True)+text(174,94,lab2,27,True)+text(174,135,sub,20,c=MUTE)
 screen+=grp(id,o,x);checks.append([id,pct(id),'圆环弧长占周长','',100*colored/length])
save(dt/'01-心理状态独立比例圆环.svg',952,184,screen)
# lollipop chart exact 0–100 axis; positions are encoding, same dot size, no pseudo area.
def axis(xs,w,y=30,h=227):
 o=line(xs,y,xs+w,y,LINE,1.5)
 for t in [0,25,50,75,100]:
  x=xs+w*t/100;o+=line(x,y,x,y+h,LINE,0.8)+text(x,y-9,str(t)+'%' if t==100 else str(t),18,c=MUTE,anchor='middle',mono=True)
 return o
xs=278; scale=540
academic=axis(xs,scale,32,235)
for j,id in enumerate(['AC01','AC02','AC03','AC04']):
 y=65+j*64; x=Decimal(xs)+v(id)*Decimal(scale)/100
 body=text(0,y+9,data[id]['indicator_name'],25,b=id=='AC01')+line(xs,y,float(x),y,ROSE,3)+circle(f'{x:.2f}',y,10,ROSE,f'id="dot-{id}"')+text(952,y+9,pct(id),27,True,ROSE,'end',True)
 academic+=grp(id,body);checks.append([id,pct(id),'横向点位置',str(x),float(v(id))])
save(dt/'02-学业负面影响点图.svg',952,286,academic)
# campus support bar chart compact with neutral track at constant width; no global cross-category comparison
support=axis(xs,scale,32,234)
for j,id in enumerate(['SC01','SC02','SC03','SC04']):
 y=53+j*58; w=v(id)*Decimal(scale)/100
 n={'SC02':'可公开讨论健康与福祉'}.get(id,data[id]['indicator_name'])
 body=text(0,y+24,n,24)+rect(xs,y+4,scale,25,TRACK,2)+rect(xs,y+4,f'{w:.2f}',25,TEAL,2,f'id="bar-{id}"')+text(952,y+24,pct(id),27,True,TEAL,'end',True)
 support+=grp(id,body);checks.append([id,pct(id),'条形宽度',str(w),float(v(id))])
save(dt/'03-校园支持感知横条.svg',952,272,support)
# service single measure: large label and exact direct read, distinct instrument and date.
service=rect(0,0,952,132,TEAL,16)+text(27,44,'心理健康服务使用',30,True,WHITE)+text(27,78,'过去12个月曾接受心理或精神健康服务',21,c=WHITE)+text(27,108,'服务使用不等于需求得到满足',19,c=WHITE)+text(925,94,pct('SV01'),76,True,WHITE,'end',True)
service=grp('SV01',service);checks.append(['SV01',pct('SV01'),'直标','',float(v('SV01'))]);save(dt/'04-心理健康服务使用.svg',952,132,service)
# refreshed style sample, content-free shape and color only
style=rect(0,0,780,430,BG)+rect(35,35,710,360,WHITE,20)+path('M65 255 Q110 125 209 96 Q330 63 373 163 Q408 252 319 328 Q226 397 112 333 Z',LT)+circle(185,195,71,LR)+path('M79 276 Q162 197 226 244 Q284 287 328 186 L365 260 Q307 345 225 303 Q162 259 110 335 Z',ROSE)+circle(298,150,49,GOLD)+rect(405,78,290,16,INK,3)+rect(405,115,195,9,MUTE,3)+rect(405,143,230,9,TRACK,3)+rect(405,186,64,60,ROSE,8)+rect(481,186,64,60,TEAL,8)+rect(557,186,64,60,GOLD,8)+rect(405,283,285,4,LINE,2)+rect(405,312,200,20,INK,4)
save(A/'风格试片-V2.svg',780,430,style);export(A/'风格试片-V2.svg',A/'风格试片-V2.png',1560)
for q in dt.glob('*.svg'):export(q,q.with_suffix('.png'),1904)
# Assembly follows approved modules; more expressive hero and rhythm, unit/labels/footnotes preserved.
poster=rect(0,0,1080,1920,BG)+rect(0,0,1080,325,INK)+rect(60,53,54,7,ROSE,3)+rect(119,53,54,7,'#73B8A8',3)+text(60,98,'高校女性心理健康观察',27,True,'#E2EEEA')+text(60,174,'压力与支持',71,True,WHITE)+text(60,219,'看见心理困扰与校园支持感知',30,True,'#F2E5E4')+text(60,263,'ACHA 2024 春季本科参考组 · 顺性别女性类别',21,c=WHITE)+text(60,293,'类别总体 n=51,844；各题有效分母未单列',20,c=WHITE)+grp('hero-illustration',illustration,688,44)
# header icon area overlaps text? title and subtitle widths <620; long sample width ~530. Fine.
def sec(y,col,t,sub=None):
 out=rect(64,y-27,8,31,col,3)+text(89,y,t,34,True)
 if sub:out+=text(64,y+35,sub,21,c=MUTE)
 return out
poster+=sec(382,ROSE,'心理状态｜两种独立筛查')+grp('mental-health',screen,64,407)+text(64,623,'两种量表分别报告，不合计；筛查结果不等于临床诊断。',22,c=MUTE)+line(64,646,1016,646,LINE)
poster+=sec(692,ROSE,'学业负面影响｜所选四项','过去12个月报告对学业产生负面影响的比例（%）')+grp('academic',academic,64,747)+rect(64,1051,952,44,LR,9)+text(80,1081,'所选四项中，压力报告比例最高；非全部因素排名。',21,True,INK)
poster+=sec(1150,TEAL,'校园支持感知','同意或非常同意各校园陈述的比例（%）')+grp('support',support,64,1201)+text(64,1501,'四项陈述各自独立，不合并为支持指数。',21,c=MUTE)+line(64,1525,1016,1525)
poster+=grp('service',service,64,1550)+text(64,1714,'支持感知与服务使用题意、时间窗口不同，不能相减推算未满足需求。',20,c=MUTE)
poster+=rect(0,1742,1080,178,INK)+text(64,1778,'数据边界',23,True,WHITE)+text(64,1810,'汇总数据，不能代表所有女性；没有个体交叉数据，不作因果推断。',19,c=WHITE)+text(64,1840,'来源：ACHA-NCHA IIIb Spring 2024 Undergraduate Executive Summary',18,c=WHITE)+text(64,1870,'印刷页3、4、6、12｜未纳入其他性别及题目｜作者：待本人填写',18,c=WHITE)+text(64,1898,'图形按0–100%编码；插画非定量，不描绘任何受访者本人。',18,c=WHITE)
name='P003-女性心理压力与社会支持-修改稿V2'; out=B/(name+'.svg');save(out,1080,1920,poster);export(out,B/(name+'.png'),2160)
# actual SVG verification from assembled final, strict numerical values with exact geometric readback.
rt=ET.parse(out).getroot(); ns={'s':'http://www.w3.org/2000/svg'}; idlist=[e.get('id') for e in rt.iter() if e.get('id')];assert len(idlist)==len(set(idlist)); ids={e.get('id'):e for e in rt.iter() if e.get('id')}; qc=[]
for id in data:
 g=ids[id]; tt=' '.join(''.join(t.itertext()) for t in g.findall('.//s:text',ns));assert pct(id) in tt,(id,tt)
 if id.startswith('MH'):
  ring=ids['ring-'+id]; xx,yy=map(float,ring.get('stroke-dasharray').split()); geom=100*xx/(xx+yy); typ='圆环弧长占周长'; assert abs(geom-float(v(id)))<1e-7
 elif id.startswith('AC'):
  geom=(Decimal(ids['dot-'+id].get('cx'))-Decimal(xs))/Decimal(scale)*100; typ='横向点位置'; assert geom==v(id)
 elif id.startswith('SC'):
  geom=Decimal(ids['bar-'+id].get('width'))/Decimal(scale)*100;typ='条形宽度';assert geom==v(id)
 else: geom=v(id);typ='直标'
 qc.append([id,data[id]['indicator_name'],str(v(id)),pct(id),typ,f'{float(geom):.9f}','通过（程序）'])
with (A/'资产数值核验明细-V2.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['record_id','指标','源值（%）','图面标数','编码方式','SVG反算百分比','结果']);w.writerows(qc)
from PIL import Image
im=Image.open(B/(name+'.png'));assert im.size==(2160,3840);im.convert('L').resize((1080,1920),Image.Resampling.LANCZOS).save(B/'修改稿V2-灰度检查图.png')
print('Verified',len(qc),'values, 2 ring, 4 lollipop, 4 bars, 1 direct number; image',im.size)
