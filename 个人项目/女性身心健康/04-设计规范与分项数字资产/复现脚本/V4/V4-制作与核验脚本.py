from pathlib import Path
from xml.sax.saxutils import escape
from xml.etree import ElementTree as ET
import csv,math,subprocess,shutil,zipfile
from PIL import Image
out=Path(__file__).resolve().parent
v3=out/'V3-输入'
source=v3/'基础数据集.csv'
with source.open(encoding='utf-8-sig') as f: rd=csv.DictReader(f);fields=rd.fieldnames;rows=list(rd)
url='https://www.acha.org/wp-content/uploads/NCHA-IIIb_SPRING_2024_UNDERGRADUATE_REFERENCE_GROUP_EXECUTIVE_SUMMARY.pdf'
def add(id,dim,n,val,page,window,defn,group,unit='%'):
 rows.append(dict(zip(fields,[id,dim,n,str(val),unit,'Cis Women（顺性别女性本科受访者）','2024','Spring',str(page),window,defn,group,'79246','51844','',url+'#page='+str(page+2),'V4核阅原报告对应页；汇总转录'])))
for k,l,val in [('ST01','无压力',1.0),('ST02','轻度压力',17.9),('ST03','中度压力',52.5),('ST04','高度压力',28.5)]:add(k,'整体压力',l,val,14,'过去30天','自评总体压力等级；同题互斥类别，四舍五入合计99.9%','总体压力')
challenges=[('拖延',75.6,66.5),('外貌困扰',60.1,60.1),('经济问题',51.7,78.5),('学业问题',49.0,88.4),('家庭问题',40.4,67.4),('职业发展',36.5,73.6)]
for i,(name,rate,dist) in enumerate(challenges,1):
 add(f'CH{i:02d}','校园挑战',name,rate,13,'过去12个月','报告该问题或挑战的比例；多项可重叠','挑战发生')
 add(f'DS{i:02d}','挑战困扰',name,dist,13,'过去12个月','仅报告该项挑战的受访者中，感到中度或高度困扰的比例；分母因项目不同','条件困扰')
add('CH07','校园挑战','报告三项及以上挑战',78.1,13,'过去12个月','报告原表所列全部挑战中的三项或更多；不是所选四/六项的合计','挑战数量')
for id,n,val,win in [('SV02','曾接受心理咨询',41.9,'曾经'),('SV03','近一年接受心理咨询',26.2,'过去12个月'),('SV04','曾获心理健康相关处方',33.0,'曾经'),('SV05','近一年获心理健康相关处方',19.0,'过去12个月')]:
 add(id,'心理健康服务',n,val,4,win,'自报咨询或心理健康问题处方；近一年比例以样本为分母；可重叠','服务经历')
