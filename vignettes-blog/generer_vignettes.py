import math
from PIL import Image, ImageDraw, ImageFont
NAVY=(26,43,92); VIO=(125,19,189); MAG=(232,91,138); WHITE=(255,255,255)
OUT=1000; K=2; S=OUT*K; N=40; DUR=70
FB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
def f(sz): return ImageFont.truetype(FB, sz*K)
def P(x): return x*K
def ease(t): return (1-math.cos(2*math.pi*t))/2  # 0..1..0

def base(bg, accent):
    im=Image.new("RGB",(S,S),bg); d=ImageDraw.Draw(im)
    # discreet decorative circles
    d.ellipse([P(700),P(-200),P(1200),P(300)],fill=accent)
    d.ellipse([P(-160),P(780),P(160),P(1100)],fill=accent)
    # BLOG pill
    ft=f(62); w=d.textlength("BLOG",font=ft)
    d.rounded_rectangle([P(60),P(60),P(60)+w+P(76),P(160)],radius=P(50),fill=MAG)
    d.text((P(98),P(110)),"BLOG",font=ft,fill=WHITE,anchor="lm")
    # NexaRH
    fn=f(118); d.text((S//2,P(850)),"NexaRH",font=fn,fill=WHITE,anchor="mm")
    d.rounded_rectangle([P(430),P(925),P(570),P(939)],radius=P(7),fill=MAG)
    return im,d

def gear(d,cx,cy,r,teeth,ang,col,hole_col):
    pts=[]; steps=teeth*4
    for i in range(steps):
        a=ang+2*math.pi*i/steps; q=i%4
        rr=r if q in (0,1) else r*0.80
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=col)
    d.ellipse([cx-r*0.36,cy-r*0.36,cx+r*0.36,cy+r*0.36],fill=hole_col)

def frame1(t):  # Agentiser le travail : engrenages
    im,d=base(NAVY,(36,56,115))
    cx,cy=P(430),P(470); r=P(190)
    gear(d,cx,cy,r,10,2*math.pi*t/10,WHITE,NAVY)
    # petit engrenage magenta, contre-rotation
    r2=P(105); cx2,cy2=cx+P(255),cy-P(165)
    gear(d,cx2,cy2,r2,6,-2*math.pi*t/6+0.3,MAG,NAVY)
    # étincelle IA au centre, pulsation douce
    s=P(26)+P(14)*ease(t)
    d.polygon([(cx,cy-s),(cx+s*0.3,cy-s*0.3),(cx+s,cy),(cx+s*0.3,cy+s*0.3),
               (cx,cy+s),(cx-s*0.3,cy+s*0.3),(cx-s,cy),(cx-s*0.3,cy-s*0.3)],fill=MAG)
    return im

def frame2(t):  # Organisation agentique : organigramme
    im,d=base(VIO,(141,45,201))
    top=(P(500),P(300)); bots=[(P(300),P(600)),(P(500),P(600)),(P(700),P(600))]
    mid=P(450); lw=P(12)
    d.line([top,(top[0],mid)],fill=WHITE,width=lw)
    d.line([(bots[0][0],mid),(bots[2][0],mid)],fill=WHITE,width=lw)
    for b in bots: d.line([(b[0],mid),b],fill=WHITE,width=lw)
    # impulsion magenta qui descend vers les 3 noeuds
    p=(t*1.25)%1.0 if t<0.8 else None
    def node(c,r,col,ring=None):
        if ring: d.ellipse([c[0]-ring,c[1]-ring,c[0]+ring,c[1]+ring],outline=MAG,width=P(8))
        d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],fill=col)
    if p is not None:
        if p<0.4:
            q=p/0.4; pts=[(top[0],top[1]+(mid-top[1])*q)]
        else:
            q=(p-0.4)/0.6
            pts=[(top[0]+(b[0]-top[0])*min(1,q*1.5),mid+(b[1]-mid)*max(0,q*1.5-0.5)/1.0) for b in bots]
        for x,y in pts: d.ellipse([x-P(20),y-P(20),x+P(20),y+P(20)],fill=MAG)
    arrive=max(0.0,1-abs(t-0.82)/0.18)
    node(top,P(70),WHITE)
    d.ellipse([top[0]-P(26),top[1]-P(26),top[0]+P(26),top[1]+P(26)],fill=MAG)
    for b in bots:
        node(b,P(58),WHITE,ring=(P(66)+P(22)*arrive) if arrive>0.05 else None)
        d.ellipse([b[0]-P(20),b[1]-P(20),b[0]+P(20),b[1]+P(20)],fill=VIO)
    return im

def frame3(t):  # Agents IA en RH : robot + point d'interrogation
    im,d=base(NAVY,(36,56,115))
    dy=P(10)*math.sin(2*math.pi*t)
    cx,cy=P(440),P(500)+dy
    d.line([(cx,cy-P(170)),(cx,cy-P(235))],fill=WHITE,width=P(14))
    d.ellipse([cx-P(26),cy-P(268),cx+P(26),cy-P(216)],fill=MAG)
    d.rounded_rectangle([cx-P(195),cy-P(170),cx+P(195),cy+P(150)],radius=P(70),fill=WHITE)
    d.rounded_rectangle([cx-P(225),cy-P(50),cx-P(195),cy+P(40)],radius=P(12),fill=WHITE)
    d.rounded_rectangle([cx+P(195),cy-P(50),cx+P(225),cy+P(40)],radius=P(12),fill=WHITE)
    # yeux : clignement doux autour de t=0.5
    bl=max(0.0,1-abs(t-0.5)/0.07); eh=P(42)*(1-0.9*bl)
    for ex in (cx-P(80),cx+P(80)):
        d.ellipse([ex-P(40),cy-P(40)-eh,ex+P(40),cy-P(40)+eh],fill=NAVY)
    d.rounded_rectangle([cx-P(80),cy+P(60),cx+P(80),cy+P(80)],radius=P(10),fill=VIO)
    # point d'interrogation qui flotte
    qy=P(250)-P(18)*math.sin(2*math.pi*t+1.2)
    d.text((P(745),qy),"?",font=f(230),fill=MAG,anchor="mm")
    return im

jobs=[("vignette-blog-agentiser-le-travail.gif",frame1),
      ("vignette-blog-organisation-agentique.gif",frame2),
      ("vignette-blog-agents-ia-rh-sans-homme.gif",frame3)]
for name,fn in jobs:
    frames=[fn(i/N).resize((OUT,OUT),Image.LANCZOS) for i in range(N)]
    pal=frames[0].quantize(colors=96,method=Image.Quantize.MEDIANCUT)
    q=[fr.quantize(palette=pal,dither=Image.Dither.NONE) for fr in frames]
    path="/home/user/nexaRH/vignettes-blog/"+name
    q[0].save(path,save_all=True,append_images=q[1:],duration=DUR,loop=0,optimize=True,disposal=1)
    print(name)
