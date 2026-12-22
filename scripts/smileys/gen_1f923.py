"""Generates src/01-smileys-emotion/1f923.svg (Rolling on the Floor Laughing)."""
import math, os
CP="1f923"; P=f"s{CP}"
TILT=-20.0
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","src","regular","01-smileys-emotion",f"{CP}.svg")
def rot(x,y,deg=TILT,c=(64,64)):
    a=math.radians(deg); dx,dy=x-c[0],y-c[1]
    return (c[0]+dx*math.cos(a)-dy*math.sin(a), c[1]+dx*math.sin(a)+dy*math.cos(a))
def f(v): return f"{v:.2f}"
def seg_poly(a,b,h):
    dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy); nx,ny=-dy/l*h,dx/l*h
    return "M "+" L ".join(f"{f(x)} {f(y)}" for x,y in [(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny),(b[0]-nx,b[1]-ny),(a[0]-nx,a[1]-ny)])+" Z"
def chevron_clip(id_,pts,sw):
    return f'    <mask id="{P}-{id_}" maskUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">\n      <path d="{pl(pts)}" fill="none" stroke="#FFFFFF" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" />\n    </mask>\n'
def pl(pts,dx=0,dy=0): return "M "+" L ".join(f"{f(x+dx)} {f(y+dy)}" for x,y in pts)
SW=7.0
eyeL=[(33,44),(50,55),(33,66)]; eyeR=[(95,44),(78,55),(95,66)]
def drop(T,d,L,r):
    l=math.hypot(*d); d=(d[0]/l,d[1]/l); n=(-d[1],d[0])
    C=(T[0]+d[0]*(L-r),T[1]+d[1]*(L-r))
    pl_=(C[0]+n[0]*r,C[1]+n[1]*r); pr=(C[0]-n[0]*r,C[1]-n[1]*r)
    k=(L-r)*0.62
    c1=(T[0]+d[0]*k+n[0]*r*0.42,T[1]+d[1]*k+n[1]*r*0.42); c2=(T[0]+d[0]*k-n[0]*r*0.42,T[1]+d[1]*k-n[1]*r*0.42)
    return (f"M {f(T[0])} {f(T[1])} Q {f(c1[0])} {f(c1[1])} {f(pl_[0])} {f(pl_[1])} "
            f"A {r} {r} 0 0 0 {f(pr[0])} {f(pr[1])} Q {f(c2[0])} {f(c2[1])} {f(T[0])} {f(T[1])} Z"), C
# tears: fly outward & down from the (rotated) outer lower tips
tL=rot(*eyeL[2]); tR=rot(*eyeR[2])
def stream(p0,p1,p2,w0,r,n=28):
    def q(t):
        a,b,c=(1-t)**2,2*t*(1-t),t*t
        return (a*p0[0]+b*p1[0]+c*p2[0],a*p0[1]+b*p1[1]+c*p2[1])
    def tan(t):
        dx=2*(1-t)*(p1[0]-p0[0])+2*t*(p2[0]-p1[0]); dy=2*(1-t)*(p1[1]-p0[1])+2*t*(p2[1]-p1[1]); l=math.hypot(dx,dy); return dx/l,dy/l
    def w(t):
        u=min(1.0,max(0.0,(t-0.45)/0.5)); return w0+(r-w0)*(u*u*(3-2*u))
    L=[];R=[]
    for k in range(n+1):
        t=k/n; c=q(t); tx,ty=tan(t); nx,ny=-ty,tx
        L.append((c[0]+nx*w(t),c[1]+ny*w(t))); R.append((c[0]-nx*w(t),c[1]-ny*w(t)))
    tx,ty=tan(1.0); nx,ny=-ty,tx
    cap=[(p2[0]+nx*r*math.cos(math.pi*k/12)+tx*r*math.sin(math.pi*k/12),p2[1]+ny*r*math.cos(math.pi*k/12)+ty*r*math.sin(math.pi*k/12)) for k in range(1,12)]
    pts=L+cap+R[::-1]
    return "M "+" L ".join(f"{f(x)} {f(y)}" for x,y in pts)+" Z", p2
