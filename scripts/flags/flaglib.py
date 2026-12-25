import math, sys, os
A=6.0; X0=6.0; W=116.0; Y0=28.0; H=72.0
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','src','regular','10-flags')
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
      <stop offset="0%" stop-color="#FAF9FF" />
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
    <linearGradient id="s{cp}-wave" gradientUnits="userSpaceOnUse" x1="6" y1="0" x2="122" y2="0">
      <stop offset="64%" stop-color="#2B1840" stop-opacity="0" />
      <stop offset="86%" stop-color="#2B1840" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#2B1840" stop-opacity="0.08" />
    </linearGradient>
'''
    return d

def build(cp, title, desc, layers, used, base="pearl", hem_opacity=0.24):
    """layers: list of (kind, pts, fillkey|None, stroke(key,width)|None)"""
    body=path(rrect(X0,Y0,W,H,8)); hem=path(rrect(X0+.75,Y0+.75,W-1.5,H-1.5,7.25))
    inner=""
    for item in layers:
        pts,fill,stroke=item[:3]; op=len(item)>3
        multi = bool(pts) and isinstance(pts[0], list)      # several sub-polygons -> one even-odd compound path (holes)
        f=f'fill="url(#s{cp}-{fill})"' if fill else 'fill="none"'
        if multi: f+=' fill-rule="%s"' % (item[4] if len(item)>4 else "nonzero")
        s=f' stroke="url(#s{cp}-{stroke[0]})" stroke-width="{stroke[1]}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ""
        dd = " ".join(path(sub, True) for sub in pts) if multi else path(pts,not op)
        inner+=f'    <path d="{dd}" {f}{s} />\n'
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
    <path d="{body}" fill="url(#s{cp}-wave)" />
    <path d="{hem}" fill="none" stroke="#A7B2DB" stroke-opacity="{hem_opacity}" stroke-width="1.5" />
  </g>
</svg>
'''
    open(os.path.join(OUT,cp.replace("-","-")+".svg") if False else os.path.join(OUT,f"{cp}.svg"),"w").write(svg)


def sun(cx,cy,R,n,ratio,rot=0):
    p=[]
    for i in range(2*n):
        r=R if i%2==0 else R*ratio; a=math.radians(rot+180/n*i)
        p.append((cx+r*math.sin(a), cy-r*math.cos(a)))
    return dens(p,1.2)
def crescent(c1,r1,c2,r2,n=72):
    """Both arcs run between the exact points where the circles cross, so the two horns end alike."""
    dx,dy=c2[0]-c1[0],c2[1]-c1[1]; d=math.hypot(dx,dy); g=math.atan2(dy,dx)
    a=(r1*r1-r2*r2+d*d)/(2*d); h=math.sqrt(r1*r1-a*a)
    t1,t2=math.atan2(h,a),math.atan2(h,a-d)
    arc=lambda c,r,a0,a1:[(c[0]+r*math.cos(g+a0+(a1-a0)*i/n), c[1]+r*math.sin(g+a0+(a1-a0)*i/n)) for i in range(n+1)]
    return arc(c1,r1,t1,2*math.pi-t1)+arc(c2,r2,2*math.pi-t2,t2)

def clip(poly,x0,y0,x1,y1):
    def cl(P,inside,inter):
        out=[]
        for i in range(len(P)):
            a,b=P[i-1],P[i]
            if inside(b):
                if not inside(a): out.append(inter(a,b))
                out.append(b)
            elif inside(a): out.append(inter(a,b))
        return out
    def ix(xv):  return lambda a,b:(xv, a[1]+(b[1]-a[1])*(xv-a[0])/(b[0]-a[0]))
    def iy(yv):  return lambda a,b:(a[0]+(b[0]-a[0])*(yv-a[1])/(b[1]-a[1]), yv)
    P=poly
    for ins,it in [(lambda p:p[0]>=x0,ix(x0)),(lambda p:p[0]<=x1,ix(x1)),(lambda p:p[1]>=y0,iy(y0)),(lambda p:p[1]<=y1,iy(y1))]:
        if not P: break
        P=cl(P,ins,it)
    return P
def band(x0,y0,x1,y1,hw):
    dx,dy=x1-x0,y1-y0; l=math.hypot(dx,dy); nx,ny=-dy/l,dx/l
    return [(x0+nx*hw,y0+ny*hw),(x1+nx*hw,y1+ny*hw),(x1-nx*hw,y1-ny*hw),(x0-nx*hw,y0-ny*hw)]
class Field(list):
    """Points that belong to the cloth itself (Union Flag canton): emblem.settle() leaves them on the wave."""


def ujack(x0,y0,w,h):
    mx,my=x0+w/2,y0+h/2; out=[]
    def C(p,fill):
        q=clip(p,x0,y0,x0+w,y0+h)
        if len(q)>2: out.append((Field(dens(q,2.0)),fill,None))
    out.append((Field(rect(x0,y0,x0+w,y0+h)),"navy",None))
    dirs=[(-1,-1),(1,-1),(1,1),(-1,1)]
    ext=lambda dx,dy:(mx+dx*300,my+dy*300*h/w)
    for dx,dy in dirs: C(band(mx,my,*ext(dx,dy),0.1*h),"pearl")
    for dx,dy in dirs:
        vx,vy=dx*w/2,dy*h/2; l=math.hypot(vx,vy); nx,ny=-vy/l,vx/l; off=-0.033*h
        ex,ey=ext(dx,dy)
        C(band(mx+nx*off,my+ny*off,ex+nx*off,ey+ny*off,0.033*h),"red")
    def cross(wd,fill):
        C([(x0,my-wd/2),(x0+w,my-wd/2),(x0+w,my+wd/2),(x0,my+wd/2)],fill)
        C([(mx-wd/2,y0),(mx+wd/2,y0),(mx+wd/2,y0+h),(mx-wd/2,y0+h)],fill)
    cross(0.30*h,"pearl"); cross(0.17*h,"red")
    return out

