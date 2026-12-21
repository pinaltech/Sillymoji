import os, math
os.environ['ONLY']='none'
from flags import *
os.environ.pop('ONLY')
t=H/3; Y1,Y2=Y0,Y0+H; cx,cy=X0+W/2,Y0+H/2
def hband(i,fill,n=3):
    h=H/n; a=Y0+i*h-(8 if i==0 else 0); b=Y0+(i+1)*h+(8 if i==n-1 else 0)
    return (rect(0,a,130,b),fill,None)
def vband(i,fill,x0=None,n=3):
    w=W/n; a=X0+i*w-(8 if i==0 else 0); b=X0+(i+1)*w+(8 if i==n-1 else 0)
    return (rect(a,0,b,130),fill,None)
# Russia
build("1f1f7-1f1fa","Flag: Russia (U+1F1F7 U+1F1FA)","Sillymoji flag of Russia emoji: a softly waving cloth with pearl-white, cobalt-blue and crimson-red horizontal stripes, with satin wave overlay and periwinkle hem.",
 [hband(1,"cobalt"),hband(2,"red")],["cobalt","red"])
# Ukraine
build("1f1fa-1f1e6","Flag: Ukraine (U+1F1FA U+1F1E6)","Sillymoji flag of Ukraine emoji: a softly waving cloth with a sky-cobalt blue upper half and a sunny gold lower half, with satin wave overlay and periwinkle hem.",
 [hband(0,"sky",2),hband(1,"gold",2)],["sky","gold"])
# Germany
build("1f1e9-1f1ea","Flag: Germany (U+1F1E9 U+1F1EA)","Sillymoji flag of Germany emoji: a softly waving cloth with plum-ink, crimson-red and sunny gold horizontal stripes, with satin wave overlay and periwinkle hem.",
 [hband(0,"ink"),hband(1,"red"),hband(2,"gold")],["ink","red","gold"])
# Canada
leaf_r=[(0,-1),(0.14,-0.66),(0.32,-0.74),(0.28,-0.32),(0.62,-0.50),(0.58,-0.22),(1.0,-0.02),(0.84,0.12),(0.92,0.32),(0.52,0.26),(0.46,0.40),(0.10,0.34),(0.07,0.98)]
leaf=leaf_r+[(-x,y) for x,y in leaf_r[::-1][:-1]][:-1]
leaf=[(x,y) for x,y in leaf_r]+[(-x,y) for x,y in leaf_r[::-1]][1:-1]
sc=21
lp=dens([(cx+x*sc,cy+y*sc-1) for x,y in leaf],1.2)
build("1f1e8-1f1e6","Flag: Canada (U+1F1E8 U+1F1E6)","Sillymoji flag of Canada emoji: a softly waving cloth with crimson-red hoist and fly bands on pearl white and a rounded crimson maple leaf at the center, with satin wave overlay and periwinkle hem.",
 [(rect(0,0,X0+W/4,130),"red",None),(rect(X0+3*W/4,0,130,130),"red",None),(lp,"red",("red",1.8))],["red"])
# Mexico
K=1.45
def S(pts,ox=0,oy=0): return [(cx+(x-cx)*K,cy+(y-cy)*K) for x,y in pts]
def ell(x,y,rx,ry,rot,n=40):
    c,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    return [(x+rx*math.cos(2*math.pi*i/n)*c-ry*math.sin(2*math.pi*i/n)*s_, y+rx*math.cos(2*math.pi*i/n)*s_+ry*math.sin(2*math.pi*i/n)*c) for i in range(n)]
wre=lambda a0,a1,r: [(cx+r*math.cos(math.radians(a)),cy+2+r*math.sin(math.radians(a))) for a in range(a0,a1+1,6)]
wreath=lambda sgn: [(cx+sgn*(13.5*math.sin(math.radians(a))), cy+4-13.5*math.cos(math.radians(a))) for a in range(28,170,16)]
L=[vband(0,"green"),vband(2,"red")]
for sgn in (-1,1):
    for i,(x,y) in enumerate(wreath(sgn)):
        L.append((S(ell(x,y,3.2,1.5,sgn*(40+i*13))),"green",("green",0.4)))