# tears slip out from under the squeezed lids and stream outward-down off the cheeks (world space)
d1,C1=stream((tL[0]+1,tL[1]-1),(tL[0]-10,tL[1]+1),(tL[0]-15,tL[1]+13),1.5,5.6)
d2,C2=stream((tR[0]-1,tR[1]-1),(tR[0]+10,tR[1]+1),(tR[0]+16,tR[1]+14),1.5,5.6)
drops=[d1,d2]
dots=[]
MOUTH="M 35.5 75.5 C 35.3 73.1 37.2 71.5 39.8 71.9 Q 64.0 75.2 88.2 71.9 C 90.8 71.5 92.7 73.1 92.5 75.5 C 91.2 92.8 79.8 103.8 64.0 103.8 C 48.2 103.8 36.8 92.8 35.5 75.5 Z"
dropsvg="".join(f'<path d="{d}" />' for d in drops)+"".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" />' for x,y,r in dots)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-{CP} desc-{CP}">
  <title id="title-{CP}">Rolling on the Floor Laughing (U+1F923)</title>
  <desc id="desc-{CP}">Sillymoji rolling-on-the-floor-laughing face on a lineless circular sunset-shaded sphere, tilted in hysterics with squeezed chevron eyes, a wide open grin with white teeth and a rosy tongue, rosy cheek blush, and glossy blue tears of joy streaming from under both squeezed eyes down the cheeks.</desc>

  <defs>
    <clipPath id="{P}-clip-face">
      <circle cx="64" cy="64" r="56" />
    </clipPath>
    <clipPath id="{P}-clip-mouth">
      <path d="{MOUTH}" />
    </clipPath>
{chevron_clip("clip-eye-l",eyeL,SW)}{chevron_clip("clip-eye-r",eyeR,SW)}
    <filter id="{P}-blur-shadow" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">
      <feGaussianBlur stdDeviation="1.6" />
    </filter>
    <filter id="{P}-blur-ridge" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">
      <feGaussianBlur stdDeviation="1.15" />
    </filter>
    <filter id="{P}-blur-soft" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">
      <feGaussianBlur stdDeviation="1.1" />
    </filter>

    <radialGradient id="{P}-face-base" gradientUnits="userSpaceOnUse" cx="58" cy="46" r="76" fx="46" fy="24">
      <stop offset="0%" stop-color="#FFF587" />
      <stop offset="28%" stop-color="#FFE03D" />
      <stop offset="58%" stop-color="#FFB326" />
      <stop offset="82%" stop-color="#FF832B" />
      <stop offset="94%" stop-color="#F7645C" />
      <stop offset="100%" stop-color="#F25782" />
    </radialGradient>
    <radialGradient id="{P}-face-bounce" gradientUnits="userSpaceOnUse" cx="64" cy="122" r="44">
      <stop offset="0%" stop-color="#FF6BA6" stop-opacity="0.72" />
      <stop offset="46%" stop-color="#FF668E" stop-opacity="0.34" />
      <stop offset="100%" stop-color="#FF7D54" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="{P}-face-crown" gradientUnits="userSpaceOnUse" cx="56" cy="24" r="34">
      <stop offset="0%" stop-color="#FFFCE0" stop-opacity="0.52" />
      <stop offset="55%" stop-color="#FFF49E" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#FFE03D" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="{P}-blush" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate(0 0) scale(12 8)">
      <stop offset="0%" stop-color="#FF5E8A" stop-opacity="0.42" />
      <stop offset="100%" stop-color="#FF5E8A" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="{P}-mouth-cavity" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#26101E" />
      <stop offset="55%" stop-color="#451732" />
      <stop offset="100%" stop-color="#6B2046" />
    </linearGradient>
    <linearGradient id="{P}-teeth" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="70%" stop-color="#F6F7FC" />
      <stop offset="100%" stop-color="#DDE3F3" />
    </linearGradient>
    <radialGradient id="{P}-tongue" gradientUnits="userSpaceOnUse" cx="64" cy="96.5" r="20" fx="60" fy="93">
      <stop offset="0%" stop-color="#FF8DA8" />
      <stop offset="55%" stop-color="#FF5480" />
      <stop offset="100%" stop-color="#D1285C" />
    </radialGradient>
    <linearGradient id="{P}-tear-body" x1="20%" y1="0%" x2="80%" y2="120%">
      <stop offset="0%" stop-color="#B0F3FF" stop-opacity="0.96" />
      <stop offset="30%" stop-color="#3DBBFF" stop-opacity="0.95" />
      <stop offset="72%" stop-color="#2B6AF0" stop-opacity="0.94" />
      <stop offset="100%" stop-color="#3C46C9" stop-opacity="0.96" />
    </linearGradient>
  </defs>

  <g id="layer-face-sphere">
    <circle cx="64" cy="64" r="56" fill="url(#{P}-face-base)" />
    <g clip-path="url(#{P}-clip-face)">
      <ellipse cx="64" cy="121" rx="50" ry="22" fill="url(#{P}-face-bounce)" />
      <ellipse cx="56" cy="24" rx="34" ry="18" transform="rotate(-10 56 24)" fill="url(#{P}-face-crown)" />
    </g>
  </g>

  <!-- tears of joy, world-space so they fall/fly downward-outward regardless of tilt -->
  <g id="layer-tears">
    <g clip-path="url(#{P}-clip-face)"><g fill="#C94563" fill-opacity="0.22" filter="url(#{P}-blur-shadow)" transform="translate(1.2 1.8)">{dropsvg}</g></g>
    <g fill="url(#{P}-tear-body)">{dropsvg}</g>
    <g fill="#FFFFFF" fill-opacity="0.88">
      <ellipse cx="{f(C1[0]-1.8)}" cy="{f(C1[1]-2.2)}" rx="1.9" ry="1.1" transform="rotate(-30 {f(C1[0]-1.8)} {f(C1[1]-2.2)})" />
      <ellipse cx="{f(C2[0]-1.8)}" cy="{f(C2[1]-2.2)}" rx="1.9" ry="1.1" transform="rotate(-30 {f(C2[0]-1.8)} {f(C2[1]-2.2)})" />
    </g>
  </g>

  <!-- tilted expression: features rotate, lighting stays locked to the 315 degree key -->
  <g id="layer-features" transform="rotate({TILT} 64 64)">
    <ellipse cx="24" cy="80" rx="12" ry="8" fill="url(#{P}-blush)" transform="translate(0 0)" />
    <ellipse cx="104" cy="80" rx="12" ry="8" fill="url(#{P}-blush)" />

    <g id="layer-eyes">
      <g id="eye-left">
        <path d="{pl(eyeL,0,1.7)}" fill="none" stroke="#CC5229" stroke-opacity="0.22" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round" filter="url(#{P}-blur-shadow)" />
        <g mask="url(#{P}-clip-eye-l)">
          <path d="{pl(eyeL)}" fill="none" stroke="#3B1A2E" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round" />
          <path d="{pl(eyeL,-1.5,-0.6)}" fill="none" stroke="#8C5978" stroke-opacity="0.58" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" filter="url(#{P}-blur-ridge)" />
        </g>
      </g>
      <g id="eye-right">
        <path d="{pl(eyeR,0,1.7)}" fill="none" stroke="#CC5229" stroke-opacity="0.22" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round" filter="url(#{P}-blur-shadow)" />
        <g mask="url(#{P}-clip-eye-r)">
          <path d="{pl(eyeR)}" fill="none" stroke="#3B1A2E" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round" />
          <path d="{pl(eyeR,-1.5,-0.6)}" fill="none" stroke="#8C5978" stroke-opacity="0.58" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" filter="url(#{P}-blur-ridge)" />
        </g>
      </g>
    </g>

    <g id="layer-mouth">
      <path d="{MOUTH}" transform="translate(0 1.4)" fill="#C9483B" fill-opacity="0.16" filter="url(#{P}-blur-shadow)" />
      <path d="{MOUTH}" fill="url(#{P}-mouth-cavity)" />
      <g clip-path="url(#{P}-clip-mouth)">
        <path d="M 35.0 78.8 Q 64.0 82.0 93.0 78.8 L 93.0 81.8 Q 64.0 85.0 35.0 81.8 Z" fill="#1D0B17" fill-opacity="0.32" filter="url(#{P}-blur-soft)" />
        <path d="M 36.8 72.2 Q 64.0 75.5 91.2 72.2 L 91.0 77.0 C 90.8 78.6 89.4 79.6 87.4 79.9 Q 64.0 82.6 40.6 79.9 C 38.6 79.6 37.2 78.6 37.0 77.0 Z" fill="url(#{P}-teeth)" />
        <ellipse cx="64" cy="102.8" rx="19.5" ry="10.4" fill="url(#{P}-tongue)" />
        <path d="{MOUTH}" fill="none" stroke="#331528" stroke-width="2.6" />
      </g>
    </g>
  </g>

</svg>
'''
open(OUT,"w").write(svg)
print(C1,C2,dots)
