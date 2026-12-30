from pathlib import Path
from xml.sax.saxutils import escape
from xml.etree import ElementTree as ET
import csv, math, subprocess
from decimal import Decimal
from PIL import Image
out=Path(__file__).resolve().parent
with (out/'基础数据集.csv').open(encoding='utf-8-sig') as f: data={r['record_id']:r for r in csv.DictReader(f)}
W,H=1440,1920
BG='#FAF9F4'; INK='#183655'; NAVY='#173B64'; BLUE='#247FA8'; AQUA='#32B4C4'; PALE='#DDEFF0'; LT='#E7F3F4'; ORANGE='#E69A50'; AMBER='#B85F22'; SAND='#F8E7D2'; GREY='#526A79'; GRID='#E5E8E6'; WHITE='#FFFFFF'; BLACK='#203048'; SKIN='#E8AE8C'; SKIN2='#BE8064'; FONT='Noto Sans CJK SC'; NUM='DejaVu Sans Mono'
def t(x,y,s,size=22,b=False,c=INK,a='start',mono=False):return f'<text x="{x}" y="{y}" font-family="{NUM if mono else FONT}" font-size="{size}" font-weight="{900 if b else 400}" text-anchor="{a}" fill="{c}">{escape(s)}</text>'
def r(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def ci(x,y,rad,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}" {extra}/>'
def el(x,y,rx,ry,c,extra=''):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def p(d,c,stroke='none',sw=1,extra=''):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def l(x,y,X,Y,c=GRID,sw=1,extra=''):return f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'
def g(id,s,x=0,y=0):return f'<g id="{id}" transform="translate({x} {y})">{s}</g>'
def svg(w,h,s,name):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(name)}</title>{s}</svg>'
def save(path,w,h,s,name):path.write_text(svg(w,h,s,name),encoding='utf-8'); ET.parse(path)
def exp(src,dst,width):subprocess.run(['inkscape',str(src),'--export-type=png',f'--export-filename={dst}',f'--export-width={width}'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def v(id):return Decimal(data[id]['value'])
def pct(id):return f'{v(id):.1f}%'
def head(x,y,n,s,w):
 return r(x,y-30,40,38,NAVY,5)+t(x+20,y-3,n,19,True,WHITE,'middle',True)+t(x+52,y,s,30,True)+l(x,y+18,x+w,y+18,NAVY,1.8)
def para(x,y,lines,size=19,step=31,c=GREY):
 return ''.join(t(x,y+i*step,s,size,c=c) for i,s in enumerate(lines))
# House style icon glyphs
def icon(kind,x,y,scale=1,stroke=INK):
 q=''
 if kind=='book':
  q=p('M3 5 Q15 2 24 9 Q33 2 45 5 V37 Q34 34 24 41 Q14 34 3 37 Z','none',stroke,2.6)+l(24,9,24,40,stroke,2.3)+l(9,14,19,17,stroke,2)+l(29,17,39,14,stroke,2)
 elif kind=='chat':
  q=p('M5 5 H41 Q46 5 46 12 V30 Q46 36 39 36 H19 L8 44 V36 H5 Q0 36 0 30 V12 Q0 5 5 5 Z','none',stroke,2.8)+ci(13,21,2.8,stroke)+ci(23,21,2.8,stroke)+ci(33,21,2.8,stroke)
 elif kind=='heart':
  q=p('M24 41 Q2 26 3 16 Q4 5 15 5 Q22 5 24 13 Q30 3 39 6 Q51 12 43 25 Z','none',stroke,3)
 elif kind=='clock':
  q=ci(24,24,20,'none',f'stroke="{stroke}" stroke-width="2.8"')+p('M24 11 V24 L34 30','none',stroke,3)
 elif kind=='person':
  q=ci(24,13,8,'none',f'stroke="{stroke}" stroke-width="3"')+p('M6 44 V39 Q8 24 24 24 Q40 24 42 39 V44','none',stroke,3)
 return f'<g transform="translate({x} {y}) scale({scale})">{q}</g>'
# Original center scene: two students in a campus shared study space. Vector shapes; no stats.
scene=''
# soft rectangular arch, ornamental dotted motion and study-space window
scene+=p('M28 264 Q32 115 132 63 Q237 4 347 47 Q479 91 495 241 L495 560 Q478 673 268 694 Q82 681 28 574 Z',NAVY)
scene+=p('M60 247 Q91 98 252 83 Q409 91 463 247 L463 494 L60 494 Z','#255781')
scene+=p('M99 273 Q100 144 218 119 H300 Q421 136 421 277 V420 H99 Z','#B9DFE5')
scene+=p('M115 336 Q180 264 244 313 Q297 226 405 307 V420 H115 Z','#75C6D3')
scene+=p('M113 378 Q202 317 278 363 Q338 332 405 361 V420 H113 Z','#459AB8')
scene+=ci(328,193,34,'#F8D4A8')+l(260,120,260,420,NAVY,7)+l(99,277,421,277,NAVY,7)
# subtle bookcase
scene+=r(55,419,112,90,'#1B456E',4)+r(60,469,100,5,'#83BFCB')
for j,(w,h,col) in enumerate([(12,39,ORANGE),(10,30,'#91D2DB'),(14,45,'#FBE3BC'),(15,34,AQUA)]):scene+=r(65+j*19,465-h,w,h,col,2)
# orange floor / chairs / shadows 
scene+=p('M28 519 Q154 489 252 501 Q397 497 495 521 L495 566 Q481 674 265 695 Q84 682 28 574 Z',ORANGE)
scene+=el(256,650,194,19,'#C9783E')+el(95,630,54,10,'#C9783E')+el(430,637,44,10,'#C9783E')
# seats/legs 
scene+=p('M64 397 Q49 400 48 422 L52 542 Q56 565 81 565 H170 V538 H91 L83 429 Q79 397 64 397 Z','#F6C27F')
scene+=p('M69 558 L64 630 M142 562 L151 632','none',INK,6)
scene+=p('M452 408 Q476 410 476 438 V547 Q474 569 454 569 H371 V542 H444 L450 431 Z','#78C8D3')
scene+=p('M458 567 L467 635 M385 567 L376 635','none',INK,6)
# hair behind left character, ponytail
scene+=p('M148 294 Q91 292 100 361 Q73 380 91 411 Q108 416 122 386 Q151 352 148 294 Z',BLACK)
# left trousers and shoes
scene+=p('M110 505 Q125 480 171 493 L199 530 Q213 561 193 575 L179 602 L156 633 H126 L134 610 L156 554 L93 550 Q73 536 86 511 Z','#27577B')
scene+=p('M127 628 Q120 635 116 642 H162 Q168 635 156 628 Z',WHITE)
scene+=p('M175 581 L207 616 L196 631 L159 610 Z','#234667')+p('M194 625 Q201 625 215 632 Q219 639 210 641 H184 L181 635 Z',WHITE)
# left torso clothing 
scene+=p('M111 398 Q125 374 153 374 Q183 375 192 408 L195 502 Q170 520 106 507 L92 456 Z','#F5DFC2')
scene+=p('M131 377 L135 349 L160 346 L172 377 Q152 399 131 377 Z',SKIN)
scene+=p('M117 303 Q135 287 160 300 Q182 307 180 331 L180 338 L190 346 Q192 351 181 354 L178 369 Q171 381 153 376 Q128 367 120 345 Z',SKIN)
scene+=p('M115 342 Q94 308 119 284 Q138 268 162 277 Q190 281 191 309 Q186 320 176 324 Q171 312 168 303 Q155 318 137 323 L128 344 Q123 356 116 350 Z',BLACK)
scene+=ci(174,339,2.6,BLACK)+p('M176 359 Q180 360 183 357','none','#9D5C48',1.8)
# right trousers and body
scene+=p('M341 499 Q369 486 408 507 L438 542 Q455 563 433 584 L410 626 H381 L389 600 L398 557 L343 556 Q314 543 327 520 Z','#1A4264')
scene+=p('M382 622 H411 L428 638 H375 Q369 634 382 622 Z','#EBF1F1')+p('M429 566 Q445 584 440 608 L451 625 L430 636 L413 607 L412 580 Z','#2C5E82')+p('M430 631 L450 622 Q465 631 462 638 H425 Z','#EBF1F1')
scene+=p('M337 403 Q350 376 383 374 Q416 373 434 410 L447 493 Q415 518 338 506 Q322 473 325 444 Z',AQUA)
scene+=p('M361 376 L361 348 L392 347 L401 378 Q382 399 361 376 Z',SKIN2)
scene+=p('M394 298 Q371 286 349 305 Q339 315 340 336 L330 345 Q327 351 340 354 L344 367 Q353 380 374 375 L396 361 Q409 346 410 325 Z',SKIN2)
scene+=p('M340 325 Q333 292 358 281 Q385 266 409 287 Q432 302 423 338 Q420 360 428 381 Q412 387 398 372 L400 319 Q375 320 360 298 Q354 315 340 325 Z',BLACK)
scene+=ci(344,340,2.5,BLACK)+p('M338 359 Q343 362 349 359','none','#77473C',1.8)
# shared table in foreground
scene+=p('M166 477 H355 L371 490 H151 Z','#FCE5BC')+r(153,490,216,14,'#D18A4B',3)+p('M171 504 L160 635 M349 504 L360 635','none','#683F38',7)
# left gesture toward notebook, right hand open
scene+=p('M123 408 Q105 418 112 450 L134 466 Q143 475 159 473 L210 461 L206 448 L159 451 L151 418 Z','#F6DFC0')+p('M203 448 L224 437 Q233 434 235 441 L227 445 L238 445 Q251 445 247 452 L223 462 L207 462 Z',SKIN)
scene+=p('M405 413 Q421 416 420 438 Q419 462 399 471 L352 458 L355 445 L390 448 Z',AQUA)+p('M357 445 L339 430 Q331 425 327 430 Q325 435 337 443 L312 441 Q302 442 309 449 L341 461 L354 458 Z',SKIN2)
# laptop, notebook, cup
scene+=p('M174 465 L158 426 H218 L235 465 Z','#599ABD')+p('M170 465 H235 L251 476 H184 Z','#D4E7E9')+ci(194,446,6,WHITE)
scene+=p('M266 463 Q286 453 302 461 Q320 452 339 463 L324 478 Q303 470 286 478 Z',WHITE)+l(302,461,286,478,'#95BCC6',1.5)
scene+=r(251,455,17,19,NAVY,3)+p('M268 458 Q280 456 278 466 Q277 472 268 468','none',NAVY,3)
# expressive non-data bubbles and orbit details
scene+=p('M51 121 H159 Q179 121 179 141 V184 Q179 202 159 202 H117 L92 221 L93 202 H51 Q31 202 31 182 V141 Q31 121 51 121 Z',WHITE)
scene+=icon('book',43,135,.78,BLUE)+l(91,147,152,147,AQUA,5)+l(91,164,144,164,AQUA,4)+l(91,181,130,181,'#99C6CE',4)
scene+=p('M353 71 H458 Q476 71 476 90 V139 Q476 157 458 157 H420 L408 174 L403 157 H353 Q335 157 335 139 V90 Q335 71 353 71 Z',SAND)
scene+=icon('chat',348,88,.78,NAVY)+icon('heart',399,90,.75,AMBER)
scene+=ci(204,235,6,'#E1ABB0')+ci(222,217,4,WHITE)+p('M453 209 V235 M440 222 H466','none',WHITE,2.6)+p('M59 290 V310 M49 300 H69','none','#DFBA86',2.6)
# potted plant left foreground, decorated books right
scene+=p('M44 577 Q28 534 49 508 Q65 548 63 579 Q62 537 93 529 Q91 558 75 582 Q83 548 108 542 Q101 567 78 587 Z','#4C9B9C')+p('M50 569 H89 L83 613 H56 Z','#F2E8D4')+r(46,566,47,10,'#E7B77A',3)
scene+=r(403,572,58,13,'#E9F1E8',2)+r(396,585,65,11,NAVY,2)+r(410,596,65,9,'#79C3D2',2)
# no use of numerical marks in illustration
save(out/'V3-校园交流原创插画.svg',520,700,scene,'高校校园学习与交流示意')
exp(out/'V3-校园交流原创插画.svg',out/'V3-校园交流原创插画.png',1040)
# Poster background, fine warm grid (every 32) and registration marks
s=r(0,0,W,H,BG)
for x in range(16,W,32):s+=l(x,0,x,H,GRID,.7)
for y in range(16,H,32):s+=l(0,y,W,y,GRID,.7)
s+=r(48,44,1344,8,NAVY)+r(48,44,166,8,ORANGE)
s+=t(50,96,'高校女性心理健康观察  /  2024 SPRING',23,True,BLUE)
s+=t(42,205,'压力与支持',108,True,NAVY)
s+=r(633,119,7,88,ORANGE,2)+para(656,154,['看见心理困扰','理解校园支持'],31,43,INK)
# sample micro panel
s+=r(1000,70,392,157,LT,12)+t(1021,103,'调查范围',22,True,BLUE)+t(1021,152,'51,844',45,True,NAVY,mono=True)+para(1021,181,['顺性别女性类别总体人数','各题有效分母未单列'],17,25,GREY)
s+=t(50,249,'ACHA-NCHA IIIb 2024 春季本科参考组  ·  四组独立指标',21,c=GREY)+l(48,270,1392,270,NAVY,2)
# subtle column separators
s+=l(429,292,429,1556,'#B6C9CC',1.2)+l(994,292,994,1556,'#B6C9CC',1.2)
# mental state module
s+=head(48,330,'01','心理状态',365)+t(48,379,'分别观察两种筛查指标',21,c=GREY)
checks=[]
for i,(key,label,sub,col) in enumerate([('MH01','严重心理困扰','K6 量表 13–24分',ORANGE),('MH02','孤独感筛查阳性','ULS3 量表 6–9分',BLUE)]):
 cy=489+i*198;cx=132; rad=67;circ=2*math.pi*rad;frac=float(v(key))/100;seg=circ*frac
 z=ci(cx,cy,rad,'none',f'stroke="#DAE6E6" stroke-width="17"')+ci(cx,cy,rad,'none',f'id="ring-{key}" stroke="{col}" stroke-width="17" stroke-dasharray="{seg:.9f} {circ-seg:.9f}" transform="rotate(-90 {cx} {cy})"')+t(cx,cy+12,pct(key),30,True,NAVY,'middle',True)
 if i==0:z+=t(222,cy-15,'严重心理困扰',23,True)+t(222,cy+18,'筛查',23,True)
 else:z+=t(222,cy-15,'孤独感',23,True)+t(222,cy+18,'筛查阳性',23,True)
 z+=t(222,cy+48,sub,17,c=GREY)
 s+=g(key,z)
 checks.append((key,'圆环弧长',float(v(key))))
s+=para(48,793,['两个量表独立报告，不合计；','筛查结果不等于临床诊断。'],19,30,GREY)
# Academic
s+=head(48,898,'02','学业负面影响',365)+para(48,947,['过去12个月报告对学业产生','负面影响的比例（所选四项）'],19,29,GREY)
x0=48;scale=355
s+=l(x0,1018,x0+scale,1018,'#9BB6BE',1)
for tick in [0,50,100]:s+=t(x0+scale*tick/100,1007,str(tick)+'%' if tick==100 else str(tick),15,c=GREY,a='middle' if tick==50 else ('start' if tick==0 else 'end'),mono=True)
for i,key in enumerate(['AC01','AC02','AC03','AC04']):
 y=1059+i*109; width=float(v(key))*scale/100
 z=t(x0,y,data[key]['indicator_name'],25,True)+t(x0+scale,y,pct(key),24,True,AMBER,'end',True)+r(x0,y+20,scale,17,'#DDE7E6',6)+r(x0,y+20,width,17,ORANGE,6,f'id="bar-{key}"')
 s+=g(key,z);checks.append((key,'横条宽度',float(v(key))))
s+=r(48,1478,365,78,SAND,9)+para(65,1507,['所选四项中，压力比例最高。','不等于全部学业因素的排名。'],17,27,INK)
# Middle feature
s+=t(452,331,'压力与支持的校园日常',30,True)+l(452,348,972,348,NAVY,1.8)+g('campus-scene',scene,452,365)
s+=t(712,1089,'原创场景示意：学习、沟通与倾听',19,True,GREY,'middle')
# Three explanatory visual reading anchors (not causal relationship)
s+=r(452,1121,520,435,WHITE,14,'stroke="#C7DCE0" stroke-width="1.4"')+t(475,1164,'不同指标，分别阅读',28,True)+t(475,1195,'心理筛查、感知和实际使用并非同一概念。',18,c=GREY)
for y,kind,h,lines,col in [(1240,'person','心理筛查',['表明量表达到某一阈值，','不能当作疾病诊断。'],BLUE),(1342,'chat','支持感知',['反映受访者对校园陈述的认可，','不是社会支持总分。'],AQUA),(1444,'heart','服务使用',['反映过去一年实际自报使用，','不能推算未满足的需求。'],ORANGE)]:
 s+=ci(510,y+6,29,PALE if col!=ORANGE else SAND)+icon(kind,490,y-14,.83,NAVY)+t(551,y-6,h,22,True)+para(551,y+25,lines,18,26,GREY)
# Right campus support
s+=head(1015,330,'03','校园支持感知',377)+para(1015,379,['同意或非常同意各校园陈述','的受访者比例'],19,29,GREY)
sx=1015; sw=377
s+=l(sx,449,sx+sw,449,'#9BB6BE',1)
for tick in [0,50,100]:s+=t(sx+sw*tick/100,438,str(tick)+'%' if tick==100 else str(tick),15,c=GREY,a='middle' if tick==50 else ('start' if tick==0 else 'end'),mono=True)
for i,key in enumerate(['SC01','SC02','SC03','SC04']):
 y=494+i*109; lab=data[key]['indicator_name']; wid=float(v(key))*sw/100
 z=t(sx,y,lab,22,True)+t(sx+sw,y+32,pct(key),25,True,BLUE,'end',True)+r(sx,y+45,sw,17,'#DDE7E6',6)+r(sx,y+45,wid,17,BLUE,6,f'id="bar-{key}"')
 s+=g(key,z);checks.append((key,'横条宽度',float(v(key))))
s+=para(1015,927,['四项陈述各自独立。','不合并为支持指数。'],19,29,GREY)
# right service feature, standalone measure 
s+=head(1015,1025,'04','心理健康服务',377)
z=r(1015,1073,377,280,NAVY,14)+t(1037,1112,'过去12个月曾接受',21,True,WHITE)+t(1037,1144,'心理或精神健康服务',21,True,WHITE)+t(1036,1231,pct('SV01'),68,True,WHITE,mono=True)
z+=r(1037,1254,333,13,'#416588',5)+r(1037,1254,float(v('SV01'))*333/100,13,AQUA,5,'id="bar-SV01"')+t(1037,1308,'服务使用 ≠ 需求得到满足',18,True,'#C7E9EC')
s+=g('SV01',z);checks.append(('SV01','线性比例标尺',float(v('SV01'))))
s+=para(1015,1403,['题意、时间窗口不同，','不能将服务使用比例与其他','指标相减以估计未满足需求。'],20,33,GREY)
# footer: three editorial columns, exact source and credits
s+=r(48,1590,1344,270,NAVY,12)+t(73,1636,'数据边界',28,True,WHITE)+l(73,1654,1364,1654,'#7EA8B9',1)
for x,kind,title,lines in [(80,'person','对象有限',['仅本调查的顺性别女性类别，','不能代表所有女性或中国女性。']),(527,'book','统计口径有限',['汇总指标，无个体交叉数据；','不同问题不求和，不作因果推断。']),(978,'clock','时间窗口有别',['筛查、认可度与过去12个月','的自报行为需各自理解。'])]:
 s+=icon(kind,x,1678,.86,'#B7E3E6')+t(x+53,1709,title,22,True,WHITE)+para(x,1754,lines,18,28,'#D7EEF0')
s+=l(74,1817,1364,1817,'#7EA8B9',1)+t(75,1845,'数据来源：ACHA-NCHA IIIb Spring 2024 Undergraduate Executive Summary（印刷页3、4、6、12）',17,c=WHITE)
s+=t(49,1896,'P003  信息图形设计  /  原创编辑式信息图',19,True,NAVY)+t(1392,1896,'作者：苏灵云  ·  学号：3230608226',19,c=GREY,a='end')
name='P003-女性心理压力与社会支持-设计升级V3'
save(out/(name+'.svg'),W,H,s,name)
exp(out/(name+'.svg'),out/(name+'.png'),2880)
# exact SVG geometry and values checked directly
rt=ET.parse(out/(name+'.svg')).getroot();ns={'s':'http://www.w3.org/2000/svg'}; ids={e.get('id'):e for e in rt.iter() if e.get('id')};assert len(ids)==len([e for e in rt.iter() if e.get('id')])
assert set(data)==set(x[0] for x in checks)
q=[]
for id,typ,val in checks:
 label=' '.join(''.join(e.itertext()) for e in ids[id].findall('.//s:text',ns));assert pct(id) in label,(id,label)
 if id.startswith('MH'):
  a,b=map(float,ids['ring-'+id].get('stroke-dasharray').split());calc=100*a/(a+b)
 else:calc=float(ids['bar-'+id].get('width'))/({'AC':scale,'SC':sw,'SV':333}[id[:2]])*100
 assert abs(calc-val)<1e-6,(id,calc,val)
 q.append([id,data[id]['indicator_name'],pct(id),typ,f'{calc:.6f}','通过'])
with (out/'V3-数值核验.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['ID','指标','数据值','视觉编码','SVG反算值（%）','校验']);w.writerows(q)
im=Image.open(out/(name+'.png'));assert im.size==(2880,3840); 
print('Validated',len(q), 'values',out)