for x,y in ((cx-9,cy+11),(cx+9,cy+11)):
    L.append((S(circ(x,y,0.9,10)),"red",("red",0.3)))
# cactus (nopal) with red fruit
L.append((S(ell(cx-2,cy+8.4,4.2,2.6,-20)),"green",("green",0.5)))
L.append((S(ell(cx+3.6,cy+8,3.6,2.4,25)),"green",("green",0.5)))
L.append((S(ell(cx+0.6,cy+5.6,3.4,2.2,0)),"green",("green",0.5)))
L.append((S(circ(cx+6.6,cy+6.6,1.1,10)),"red",("red",0.3)))
# eagle: left-facing profile, wing raised, snake in beak
body=[(cx-4,cy-2),(cx+3,cy-5),(cx+7,cy-1),(cx+5,cy+4),(cx-2,cy+5),(cx-5,cy+2)]
L.append((S(dens(cr(body+[body[0]],4),1.0)),"amber",("amber",1.0)))
wing=[(cx+1,cy-4),(cx+4,cy-12),(cx+6,cy-8),(cx+9,cy-14),(cx+10,cy-8),(cx+14,cy-10),(cx+11,cy-1)]
L.append((S(dens(wing,1.0)),"amber",("amber",0.6)))
for i,(tx,ty) in enumerate(((cx+4,cy-11),(cx+8,cy-10),(cx+11,cy-5))):
    L.append((S(dens([(cx+4,cy-3),(tx,ty)],1.0)),None,("gold",0.7),"o"))
L.append((S(circ(cx-6,cy-5,2.2,18)),"amber",("amber",0.6)))
L.append((S(dens([(cx-8,cy-6.4),(cx-11,cy-5),(cx-8.4,cy-3.6)],1.0)),"gold",("gold",0.5)))
L.append((S(dens(cr([(cx-10.6,cy-4.6),(cx-13,cy-1),(cx-11,cy+2),(cx-13.4,cy+5)],6),1.0)),None,("green",1.2),"o"))
L.append((S(dens([(cx-3,cy+4),(cx-4,cy+8),(cx-6,cy+8.4)],1.0)),None,("amber",1.1),"o"))
L.append((S(dens([(cx+2,cy+4),(cx+1.6,cy+8),(cx-0.4,cy+8.6)],1.0)),None,("amber",1.1),"o"))
for i in range(3):
    L.append((S(dens([(cx+5,cy+3),(cx+9+i*1.4,cy+6+i*1.4)],1.0)),None,("amber",0.9),"o"))
build("1f1f2-1f1fd","Flag: Mexico (U+1F1F2 U+1F1FD)","Sillymoji flag of Mexico emoji: a softly waving vertical tricolor of emerald, pearl white and crimson-red with an amber eagle in left-facing profile with a raised feathered wing, a green snake in its beak and talons gripping a green prickly-pear cactus with red fruit inside an open wreath of green leaves and red berries on the white band, with satin wave overlay and periwinkle hem.",
 L,["green","red","amber","gold"])
# Turkmenistan
g1=(X0+W*0.09,X0+W*0.25)
octg=lambda x,y,r: [(x+r*math.cos(math.radians(22.5+45*i)),y+r*math.sin(math.radians(22.5+45*i))) for i in range(8)]
L=[(rect(g1[0],0,g1[1],130),"red",None)]
for fy in (0.2,0.5,0.8):
    L.append((dens(octg((g1[0]+g1[1])/2,Y0+H*fy,6.2),1.5),"wine",("wine",0.6)))
    L.append((circ((g1[0]+g1[1])/2,Y0+H*fy,1.7,16),"gold",None))
xc,yc=X0+W*0.49,Y0+H*0.27
raw_c=crescent((0,0),9.2,(3.2,0),7.6)
ca,sa=math.cos(math.radians(-140)),math.sin(math.radians(-140))
cres=[(xc+x*ca-y*sa,yc+x*sa+y*ca) for x,y in raw_c]
L.append((dens(cres,1.0),"pearl",("pearl",0.6)))
for sx,sy in ((41.8,38.5),(41.8,46.8),(48.0,35.8),(48.0,43.0),(48.0,50.2)):
    L.append((star(sx,sy,2.1,0),"pearl",("pearl",0.4)))