add('WB01','积极心理资源','心理福祉均分',45.23,13,'量表报告口径','Diener Flourishing Scale PWB，8–56分，得分越高代表福祉越高','福祉量表','分')
add('WB02','积极心理资源','心理韧性均分',5.93,13,'量表报告口径','CD-RISC2，0–8分，得分越高代表韧性越高','韧性量表','分')
data={r['record_id']:r for r in rows};assert len(data)==34
with (out/'基础数据集-V4.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def v(id):return float(data[id]['value'])
def fmt(id):return f'{v(id):.1f}%' if data[id]['unit']=='%' else f'{v(id):.2f}'
W,H=1600,2280;BG='#F9F8F3';INK='#173650';NAVY='#193C65';BLUE='#247FA6';TEAL='#138F9A';AQUA='#5EC1C9';PALE='#E2F1F0';ORANGE='#E69A50';AMBER='#A95321';SAND='#F9E8D3';GREY='#536C76';GRID='#E1E7E5';WHITE='#FFFFFF';FONT='Noto Sans CJK SC';NUM='DejaVu Sans Mono'
def t(x,y,s,size=22,b=False,c=INK,a='start',mono=False):return f'<text x="{x}" y="{y}" font-family="{NUM if mono else FONT}" font-size="{size}" font-weight="{900 if b else 400}" text-anchor="{a}" fill="{c}">{escape(str(s))}</text>'
def r(x,y,w,h,c,rx=0,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" {extra}/>'
def ci(x,y,rad,c,extra=''):return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}" {extra}/>'
def p(d,c,stroke='none',sw=1):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def l(x,y,X,Y,c=GRID,sw=1):return f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
def g(id,s,x=0,y=0,scale=1):return f'<g id="{id}" transform="translate({x} {y}) scale({scale})">{s}</g>'
def para(x,y,lines,size=19,step=29,c=GREY):return ''.join(t(x,y+i*step,s,size,c=c) for i,s in enumerate(lines))
def head(x,y,n,s,w):
 return r(x,y-29,41,38,NAVY,5)+t(x+20,y-2,n,19,True,WHITE,'middle',True)+t(x+53,y,s,30,True)+l(x,y+21,x+w,y+21,NAVY,1.6)
def axis(x,y,w):
 q=l(x,y,x+w,y,'#A8C2C7')
 for k in [0,50,100]:q+=t(x+w*k/100,y-10,str(k)+'%' if k==100 else str(k),15,c=GREY,a='start' if k==0 else 'end' if k==100 else 'middle',mono=True)
 return q
def svg(w,h,s,name):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(name)}</title>{s}</svg>'
def exp(a,b,w):subprocess.run(['inkscape',str(a),'--export-type=png',f'--export-filename={b}',f'--export-width={w}'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
check={}
def bar(id,x,y,w,h,color,track='#DAE6E4',extra=''):
 width=w*v(id)/100;check[id]=('bar',w)
 return r(x,y,w,h,track,min(5,h/2))+r(x,y,width,h,color,min(5,h/2),f'id="geo-{id}" {extra}')
def icon(kind,x,y,scale=1,c=NAVY):
 if kind=='book':q=p('M2 6 Q14 2 23 9 Q34 2 45 6 V35 Q34 32 23 39 Q14 32 2 35 Z','none',c,2.8)+l(23,9,23,39,c,2.6)+l(8,15,18,17,c,2)+l(29,17,39,15,c,2)
 elif kind=='heart':q=p('M23 40 Q1 24 3 14 Q5 5 14 5 Q21 5 23 12 Q30 2 39 6 Q50 11 43 24 Z','none',c,3)
 elif kind=='chat':q=p('M4 5 H42 Q47 5 47 11 V29 Q47 35 40 35 H20 L6 43 V35 H4 Q0 35 0 29 V11 Q0 5 4 5 Z','none',c,2.7)+ci(12,20,2.5,c)+ci(24,20,2.5,c)+ci(36,20,2.5,c)
 elif kind=='person':q=ci(23,12,8,'none',f'stroke="{c}" stroke-width="3"')+p('M5 42 V38 Q7 24 23 24 Q39 24 42 38 V42','none',c,3)
 else:q=ci(23,23,19,'none',f'stroke="{c}" stroke-width="3"')+p('M23 10 V23 L33 29','none',c,3)
 return f'<g transform="translate({x} {y}) scale({scale})">{q}</g>'
# Reuse original editable scene, enrich via small editorial callouts set outside it.
raw=(v3/'V3-校园交流原创插画.svg').read_text()
scene=raw.split('</title>',1)[1].rsplit('</svg>',1)[0]
shutil.copyfile(v3/'V3-校园交流原创插画.svg',out/'V4-校园交流原创插画.svg')
# Canvas
s=r(0,0,W,H,BG)
for x in range(16,W,32):s+=l(x,0,x,H,GRID,.65)
for y in range(16,H,32):s+=l(0,y,W,y,GRID,.65)
s+=r(42,38,1516,7,NAVY)+r(42,38,195,7,ORANGE)
s+=t(42,87,'高校女性心理健康观察  /  ACHA-NCHA 2024 SPRING',24,True,BLUE)
s+=t(36,204,'压力与支持',112,True,NAVY)+r(670,100,8,107,ORANGE,3)+para(702,144,['看见心理压力','理解校园支持'],33,45,INK)
s+=t(44,253,'心理状态  ·  生活挑战  ·  学业影响  ·  校园支持  ·  服务使用',22,True,GREY)
# top sample data two figures (counts, not percent)
s+=r(1090,69,468,193,NAVY,12)+t(1112,107,'调查口径｜本科参考组',20,True,'#BDE4E5')+t(1112,158,'79,246',37,True,WHITE,mono=True)+t(1340,158,'51,844',37,True,WHITE,mono=True)+t(1112,188,'总受访人数',18,c=WHITE)+t(1340,188,'顺性别女性类别',18,c=WHITE)+l(1112,204,1536,204,'#719BAB')+t(1112,236,'各题有效分母未单列；非中国全国调查',16,c='#D2EBEB')
s+=l(42,278,1558,278,NAVY,2)+l(464,300,464,1750,'#BACDCE',1.4)+l(1138,300,1138,1750,'#BACDCE',1.4)
L=42;LW=404; C=484;CW=634; R=1158;RW=400
# 01 Mental
s+=head(L,337,'01','心理状态筛查',LW)+t(L,385,'两种量表独立报告',19,c=GREY)
for i,(id,col,lab,sub) in enumerate([('MH01',ORANGE,'严重心理困扰','K6 · 13–24分'),('MH02',BLUE,'孤独感筛查阳性','ULS3 · 6–9分')]):
 x=L+100+i*204; y=488; rad=75;length=2*math.pi*rad; seg=length*v(id)/100
 o=ci(x,y,rad,'none','stroke="#DDE7E5" stroke-width="19"')+ci(x,y,rad,'none',f'id="geo-{id}" stroke="{col}" stroke-width="19" stroke-dasharray="{seg:.9f} {length-seg:.9f}" transform="rotate(-90 {x} {y})"')+t(x,y+12,fmt(id),32,True,NAVY,'middle',True)+t(x,y+113,lab,21,True,INK,'middle')+t(x,y+143,sub,17,c=GREY,a='middle')
 s+=g(id,o);check[id]=('ring',None)
s+=r(L,651,LW,50,PALE,7)+t(L+12,682,'独立筛查比例，不是临床诊断或合计。',17,c=GREY)
# stress distribution
s+=head(L,760,'02','近30天压力水平',LW)+t(L,808,'总体压力的自评等级',19,c=GREY)
colors=['#D5E5E7','#8FC4D0',BLUE,ORANGE]; off=L; y=856
for i,id in enumerate(['ST01','ST02','ST03','ST04']):
 w=LW*v(id)/100;s+=r(off,y,w,39,colors[i],0,f'id="geo-{id}"');check[id]=('bar',LW);off+=w
for i,id in enumerate(['ST01','ST02','ST03','ST04']):
 x=L+(i%2)*205; y=935+(i//2)*83
 s+=g(id,ci(x+7,y-7,7,colors[i])+t(x+21,y,data[id]['indicator_name'],20,True)+t(x,y+35,fmt(id),30,True,NAVY,mono=True))
s+=r(L,1065,LW,116,NAVY,10)+t(L+18,1102,'中度或高度压力',22,True,WHITE)+t(L+18,1154,'81.0%',48,True,WHITE,mono=True)+t(L+211,1149,'52.5% + 28.5%',18,c='#C5E6E8')
s+=t(L,1214,'原表四项合计99.9%（四舍五入）。',17,c=GREY)
# academic impact
s+=head(L,1271,'03','学业负面影响',LW)+para(L,1318,['过去12个月自报有负面影响','的所选四项，非全部因素排行'],18,27,GREY)+axis(L,1390,LW)
for i,id in enumerate(['AC01','AC02','AC03','AC04']):
 y=1430+i*77
 s+=g(id,t(L,y,data[id]['indicator_name'],23,True)+t(L+LW,y,fmt(id),23,True,AMBER,'end',True)+bar(id,L,y+15,LW,15,ORANGE))
s+=r(L,1722,LW,37,SAND,6)+t(L+12,1748,'所选四项中，压力报告比例最高。',17,True,AMBER)
# center dramatic feature
s+=t(C,337,'压力与支持的校园日常',32,True)+l(C,358,C+CW,358,NAVY,1.6)
s+=g('campus-scene',scene,C+57,371,1.0)
# decorative content labels are semantic (no links implying effects)
s+=r(C+12,392,122,36,SAND,17)+icon('book',C+20,397,.48,AMBER)+t(C+51,417,'学习任务',18,True,AMBER)
s+=r(C+493,391,133,36,PALE,16)+icon('chat',C+501,396,.49,BLUE)+t(C+531,417,'校园交流',18,True,BLUE)
s+=r(C+14,1019,CW-28,47,PALE,6)+t(C+CW/2,1049,'原创情境插画：学习、交流与倾听；不代表任何统计量。',18,True,GREY,'middle')
# challenge paired matrix
s+=head(C,1117,'04','校园挑战与困扰',CW)
s+=t(C,1162,'过去12个月 · 所选六项；两列分母不同，均为0–100%。',19,c=GREY)
s+=r(C,1187,CW,82,NAVY,8)+t(C+15,1224,'挑战类型',19,True,WHITE)+t(C+218,1222,'报告该挑战',21,True,'#FFDCB8','middle')+t(C+218,1248,'全部有效作答者',16,c=WHITE,a='middle')+t(C+474,1222,'中/高度困扰',21,True,'#BEE7EC','middle')+t(C+474,1248,'仅报告此项者',16,c=WHITE,a='middle')
# separate bars with common 0–100 inside columns
for i,(name,_,_) in enumerate(challenges,1):
 y=1294+(i-1)*64
 a=f'CH{i:02d}';b=f'DS{i:02d}'
 if i%2==1:s+=r(C,y-17,CW,59,'#ECF2EF',4)
 s+=t(C+13,y+11,name,21,True)
 s+=g(a,t(C+341,y+4,fmt(a),20,True,AMBER,'end',True)+bar(a,C+137,y+17,204,12,ORANGE))
 s+=g(b,t(C+609,y+4,fmt(b),20,True,BLUE,'end',True)+bar(b,C+398,y+17,211,12,BLUE))
s+=g('CH07',r(C,1690,CW,69,SAND,9)+t(C+15,1717,'报告原表全部挑战中的三项或更多',18,True,AMBER)+t(C+CW-16,1739,fmt('CH07'),39,True,NAVY,'end',True));check['CH07']=('direct',None)
# right support
s+=head(R,337,'05','校园支持感知',RW)+para(R,383,['同意或非常同意各校园陈述','的有效作答者比例'],18,28,GREY)+axis(R,465,RW)
for i,id in enumerate(['SC01','SC02','SC03','SC04']):
 y=501+i*98
 s+=g(id,t(R,y,data[id]['indicator_name'],22,True)+t(R+RW,y+29,fmt(id),25,True,BLUE,'end',True)+bar(id,R,y+42,RW,16,BLUE))
s+=para(R,908,['四项认可度独立报告，','不合并为支持指数。'],18,27,GREY)
# service
s+=head(R,1001,'06','心理健康服务',RW)
s+=g('SV01',r(R,1042,RW,179,NAVY,11)+t(R+17,1077,'过去12个月曾接受心理或精神健康服务',17,True,WHITE)+t(R+17,1151,fmt('SV01'),61,True,WHITE,mono=True)+bar('SV01',R+17,1170,RW-34,12,AQUA,'#4D7695'))
s+=t(R,1260,'咨询与处方经历｜0–100%',20,True)
for i,id in enumerate(['SV02','SV03','SV04','SV05']):
 y=1303+i*78; label={'SV02':'曾接受心理咨询','SV03':'近一年接受咨询','SV04':'曾获心理健康处方','SV05':'近一年获心理健康处方'}[id]
 s+=g(id,t(R,y,label,19,True)+t(R+RW,y,fmt(id),22,True,BLUE,'end',True)+bar(id,R,y+15,RW,13,TEAL if i%2==1 else BLUE))
s+=r(R,1597,21,12,BLUE,3)+t(R+29,1609,'曾经',17,c=GREY)+r(R+156,1597,21,12,TEAL,3)+t(R+185,1609,'近一年',17,c=GREY)
s+=para(R,1651,['近一年咨询/处方比例以样本为分母。','项目和时间窗口不同，可能重叠。','使用服务不等于需求得到满足。'],17,28,GREY)
# positive psychology score cards bottom band pre-footer
s+=l(42,1783,1558,1783,NAVY,2)
s+=head(42,1834,'07','积极心理资源',LW+250)+t(42,1876,'两项不同量表的群体均分，不是百分比。',19,c=GREY)
for i,(id,lab,scale,lo,hi) in enumerate([('WB01','心理福祉均分','PWB 量表',8,56),('WB02','心理韧性均分','CD-RISC2 量表',0,8)]):
 x=42+i*333; ww=316;y=1903
 s+=g(id,r(x,y,ww,166,WHITE,10,'stroke="#CADFDF" stroke-width="1.2"')+t(x+14,y+32,lab,22,True)+t(x+14,y+91,fmt(id),43,True,NAVY,mono=True)+t(x+ww-13,y+91,'分',20,True,GREY,'end')+t(x+14,y+132,f'{scale}：{lo}–{hi}分',17,c=GREY));check[id]=('direct',None)
# takeaways in right area, evidence repeated not extra entries
s+=t(744,1834,'读图发现',30,True)+l(744,1855,1558,1855,NAVY,1.5)
for i,(lab,number,desc,co,ic) in enumerate([('近30天压力','81.0%','中度或高度压力（相加）',AMBER,'clock'),('学业困扰','88.4%','仅报告学业挑战的人中',BLUE,'book'),('校园归属','68.0%','所列四项中认可比例最高',TEAL,'chat')]):
 x=744+i*276;y=1884
 s+=r(x,y,260,185,SAND if i==0 else PALE,10)+icon(ic,x+14,y+15,.64,co)+t(x+55,y+38,lab,21,True,co)+t(x+14,y+102,number,36,True,NAVY,mono=True)+t(x+14,y+147,desc,16,c=GREY)
# Footer
s+=r(42,2095,1516,139,NAVY,9)+t(60,2130,'数据与阅读边界',23,True,WHITE)+t(60,2163,'只描述本次顺性别女性本科受访者；各题有效分母可能不同；汇总数据不代表所有女性，不作因果推断或诊断。',18,c='#E0F1F0')+t(60,2197,'来源：ACHA-NCHA IIIb Spring 2024 Undergraduate Executive Summary · 印刷页3、4、6、12、13、14（官方公开报告）',17,c=WHITE)
s+=t(42,2263,'P003  信息图形设计  /  原创图表与插画',18,True,NAVY)+t(1558,2263,'作者：苏灵云  ·  学号：3230608226',18,c=GREY,a='end')
name='P003-女性心理压力与社会支持-展板升级V4'
svgp=out/(name+'.svg');svgp.write_text(svg(W,H,s,name))
rt=ET.parse(svgp).getroot();ids={e.get('id'):e for e in rt.iter() if e.get('id')};ns={'s':'http://www.w3.org/2000/svg'}
assert len(ids)==len([e for e in rt.iter() if e.get('id')]);assert set(data)==set(check),(set(data)-set(check),set(check)-set(data))
q=[]
for id,(mode,den) in check.items():
 actual=' '.join(''.join(e.itertext()) for e in ids[id].findall('.//s:text',ns));assert fmt(id) in actual,(id,actual)
 if mode=='ring':
  a,b=map(float,ids['geo-'+id].get('stroke-dasharray').split());cal=100*a/(a+b)
 elif mode=='bar':cal=float(ids['geo-'+id].get('width'))/den*100
 else:cal=v(id)
 assert abs(cal-v(id))<1e-6,(id,cal,v(id))
 q.append([id,data[id]['indicator_name'],fmt(id),mode,f'{cal:.6f}',data[id]['source_page'],'通过'])
with (out/'V4-数值核验.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['ID','指标','源值','编码','反算值','印刷页','校验']);w.writerows(q)
assert abs(v('ST03')+v('ST04')-81)<1e-8
exp(svgp,out/(name+'.png'),3200)
im=Image.open(out/(name+'.png'));assert im.size==(3200,4560);
print('verified',len(q),'source values plus 81.0% derived')
