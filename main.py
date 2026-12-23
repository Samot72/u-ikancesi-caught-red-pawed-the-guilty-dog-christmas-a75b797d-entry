"""Caught red-pawed: guilty dog beside a ruined Christmas dinner. PIL, 1024x1024."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter
S=2; W=1024; INK=(62,38,34)
class C:
    def __init__(self):
        self.im=Image.new("RGB",(W*S,W*S),(46,64,66)); self.d=ImageDraw.Draw(self.im,"RGBA")
    def p(self,pts): return [(x*S,y*S) for x,y in pts]
    def box(self,b): return [v*S for v in b]
    def ell(self,b,fill,outline=None,w=5): self.d.ellipse(self.box(b),fill=fill,outline=outline,width=int(w*S) if outline else 1)
    def poly(self,pts,fill,outline=None,w=5):
        self.d.polygon(self.p(pts),fill=fill)
        if outline: self.d.line(self.p(pts+[pts[0]]),fill=outline,width=int(w*S),joint="curve")
    def line(self,pts,fill,w=6):
        self.d.line(self.p(pts),fill=fill,width=int(w*S),joint="curve")
        for x,y in (pts[0],pts[-1]): self.ell([x-w/2,y-w/2,x+w/2,y+w/2],fill)
    def rrect(self,b,r,fill,outline=None,w=5): self.d.rounded_rectangle(self.box(b),radius=r*S,fill=fill,outline=outline,width=int(w*S) if outline else 1)
    def arc(self,b,a0,a1,fill,w=6): self.d.arc(self.box(b),a0,a1,fill=fill,width=int(w*S))
    def shadow(self,b,alpha=80):
        sh=Image.new("RGBA",self.im.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse(self.box(b),fill=(20,20,30,alpha))
        sh=sh.filter(ImageFilter.GaussianBlur(10*S))
        self.im=Image.alpha_composite(self.im.convert("RGBA"),sh).convert("RGB"); self.d=ImageDraw.Draw(self.im,"RGBA")

def bone(c,x,y,ang=0.6,s=1.0,col=(255,246,224)):
    dx,dy=math.cos(ang)*34*s,math.sin(ang)*34*s
    c.line([(x-dx,y-dy),(x+dx,y+dy)],col,int(20*s))
    for sx,sy in [(-1,-1),(-1,1),(1,-1),(1,1)]:
        cx,cy=x+sx*dx-math.sin(ang)*sx*sy*13*s, y+sx*dy+math.cos(ang)*sx*sy*13*s
        c.ell([cx-15*s,cy-15*s,cx+15*s,cy+15*s],col,INK,4)
    c.line([(x-dx,y-dy),(x+dx,y+dy)],col,int(15*s))

def ornament(c,x,y,r,col):
    c.ell([x-r,y-r,x+r,y+r],col,INK,4); c.ell([x-r*0.45,y-r*0.55,x-r*0.05,y-r*0.15],(255,255,255,200))
    c.rrect([x-7,y-r-10,x+7,y-r+2],3,(212,175,55),INK,3)

def main():
    random.seed(11); c=C(); d=c.d
    for y in range(W):
        t=y/W; d.line([(0,y*S),(W*S,y*S)],fill=(int(52-14*t),int(78-20*t),int(80-18*t)),width=S)
    # garland lights across top
    pts=[(x, 58+38*math.sin(x/1024*math.pi*2.2)) for x in range(0,1025,32)]
    c.line(pts,(28,70,52),7)
    cols=[(232,76,76),(255,205,80),(96,200,160),(110,170,240),(240,140,190)]
    for i,x in enumerate(range(45,1000,72)):
        y=58+38*math.sin(x/1024*math.pi*2.2)
        c.ell([x-15,y+2,x+15,y+34],cols[i%5],INK,3); c.ell([x-6,y+8,x+3,y+19],(255,255,255,220))
    # Christmas tree left, star knocked crooked
    c.poly([(150,150),(40,430),(260,430)],(38,110,72),INK,7)
    c.poly([(150,300),(15,610),(285,610)],(32,96,62),INK,7)
    c.poly([(150,470),(0,760),(300,760)],(38,110,72),INK,7)
    c.rrect([122,745,182,830],8,(120,74,44),INK,5)
    for x,y,r,col in [(150,330,17,cols[0]),(105,470,15,cols[1]),(205,500,16,cols[3]),(80,640,16,cols[4]),(180,665,17,cols[0]),(240,600,14,cols[1]),(130,560,13,cols[2])]:
        ornament(c,x,y,r,col)
    # crooked star
    sx,sy=205,120; star=[]
    for i in range(10):
        r=52 if i%2==0 else 22; a=-math.pi/2+i*math.pi/5+0.55
        star.append((sx+math.cos(a)*r,sy+math.sin(a)*r))
    c.poly(star,(255,205,80),INK,5)
    # floor
    c.poly([(0,800),(1024,800),(1024,1024),(0,1024)],(128,78,52)); c.line([(0,800),(1024,800)],INK,7)
    for x in range(-100,1200,170): c.line([(x,1024),(x+180,800)],(104,60,40),5)
    c.shadow([210,880,900,985],90)

    # ===== ruined dinner table (right) =====
    c.poly([(520,640),(990,600),(990,700),(520,745)],(255,244,220),INK,7)  # cloth top
    c.poly([(520,745),(990,700),(990,820),(520,855)],(238,222,196),INK,7)
    for x in [560,660,770,880]: c.line([(x,730-(x-520)//12),(x,845-(x-520)//14)],(214,192,160),6)
    c.rrect([555,845,600,965],10,(110,66,40),INK,5); c.rrect([915,815,960,950],10,(110,66,40),INK,5)
    # gravy spill dripping off cloth
    c.poly([(700,665),(830,640),(880,675),(800,705),(720,700)],(146,82,40))
    c.poly([(790,700),(822,698),(815,790),(798,760)],(146,82,40))
    c.ell([795,782,822,812],(146,82,40))
    # turkey: mostly skeleton on platter — the crime
    c.ell([600,585,920,685],(214,226,232),INK,7); c.ell([630,600,890,668],(240,248,250))
    c.ell([675,520,850,640],(196,112,58),INK,7)          # remaining roast body
    c.arc([700,535,825,625],200,340,(232,160,96),16)
    for i in range(3):  # carved slices fanned on the roast
        c.arc([705+i*42,528,775+i*42,628],305,70,(255,226,190),13)
    bone(c,655,545,2.5,1.05); bone(c,875,540,0.5,1.05)
    c.ell([735,500,790,545],(232,160,96),INK,5)          # last bite
    # tipped wine glass + puddle, fallen candle, scattered sprouts/peas
    c.poly([(905,600),(955,585),(950,640),(912,648)],(190,225,235,210),INK,5)
    c.line([(950,615),(990,630)],INK,6); c.ell([880,650,985,682],(150,40,60,220))
    c.rrect([545,625,640,652],12,(255,240,210),INK,5); c.ell([632,612,662,645],(255,170,60),INK,4)
    for x,y in [(580,685),(640,700),(920,675),(860,905),(610,930),(950,860)]:
        c.ell([x-16,y-16,x+16,y+16],(96,168,84),INK,4); c.arc([x-12,y-12,x+12,y+12],200,330,(60,120,55),4)
    for _ in range(26):
        x,y=random.randint(540,975),random.randint(610,695); r=random.randint(4,8)
        c.ell([x-r,y-r,x+r,y+r],(120,190,90))
    # plate on floor, cracked
    c.ell([700,905,880,972],(240,248,250),INK,6); c.line([(770,912),(800,940),(785,965)],INK,4)
    bone(c,640,945,0.25,0.9); ornament(c,945,930,24,cols[0]); ornament(c,120,925,22,cols[3])

    # ===== DOG: caught, sauce-faced, fake innocent =====
    fur=(214,150,92); dark=(150,94,52); cream=(255,238,214)
    # tail low, tucked
    c.line([(330,850),(225,905),(160,885)],fur,46); c.line([(330,850),(225,905),(160,885)],INK,4)
    # body sitting, slumped
    c.ell([300,560,640,950],fur,INK,8)
    c.ell([380,640,575,930],cream)
    # hind paw + front legs
    c.ell([275,855,430,950],fur,INK,7); c.ell([300,900,420,955],cream,INK,6)
    c.rrect([400,760,468,930],30,fur,INK,7); c.ell([385,895,485,950],cream,INK,6)
    for x in [420,445]: c.line([(x,912),(x,936)],INK,5)
    # guilty paw STILL on the table edge
    c.line([(590,680),(680,650),(735,655)],fur,50)
    c.ell([700,618,792,700],cream,INK,7)
    for x in [728,752]: c.line([(x,640),(x,668)],INK,5)
    c.ell([715,655,770,695],(146,82,40,230))  # gravy on paw
    # floppy ears, pinned back (rounded teardrops)
    for cx,sgn in [(305,-1),(630,1)]:
        pts=[(cx+sgn*62*math.sin(t), 300+150*(1-math.cos(t))/1.0) for t in [i/16*math.pi for i in range(17)]]
        pts+=[(cx-sgn*38,585),(cx-sgn*30,420)]
        c.poly(pts,dark,INK,8)
        c.ell([cx-34,430,cx+34,565],(122,74,40))
    # head
    c.ell([315,285,620,625],fur,INK,8)
    c.ell([385,300,550,470],(232,178,118))  # forehead blaze
    # muzzle with gravy + crumb evidence
    c.ell([375,465,565,620],cream,INK,6)
    c.ell([400,545,540,625],(146,82,40,235))
    c.ell([420,520,480,565],(146,82,40,220)); c.ell([500,535,545,572],(120,64,32,220))
    for x,y in [(430,585),(475,600),(520,588),(455,562)]:
        c.ell([x-9,y-7,x+9,y+7],(232,190,120),INK,3)
    c.ell([435,478,505,530],(52,36,34),INK,5); c.ell([452,486,475,502],(255,255,255,220))
    c.arc([420,520,475,565],20,140,INK,6); c.arc([468,520,522,565],40,160,INK,6)
    # guilty side-eye: pupils hard toward turkey, brows up
    for cx in [405,530]:
        c.ell([cx-50,378,cx+50,482],(255,255,255),INK,6)
        c.ell([cx+2,398,cx+46,462],(92,54,30),INK,4)
        c.ell([cx+16,410,cx+38,450],(28,22,22)); c.ell([cx+20,414,cx+31,428],(255,255,255))
        c.arc([cx-52,352,cx+52,420],195,335,INK,9)
    # sweat drop of guilt
    c.poly([(625,360),(650,415),(600,415)],(150,210,240),INK,4); c.ell([600,398,650,448],(150,210,240),INK,4)
    # Santa hat askew, pompom in gravy
    c.poly([(340,330),(470,150),(610,320),(540,355),(420,350)],(208,52,58),INK,8)
    c.rrect([325,318,620,378],28,(255,250,240),INK,7)
    c.line([(470,150),(600,215),(650,300)],(208,52,58),44)
    c.ell([612,268,692,348],(255,250,240),INK,6); c.ell([635,315,678,350],(146,82,40,220))
    # collar + tag (no lettering)
    c.arc([360,585,580,700],25,155,(208,52,58),22)
    c.ell([448,650,492,694],(255,205,80),INK,5)
    # crumbs trail dog->table
    for x,y in [(520,955),(590,930),(660,960),(735,885)]:
        c.ell([x-11,y-8,x+11,y+8],(232,190,120),INK,3)

    out=c.im.resize((W,W),Image.LANCZOS)
    os.makedirs("/output",exist_ok=True); out.save("/output/entry.png",optimize=True)

if __name__=="__main__": main()