build("1f1f9-1f1f2","Flag: Turkmenistan (U+1F1F9 U+1F1F2)","Sillymoji flag of Turkmenistan emoji: a softly waving emerald cloth with a crimson carpet band of wine-red guls near the hoist, and five small white stars beside an upper-left-opening white crescent in the upper field, with satin wave overlay and periwinkle hem.",
 L,["red","wine","gold","pearl","green"],base="green")
# Ukraine done; UK-family helpers
def band(x0,y0,x1,y1,hw):  # diagonal strip polygon from (x0,y0) to (x1,y1) half-width hw
    dx,dy=x1-x0,y1-y0; l=math.hypot(dx,dy); nx,ny=-dy/l,dx/l
    return dens([(x0+nx*hw,y0+ny*hw),(x1+nx*hw,y1+ny*hw),(x1-nx*hw,y1-ny*hw),(x0-nx*hw,y0-ny*hw)],2.0)
def ext(dx,dy,L=200):
    l=math.hypot(dx,dy); return (cx+dx/l*L,cy+dy/l*L)
dxs=[(-1,-1),(1,-1),(1,1),(-1,1)]
def saltire_white(hw):
    return [(band(cx,cy,*ext(dx*W/2,dy*H/2),hw),"pearl",None) for dx,dy in dxs]
def saltire_red(hw,off):
    out=[]
    for dx,dy in dxs:
        # shift sign: TL & BR toward lower-left/upper-right normal differs
        vx,vy=dx*W/2,dy*H/2; l=math.hypot(vx,vy); nx,ny=-vy/l,vx/l
        # normal pointing "clockwise" for TL/BR arms? choose: TL: toward lower-left => n=( -vy, vx) -> TL (vx<0,vy<0): n=(+,-)?? compute
        sgn={(-1,-1):-1,(1,-1):-1,(1,1):-1,(-1,1):-1}[(dx,dy)]
        sgn=sgn*1
        ox,oy=nx*off*sgn,ny*off*sgn
        ex,ey=ext(vx,vy)
        out.append((band(cx+ox,cy+oy,ex+ox,ey+oy,hw),"red",None))
    return out
cross=lambda w:[(rect(0,cy-w/2,130,cy+w/2),None,None),(rect(cx-w/2,0,cx+w/2,130),None,None)]
def mkcross(w,fill): return [(rect(0,cy-w/2,130,cy+w/2),fill,None),(rect(cx-w/2,0,cx+w/2,130),fill,None)]
uj=[(rect(0,0,130,130),"navy",None)]+saltire_white(7.2)+saltire_red(2.4,2.4)+mkcross(22,"pearl")+mkcross(12.5,"red")
build("1f1ec-1f1e7","Flag: United Kingdom (U+1F1EC U+1F1E7)","Sillymoji flag of the United Kingdom emoji: a softly waving Union Flag with a cobalt-indigo field, pearl-white and counterchanged crimson saltires and a bordered crimson cross, with satin wave overlay and periwinkle hem.",
 uj,["navy","red","pearl"],base="navy")
ENG="1f3f4-e0067-e0062-e0065-e006e-e0067-e007f"
build(ENG,"Flag: England (U+1F3F4 U+E0067 U+E0062 U+E0065 U+E006E U+E0067 U+E007F)","Sillymoji flag of England emoji: a softly waving pearl-white cloth with a bold crimson St George's cross, with satin wave overlay and periwinkle hem.",
 mkcross(14,"red"),["red"])
SCO="1f3f4-e0067-e0062-e0073-e0063-e0074-e007f"
build(SCO,"Flag: Scotland (U+1F3F4 U+E0067 U+E0062 U+E0073 U+E0063 U+E0074 U+E007F)","Sillymoji flag of Scotland emoji: a softly waving sky-cobalt blue cloth with a pearl-white diagonal St Andrew's saltire, with satin wave overlay and periwinkle hem.",
 [(rect(0,0,130,130),"sky",None)]+saltire_white(7.0),["sky","pearl"],base="sky")