def hband(i,fill,n=3):
    h=H/n; a=Y0+i*h-(8 if i==0 else 0); b=Y0+(i+1)*h+(8 if i==n-1 else 0)
    return (rect(0,a,130,b),fill,None)
def vband(i,fill,n=3):
    w=W/n; a=X0+i*w-(8 if i==0 else 0); b=X0+(i+1)*w+(8 if i==n-1 else 0)
    return (rect(a,0,b,130),fill,None)
def ell(x,y,rx,ry,rot=0,n=40):
    c,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    return [(x+rx*math.cos(2*math.pi*i/n)*c-ry*math.sin(2*math.pi*i/n)*s_, y+rx*math.cos(2*math.pi*i/n)*s_+ry*math.sin(2*math.pi*i/n)*c) for i in range(n)]
fx=lambda f:X0+W*f
fy=lambda f:Y0+H*f

def cr(pts,n=8):
    out=[]; P=[pts[0]]+pts+[pts[-1]]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for k in range(n):
            t_=k/n
            out.append(tuple(0.5*((2*p1[j])+(-p0[j]+p2[j])*t_+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t_**2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t_**3) for j in (0,1)))
    out.append(pts[-1]); return out

def shield_pts(cx, cy, w, h, n=7):
    """Heater shield: flat top, straight sides to half height, curved point."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    ys = y0 + 0.50 * h
    right = []
    for i in range(n + 1):
        t = i / n
        right.append(((1 - t) ** 2 * x1 + 2 * (1 - t) * t * x1 + t * t * cx,
                      (1 - t) ** 2 * ys + 2 * (1 - t) * t * (ys + 0.34 * h) + t * t * y1))
    left = [(2 * cx - x, y) for x, y in right[::-1]]
    return dens([(x0, y0), (x1, y0)] + right + left, 1.5)


# Flags that are one and the same in reality. Every stem takes its layers here (Spain: heraldry.spain_flag) and is written by
# build(): the lane B writer draws the hem slightly differently, so sharing the layers alone does not give the same pixels.
TWINS = {
    "1f1eb-1f1f7", "1f1ec-1f1eb", "1f1ec-1f1f5", "1f1e8-1f1f5", "1f1f2-1f1eb", "1f1f7-1f1ea", "1f1fe-1f1f9",
    "1f1f3-1f1f1", "1f1e7-1f1f6",
    "1f1f3-1f1f4", "1f1f8-1f1ef", "1f1e7-1f1fb",
    "1f1ea-1f1f8", "1f1ea-1f1e6",
    "1f1e6-1f1fa", "1f1ed-1f1f2",
    "1f1fa-1f1f8", "1f1fa-1f1f2",
}


def france_flag():
    return [vband(0, "cobalt"), vband(2, "red")]


def netherlands_flag():
    return [hband(0, "red"), hband(2, "cobalt")]


def norway_flag():
    cx, cy = fx(8 / 22), fy(0.5)
    return [layer for w, key in ((18, "pearl"), (9, "cobalt"))
            for layer in ((rect(0, cy - w / 2, 130, cy + w / 2), key, None), (rect(cx - w / 2, 0, cx + w / 2, 130), key, None))]


def australia_flag():
    L = ujack(X0, Y0, W / 2, H / 2)
    L.append((sun(fx(0.25), fy(0.75), 11, 7, 0.5), "pearl", ("pearl", 0.6)))
    for x, y in [(0.75, 1 / 6), (0.625, 0.4375), (0.861, 0.371), (0.75, 5 / 6)]:
        L.append((sun(fx(x), fy(y), 5.3, 7, 0.5), "pearl", ("pearl", 0.5)))
    L.append((star(fx(0.80), fy(0.542), 2.9), "pearl", ("pearl", 0.4)))
    return L


def us_flag():
    L = [hband(i, "red", 13) for i in range(0, 13, 2)]
    cw, ch = 46.4, 7 * H / 13
    L.append((rect(0, 0, X0 + cw, Y0 + ch), "navy", None))
    for r in range(5):
        n = 3 if r % 2 == 0 else 2
        for c in range(n):
            L.append((star(X0 + cw * (0.22 + 0.28 * c + (0 if n == 3 else 0.14)), Y0 + ch * (0.17 + 0.165 * r), 3.5), "pearl", ("pearl", 0.5)))
    return L


def bands_beside_triangle(ax, top, bottom):
    """Two half bands that stop just under a hoist triangle with its apex at `ax`: running on to the hoist they show there as a hairline."""
    cy, over = Y0 + H / 2, 14
    a, e = ax - 2.6, X0 + W + over
    rise = (a - X0 + over) * (H / 2) / (ax - X0)
    # the top band runs 0.8px under the bottom one, or the white base shows between them
    half = lambda sg, y: dens([(a, y), (X0 - over, cy + sg * rise), (X0 - over, cy + sg * (H / 2 + over)), (e, cy + sg * (H / 2 + over)), (e, y)], 4)
    return [(half(sg, y), key, None) for sg, y, key in ((-1, cy + 0.8, top), (1, cy, bottom)) if key]
