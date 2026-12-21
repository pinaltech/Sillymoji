import os, math
os.environ['ONLY']='none'
from flags import *
os.environ.pop('ONLY')
Y1,Y2=Y0,Y0+H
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
def ujack(x0,y0,w,h):
    mx,my=x0+w/2,y0+h/2; out=[]
    def C(p,fill):
        q=clip(p,x0,y0,x0+w,y0+h)
        if len(q)>2: out.append((dens(q,2.0),fill,None))
    out.append((rect(x0,y0,x0+w,y0+h),"navy",None))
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
def sun(cx,cy,R,n,ratio,rot=0):
    p=[]
    for i in range(2*n):
        r=R if i%2==0 else R*ratio; a=math.radians(rot+180/n*i)
        p.append((cx+r*math.sin(a), cy-r*math.cos(a)))
    return dens(p,1.0)
fx=lambda f:X0+W*f; fy=lambda f:Y0+H*f
CW,CH=W/2,H/2
# Australia
L=ujack(X0,Y0,CW,CH)
L.append((sun(fx(0.25),fy(0.76),11,7,0.5),"pearl",("pearl",0.6)))
for x,y,R in [(0.76,0.13,5.4),(0.62,0.44,5.0),(0.90,0.36,5.0),(0.76,0.85,5.8)]:
    L.append((sun(fx(x),fy(y),R,7,0.5),"pearl",("pearl",0.5)))
L.append((star(fx(0.83),fy(0.62),2.7),"pearl",("pearl",0.4)))
build("1f1e6-1f1fa","Flag: Australia (U+1F1E6 U+1F1FA)","Sillymoji flag of Australia emoji: a softly waving cobalt-indigo cloth with a Union Flag canton, a large seven-pointed white Commonwealth Star and the white Southern Cross, with satin wave overlay and periwinkle hem.",
 L,["navy","red","pearl"],base="navy")
# New Zealand
L=ujack(X0,Y0,CW,CH)
for x,y in [(0.76,0.17),(0.62,0.48),(0.90,0.42),(0.76,0.84)]:
    L.append((star(fx(x),fy(y),6.0),"red",("pearl",1.6)))
build("1f1f3-1f1ff","Flag: New Zealand (U+1F1F3 U+1F1FF)","Sillymoji flag of New Zealand emoji: a softly waving cobalt-indigo cloth with a Union Flag canton and four crimson Southern Cross stars edged in pearl white, with satin wave overlay and periwinkle hem.",
 L,["navy","red","pearl"],base="navy")
# India
cx,cy=X0+W/2,Y0+H/2; r=10.2
L=[(rect(0,Y0-8,130,Y0+H/3),"saffron",None),(rect(0,Y0+2*H/3,130,Y0+H+8),"green",None),
   (circ(cx,cy,r,72),None,("navy",1.9)),(circ(cx,cy,2.3,24),"navy",None)]
for i in range(24):
    a=math.radians(15*i); L.append(([(cx+2.3*math.cos(a),cy+2.3*math.sin(a)),(cx+r*math.cos(a),cy+r*math.sin(a))],None,("navy",0.9),"o"))
build("1f1ee-1f1f3","Flag: India (U+1F1EE U+1F1F3)","Sillymoji flag of India emoji: a softly waving cloth with saffron, pearl-white and emerald horizontal stripes and a cobalt-indigo twenty-four-spoke Ashoka Chakra wheel on the white band, with satin wave overlay and periwinkle hem.",
 L,["saffron","green","navy"])
