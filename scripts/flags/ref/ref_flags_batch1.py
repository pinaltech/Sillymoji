import math, sys, os
A=6.0; X0=6.0; W=116.0; Y0=28.0; H=72.0
OUT="/home/julia/Work/PinalTech/Sillymoji/src/10-flags"
def warp(x,y): return (x, y - A*math.sin(2*math.pi*(x-X0)/W))
def path(pts, close=True):
    return "M "+" L ".join(f"{x:.2f} {y:.2f}" for x,y in (warp(*p) for p in pts))+(" Z" if close else "")
def dens(poly, step=2.0, closed=True):
    out=[]; n=len(poly)
    for i in range(n if closed else n-1):
        a=poly[i]; b=poly[(i+1)%n]; k=max(1,int(math.dist(a,b)/step))
        for j in range(k): out.append((a[0]+(b[0]-a[0])*j/k, a[1]+(b[1]-a[1])*j/k))
    if not closed: out.append(poly[-1])
    return out
def rect(x0,y0,x1,y1,step=2.0): return dens([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],step)
def rrect(x,y,w,h,r):
    pts=[]
    for cx,cy,a0 in [(x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)]:
        for i in range(10):
            a=math.radians(a0+90*i/9); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return dens(pts)
def circ(cx,cy,r,n=72): return [(cx+r*math.cos(2*math.pi*i/n), cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def star(cx,cy,R,rot=0,ratio=0.382):
    p=[]
    for i in range(10):
        r=R if i%2==0 else R*ratio; a=math.radians(rot+36*i)
        p.append((cx+r*math.sin(a), cy-r*math.cos(a)))
    return dens(p,1.2)
def tri(cx,cy,R,rot): return [(cx+R*math.sin(math.radians(rot+120*i)), cy-R*math.cos(math.radians(rot+120*i))) for i in range(3)]

GRAD={ # 135deg ramps across cloth
 "red":   ["#FF6A57","#F03A47","#C9164B"],
 "green": ["#34CF6E","#16A872","#0D8A6B"],
 "ink":   ["#4A2540","#3B1A2E","#26111F"],
 "gold":  ["#FFF587","#FFE03D","#FFB326"],
 "navy":  ["#3F6CF2","#2B4AD0","#2D32A6"],
 "pearl": ["#FFFFFF","#FAF9FF","#E9EBF6"],
 "sky":   ["#5CC0FF","#2B9CF4","#2B62F0"],
 "cobalt":["#4A86FF","#2B62F0","#2D4AC0"],
 "saffron":["#FFC35C","#FF9A2E","#F27A2A"],
 "wine":  ["#C41E4A","#9C1143","#7A0E36"],
 "amber": ["#FFB36B","#D9803A","#A8582E"],
}
def defs_for(cp, used, body):
    d=f'''    <clipPath id="s{cp}-clip-cloth">
      <path d="{body}" />
    </clipPath>
    <clipPath id="s{cp}-clip-guard">
      <rect x="4" y="4" width="120" height="120" />
    </clipPath>
    <filter id="s{cp}-blur-shadow" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">
      <feGaussianBlur stdDeviation="1.6" />
    </filter>
    <radialGradient id="s{cp}-cloth-base" gradientUnits="userSpaceOnUse" cx="58" cy="46" r="84" fx="38" fy="30">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="30%" stop-color="#FAF9FF" />
      <stop offset="62%" stop-color="#E9EBF6" />
      <stop offset="88%" stop-color="#C5CCE6" />
      <stop offset="100%" stop-color="#A7B2DB" />
    </radialGradient>
'''
    for k in used:
        a,b,c=GRAD[k]
        d+=f'''    <linearGradient id="s{cp}-{k}" gradientUnits="userSpaceOnUse" x1="14" y1="30" x2="114" y2="98">
      <stop offset="0%" stop-color="{a}" />
      <stop offset="50%" stop-color="{b}" />
      <stop offset="100%" stop-color="{c}" />
    </linearGradient>
'''
    d+=f'''    <radialGradient id="s{cp}-bounce" gradientUnits="userSpaceOnUse" cx="64" cy="110" r="52">
      <stop offset="0%" stop-color="#858FFF" stop-opacity="0.45" />
      <stop offset="55%" stop-color="#9CA8FF" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#9CA8FF" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="s{cp}-satin" gradientUnits="userSpaceOnUse" x1="6" y1="0" x2="122" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.10" />
      <stop offset="14%" stop-color="#FFFFFF" stop-opacity="0.22" />
      <stop offset="36%" stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset="64%" stop-color="#2B1840" stop-opacity="0" />
      <stop offset="86%" stop-color="#2B1840" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#2B1840" stop-opacity="0.08" />
    </linearGradient>
'''
    return d

def build(cp, title, desc, layers, used, base="pearl"):
    if os.environ.get('ONLY') and cp not in os.environ['ONLY'].split(','): return
    """layers: list of (kind, pts, fillkey|None, stroke(key,width)|None)"""
    body=path(rrect(X0,Y0,W,H,8)); hem=path(rrect(X0+.75,Y0+.75,W-1.5,H-1.5,7.25))
    inner=""
    for item in layers:
        pts,fill,stroke=item[:3]; op=len(item)>3
        f=f'fill="url(#s{cp}-{fill})"' if fill else 'fill="none"'
        s=f' stroke="url(#s{cp}-{stroke[0]})" stroke-width="{stroke[1]}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ""
        inner+=f'    <path d="{path(pts,not op)}" {f}{s} />\n'
    basefill = f"url(#s{cp}-cloth-base)" if base=="pearl" else f"url(#s{cp}-{base})"
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-{cp} desc-{cp}">
  <title id="title-{cp}">{title}</title>
  <desc id="desc-{cp}">{desc}</desc>

  <defs>
{defs_for(cp,used,body)}  </defs>

  <g id="layer-shadow" clip-path="url(#s{cp}-clip-guard)">
    <path d="{body}" transform="translate(1.2 1.8)" fill="#7E88B5" fill-opacity="0.22" filter="url(#s{cp}-blur-shadow)" />
  </g>

  <g id="layer-cloth" clip-path="url(#s{cp}-clip-cloth)">
    <path d="{body}" fill="{basefill}" />
{inner}    <path d="{body}" fill="url(#s{cp}-bounce)" />
    <path d="{body}" fill="url(#s{cp}-satin)" />
    <path d="{hem}" fill="none" stroke="#A7B2DB" stroke-opacity="0.24" stroke-width="1.5" />
  </g>
</svg>
'''
    open(os.path.join(OUT,cp.replace("-","-")+".svg") if False else os.path.join(OUT,f"{cp}.svg"),"w").write(svg)

R=lambda *a: rect(*a)
Y1,Y2=Y0,Y0+H
# Palestine
t=H/3
build("1f1f5-1f1f8","Flag: Palestinian Territories (U+1F1F5 U+1F1F8)",
 "Sillymoji flag of the Palestinian Territories emoji: a softly waving cloth with plum-ink, pearl-white and emerald horizontal stripes and a hoist-side coral-red triangle, with satin wave overlay and periwinkle hem.",
 [(R(0,Y1-8,130,Y1+t),"ink",None),(R(0,Y1+2*t,130,Y2+8),"green",None),
  (dens([(0,21.8),(41,64),(0,106.2)]),"red",None)],["ink","green","red"])
# USA
sh=H/13; L=[]
for i in range(0,13,2): L.append((R(0,Y1+i*sh-(8 if i==0 else 0),130,Y1+(i+1)*sh+(8 if i==12 else 0)),"red",None))
cw,ch=46.4,7*sh
L.append((R(0,0,X0+cw,Y1+ch),"navy",None))
pos=[]
for r in range(5):
    n=3 if r%2==0 else 2
    for c in range(n):
        x=X0+cw*(0.2+0.3*c+(0 if n==3 else 0.15)); y=Y1+ch*(0.14+0.18*r); pos.append((x,y))
for x,y in pos: L.append((star(x,y,3.6),"pearl",("pearl",0.5)))
build("1f1fa-1f1f8","Flag: United States (U+1F1FA U+1F1F8)",
 "Sillymoji flag of the United States emoji: a softly waving cloth with seven coral-red stripes on pearl white, and a cobalt-indigo canton holding thirteen rounded white stars, with satin wave overlay and periwinkle hem.",
 L,["red","navy","pearl"])
# China
L=[(star(X0+W*5/30,Y0+H*5/20,11,0),"gold",("gold",0.6))]
bx,by=X0+W*5/30,Y0+H*5/20
for gx,gy in [(10,2),(12,4),(12,7),(10,9)]:
    x,y=X0+W*gx/30,Y0+H*gy/20; rot=math.degrees(math.atan2(bx-x,-(by-y)))
    L.append((star(x,y,3.7,rot),"gold",("gold",0.6)))
build("1f1e8-1f1f3","Flag: China (U+1F1E8 U+1F1F3)",
 "Sillymoji flag of China emoji: a softly waving vermilion-crimson cloth with one large and four small sunny-gold five-pointed stars in the upper hoist corner, with satin wave overlay and periwinkle hem.",
 L,["red","gold"],base="red")
# Afghanistan (tricolor)
w3=W/3; cx,cy=X0+W/2,64
dome=[(cx-7.5+15*i/24, 64-math.sqrt(max(0,7.5**2-(-7.5+15*i/24)**2))) for i in range(25)]
L=[(R(0,0,X0+w3,130),"ink",None),(R(X0+w3,0,X0+2*w3,130),"red",None),(R(X0+2*w3,0,130,130),"green",None),
   (circ(cx,cy,15.5),None,("pearl",3.0)),
   (rect(cx-10,64,cx+10,72.5,1.5),"pearl",("pearl",1.2)),
   (dens(dome+[(cx+7.5,64),(cx-7.5,64)],1.2),"pearl",("pearl",1.2)),
   (rect(cx-11.5,56,cx-8.5,64,1.5),"pearl",("pearl",0.8)),(rect(cx+8.5,56,cx+11.5,64,1.5),"pearl",("pearl",0.8))]
build("1f1e6-1f1eb","Flag: Afghanistan (U+1F1E6 U+1F1EB)",
 "Sillymoji flag of Afghanistan emoji: a softly waving vertical tricolor of plum-ink, crimson-red and emerald with a white wreathed mosque emblem at the center, with satin wave overlay and periwinkle hem.",
 L,["ink","red","green","pearl"],base="red")

# ---- Iran ----
def sun(cx,cy,R,n,ratio,rot=0):
    p=[]
    for i in range(2*n):
        r=R if i%2==0 else R*ratio; a=math.radians(rot+180/n*i)
        p.append((cx+r*math.sin(a), cy-r*math.cos(a)))
    return dens(p,1.2)
def crescent(c1,r1,c2,r2,n=90):
    A_=[(math.atan2(y-c1[1],x-c1[0]),(x,y)) for x,y in [(c1[0]+r1*math.cos(2*math.pi*i/n),c1[1]+r1*math.sin(2*math.pi*i/n)) for i in range(n)]]
    keep=[p for a,p in A_ if math.dist(p,c2)>=r2]
    keep.sort(key=lambda p: math.atan2(p[1]-c1[1],p[0]-c1[0]) % (2*math.pi))
    B=[(x,y) for x,y in [(c2[0]+r2*math.cos(2*math.pi*i/n),c2[1]+r2*math.sin(2*math.pi*i/n)) for i in range(n)] if math.dist((x,y),c1)<=r1]
    B.sort(key=lambda p: -(math.atan2(p[1]-c2[1],p[0]-c2[0]) % (2*math.pi)))
    return keep+B
cx,cy=X0+W/2,64
cl=crescent((cx-2.5,cy+1),8.4,(cx+0.6,cy+1),7.4)
cr=[(2*cx-x,y) for x,y in cl][::-1]
L=[(R(0,Y1-8,130,Y1+t),"green",None),(R(0,Y1+2*t,130,Y2+8),"red",None),
   (dens(cl,1.2),"red",("red",0.8)),(dens(cr,1.2),"red",("red",0.8)),
   (rrect(cx-1.1,cy-10.5,2.2,19,1.1),"red",None),
   (dens([(cx,cy-12.5),(cx+1.8,cy-9.5),(cx,cy-6.5),(cx-1.8,cy-9.5)],1.0),"red",("red",0.6))]
build("1f1ee-1f1f7","Flag: Iran (U+1F1EE U+1F1F7)",
 "Sillymoji flag of Iran emoji: a softly waving cloth with emerald, pearl-white and crimson-red horizontal stripes and a simplified crimson tulip emblem of paired crescents and a center stem on the white band, with satin wave overlay and periwinkle hem.",
 L,["green","red"])
# ---- Taiwan ----
sx,sy=X0+W/4,Y0+H/4
L=[(R(0,0,X0+W/2,Y0+H/2),"navy",None),
   (sun(sx,sy,12.5,12,0.58),"pearl",("pearl",0.6)),
   (circ(sx,sy,6.4,48),"navy",None),
   (circ(sx,sy,4.7,48),"pearl",None)]
build("1f1f9-1f1fc","Flag: Taiwan (U+1F1F9 U+1F1FC)",
 "Sillymoji flag of the Republic of China (Taiwan) emoji: a softly waving crimson-red cloth with a cobalt-indigo canton holding a twelve-rayed white sun, with satin wave overlay and periwinkle hem.",
 L,["red","navy","pearl"],base="red")
