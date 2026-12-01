from PIL import Image, ImageFilter
import numpy as np, potrace
im=Image.open("tas-logo.png").convert("RGB")
X0,Y0,X1,Y1=0,30,320,128
src=im.crop((X0,Y0,X1,Y1)); W0,H0=src.size
S=8
big=np.asarray(src.resize((W0*S,H0*S),Image.BICUBIC).filter(ImageFilter.GaussianBlur(S*0.35))).astype(float)
r,g,b=big[...,0],big[...,1],big[...,2]
lum=0.299*r+0.587*g+0.114*b
greenish=(g-np.maximum(r,b)>10)
dark=(lum<110)&~greenish
# swoosh+circle: any green tint (the fade included) -> solid, like the sign
grn=greenish&(lum<245)
# white inside the circle = clover: fill holes of the green circle region
def clean(m,o=0,c=0):
  im=Image.fromarray((m*255).astype(np.uint8))
  if c: im=im.filter(ImageFilter.MaxFilter(c)).filter(ImageFilter.MinFilter(c))
  if o: im=im.filter(ImageFilter.MinFilter(o)).filter(ImageFilter.MaxFilter(o))
  return np.asarray(im)>127
def d_of(mask,turd):
  pl=potrace.Bitmap(~mask).trace(turdsize=turd,alphamax=1.0,opticurve=True,opttolerance=0.4)
  f=lambda p:f"{p.x/S:.2f} {p.y/S:.2f}"; o=[]
  for cu in pl:
    o.append("M"+f(cu.start_point))
    for s in cu.segments:
      o.append(("L"+f(s.c)+"L"+f(s.end_point)) if s.is_corner else ("C"+f(s.c1)+" "+f(s.c2)+" "+f(s.end_point)))
    o.append("Z")
  return "".join(o)
gm=clean(grn,o=5,c=5)
dg=d_of(gm,300)
# clover = non-green, non-dark area enclosed by the badge: flood the background from the corner, keep what is left
from collections import deque
free=(~gm)&(~dark)
small=np.asarray(Image.fromarray(free.astype(np.uint8)*255).resize((W0*2,H0*2),Image.NEAREST))>127
h,w=small.shape; seen=np.zeros_like(small); q=deque()
for x in range(w):
  for y in (0,h-1):
    if small[y,x] and not seen[y,x]: seen[y,x]=True; q.append((y,x))
for y in range(h):
  for x in (0,w-1):
    if small[y,x] and not seen[y,x]: seen[y,x]=True; q.append((y,x))
while q:
  y,x=q.popleft()
  for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
    yy,xx=y+dy,x+dx
    if 0<=yy<h and 0<=xx<w and small[yy,xx] and not seen[yy,xx]: seen[yy,xx]=True; q.append((yy,xx))
encs=small&~seen
enc=np.asarray(Image.fromarray(encs.astype(np.uint8)*255).resize((W0*S,H0*S),Image.NEAREST))>127
# keep only the badge area (left 120 px of the logo)
enc[:, int(120*S):]=False
dw=d_of(clean(enc,o=3),300)
dd=d_of(clean(dark,c=3),40)
def svg(G,D):
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W0} {H0}"><path fill="#ffffff" d="{dw}"/><path fill="{G}" fill-rule="evenodd" d="{dg}"/><path fill="{D}" fill-rule="evenodd" d="{dd}"/></svg>'
open("tl.svg","w").write(svg("#1d8c5a","#23262b"))
open("tl-light.svg","w").write(svg("#56c48a","#f7f6f2"))
open("pv.html","w").write('<body style="margin:0;padding:20px;background:#f7f6f2"><img src="tl.svg" style="width:1000px;display:block"><img src="tl.svg" style="width:220px;display:block;margin:20px 0"><img src="../_pv/orig.png" style="width:1000px;display:block"><div style="background:#0f2a1c;padding:20px"><img src="tl-light.svg" style="width:400px"></div></body>')
print(W0,H0,len(dg),len(dd))
