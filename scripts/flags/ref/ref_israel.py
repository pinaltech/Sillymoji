import math, sys
A=6.0; X0=6.0; W=116.0; Y0=28.0; H=72.0
def warp(x,y):
    return (x, y - A*math.sin(2*math.pi*(x-X0)/W))
def pts_to_path(pts, close=True):
    s="M "+" L ".join(f"{x:.2f} {y:.2f}" for x,y in (warp(*p) for p in pts))
    return s+(" Z" if close else "")
def densify(poly, step=2.0, closed=True):
    out=[]; n=len(poly)
    rng=range(n if closed else n-1)
    for i in rng:
        a=poly[i]; b=poly[(i+1)%n]
        d=math.dist(a,b); k=max(1,int(d/step))
        for j in range(k): out.append((a[0]+(b[0]-a[0])*j/k, a[1]+(b[1]-a[1])*j/k))
    return out
def rrect(x,y,w,h,r,step=2.0):
    pts=[]
    corners=[(x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)]
    for cx,cy,a0 in corners:
        for i in range(0,10):
            a=math.radians(a0+90*i/9); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    # densify straight edges
    return densify(pts,step)
def rect(x0,y0,x1,y1):
    return densify([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
body=pts_to_path(rrect(X0,Y0,W,H,8))
# stripes: clipped to body, can be plain rect
s_top=pts_to_path(rect(0,34.5,128,46.5)); s_bot=pts_to_path(rect(0,81.5,128,93.5))
cx,cy,R=64,64,22.5
def tri(rot):
    return [(cx+R*math.sin(math.radians(rot+120*i)), cy-R*math.cos(math.radians(rot+120*i))) for i in range(3)]
t1=pts_to_path(densify(tri(0),1.5)); t2=pts_to_path(densify(tri(180),1.5))
# hem inset path (inset by 0.75)
hem=pts_to_path(rrect(X0+0.75,Y0+0.75,W-1.5,H-1.5,7.25))
# shadow path
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-labelledby="title-1f1ee-1f1f1 desc-1f1ee-1f1f1">
  <title id="title-1f1ee-1f1f1">Flag: Israel (U+1F1EE U+1F1F1)</title>
  <desc id="desc-1f1ee-1f1f1">Sillymoji flag of Israel emoji: a lineless softly waving pearl-white cloth with two cobalt sky-gradient horizontal stripes and a bold rounded cobalt Star of David, finished with a satin wave overlay and a periwinkle inner hem so the white field holds on light backgrounds.</desc>

  <defs>
    <clipPath id="s1f1ee-1f1f1-clip-cloth">
      <path d="{body}" />
    </clipPath>

    <clipPath id="s1f1ee-1f1f1-clip-guard">
      <rect x="4" y="4" width="120" height="120" />
    </clipPath>

    <filter id="s1f1ee-1f1f1-blur-shadow" filterUnits="userSpaceOnUse" x="0" y="0" width="128" height="128">
      <feGaussianBlur stdDeviation="1.6" />
    </filter>

    <!-- White cloth: pearl-lit upper-left, alabaster body, periwinkle hem lower-right -->
    <radialGradient id="s1f1ee-1f1f1-cloth-base" gradientUnits="userSpaceOnUse" cx="58" cy="46" r="84" fx="38" fy="30">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="30%" stop-color="#FAF9FF" />
      <stop offset="62%" stop-color="#E9EBF6" />
      <stop offset="88%" stop-color="#C5CCE6" />
      <stop offset="100%" stop-color="#A7B2DB" />
    </radialGradient>

    <!-- Blue family: sky -> cobalt -> indigo on a 135deg axis across the cloth -->
    <linearGradient id="s1f1ee-1f1f1-blue" gradientUnits="userSpaceOnUse" x1="14" y1="30" x2="114" y2="98">
      <stop offset="0%" stop-color="#2EA6FF" />
      <stop offset="34%" stop-color="#2B72F6" />
      <stop offset="72%" stop-color="#2B62F0" />
      <stop offset="100%" stop-color="#2D32A6" />
    </linearGradient>

    <radialGradient id="s1f1ee-1f1f1-bounce" gradientUnits="userSpaceOnUse" cx="64" cy="110" r="52">
      <stop offset="0%" stop-color="#858FFF" stop-opacity="0.55" />
      <stop offset="55%" stop-color="#9CA8FF" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#9CA8FF" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="s1f1ee-1f1f1-satin" gradientUnits="userSpaceOnUse" x1="6" y1="0" x2="122" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.10" />
      <stop offset="14%" stop-color="#FFFFFF" stop-opacity="0.22" />
      <stop offset="36%" stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset="64%" stop-color="#2B1840" stop-opacity="0" />
      <stop offset="86%" stop-color="#2B1840" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#2B1840" stop-opacity="0.08" />
    </linearGradient>
  </defs>

  <!-- Warm-cool contact shadow under cloth (down-right of 315 deg key) -->
  <g id="layer-shadow" clip-path="url(#s1f1ee-1f1f1-clip-guard)">
    <path d="{body}" transform="translate(1.2 1.8)" fill="#7E88B5" fill-opacity="0.22" filter="url(#s1f1ee-1f1f1-blur-shadow)" />
  </g>

  <g id="layer-cloth" clip-path="url(#s1f1ee-1f1f1-clip-cloth)">
    <path d="{body}" fill="url(#s1f1ee-1f1f1-cloth-base)" />
    <path d="{s_top}" fill="url(#s1f1ee-1f1f1-blue)" />
    <path d="{s_bot}" fill="url(#s1f1ee-1f1f1-blue)" />
    <g fill="none" stroke="url(#s1f1ee-1f1f1-blue)" stroke-width="4.6" stroke-linejoin="round">
      <path d="{t1}" />
      <path d="{t2}" />
    </g>
    <path d="{body}" fill="url(#s1f1ee-1f1f1-bounce)" />
    <path d="{body}" fill="url(#s1f1ee-1f1f1-satin)" />
    <path d="{hem}" fill="none" stroke="#A7B2DB" stroke-opacity="0.24" stroke-width="1.5" />
  </g>
</svg>
'''
open(sys.argv[1],"w").write(svg)