# Wales
def cr(pts,n=8):
    out=[]; P=[pts[0]]+pts+[pts[-1]]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for k in range(n):
            t_=k/n
            out.append(tuple(0.5*((2*p1[j])+(-p0[j]+p2[j])*t_+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t_**2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t_**3) for j in (0,1)))
    out.append(pts[-1]); return out
K2=1.28
u=lambda x,y:(cx+x*K2,cy+y*K2-2)
neck=cr([u(-5,0),u(-11,-5),u(-16,-10),u(-16,-16)])
head=dens([u(-15,-19),u(-22,-22),u(-31,-19),u(-32,-16.5),u(-25,-16.5),u(-19,-14),u(-15,-14.5)],1.0)
jaw=dens([u(-32,-16),u(-25,-14),u(-20,-12.4),u(-24,-13),u(-31,-14.4)],1.0)
horn=dens([u(-17,-21),u(-13,-28),u(-14.4,-20)],1.0)
horn2=dens([u(-14,-20),u(-8,-25),u(-11,-18)],1.0)
tongue=cr([u(-31,-15.6),u(-35,-14),u(-37,-17)],6)
torso=cr([u(-8,-2),u(0,-5),u(9,-3),u(14,3),u(8,9),u(-3,9),u(-9,4),u(-8,-2),u(0,-5)],8)
wing=dens([u(-2,-4),u(-6,-18),u(0,-13),u(2,-24),u(6,-14),u(11,-22),u(12,-11),u(18,-15),u(14,-2)],1.0)
tail=cr([u(11,3),u(19,8),u(26,4),u(24,-4),u(30,-8),u(34,-4)])
tip=dens([u(30,-8),u(35,-12),u(36,-5)],1.0)
leg1=cr([u(-6,7),u(-12,8),u(-16,3)]); leg2=cr([u(-3,8),u(-7,13),u(-12,14)]); leg3=cr([u(7,8),u(9,14),u(5,17)]); leg4=cr([u(11,6),u(15,12),u(12,16)])
claws=[line([u(-16,3),u(-19,1)],"red",1.6,True),line([u(-16,3),u(-19,4)],"red",1.6,True),line([u(-12,14),u(-15,14)],"red",1.6,True),line([u(5,17),u(2,18)],"red",1.6,True),line([u(12,16),u(9,17)],"red",1.6,True)]
spines=[(dens([u(x,-4+0.2*x-1),u(x+2,-8+0.2*x),u(x+4,-4+0.2*x)],0.8),"red",("red",0.4)) for x in (-6,-1,4,9)]
L=[(rect(0,Y0+H/2,130,Y0+H+8),"green",None)]
L+=[(wing,"red",("red",1.6)),(torso,"red",("red",3.0)),(head,"red",("red",1.6)),(jaw,"red",("red",1.0)),(horn,"red",("red",0.8)),(horn2,"red",("red",0.8)),
    (neck,None,("red",6.4),"o"),(tail,None,("red",3.4),"o"),(tip,"red",("red",1.0)),(leg1,None,("red",3.0),"o"),(leg2,None,("red",3.0),"o"),(leg3,None,("red",3.2),"o"),(leg4,None,("red",3.0),"o"),(tongue,None,("red",1.4),"o")]
L+=spines
for c_ in claws: L.append(c_)
for tx,ty,ex,ey in ((2,-4,2,-22),(6,-4,9,-20),(2,-4,-4,-16),(10,-3,16,-14)):
    L.append((dens([u(tx,ty),u(ex,ey)],1.0),None,("pearl",0.5),"o"))
L.append((circ(*u(-23.2,-19.4),1.0,12),"pearl",None))
build("1f3f4-e0067-e0062-e0077-e006c-e0073-e007f","Flag: Wales (U+1F3F4 U+E0067 U+E0062 U+E0077 U+E006C U+E0073 U+E007F)","Sillymoji flag of Wales emoji: a softly waving cloth with a pearl-white upper half and an emerald lower half carrying a simplified crimson dragon, with satin wave overlay and periwinkle hem.",
 L,["green","red"])
