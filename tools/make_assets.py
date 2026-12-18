#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL) reflecting the dark premium UI."""
from PIL import Image, ImageDraw, ImageFont
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLOR = "#22d3ee"; NAME = "Golf Handicap Tracker"; N = "1738"; HERO = "scorecard"
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
def hero(d, box, t=0.0):
    x0,y0,x1,y1 = box; c = rgb(COLOR)
    if HERO=="diamond":
        cx,cy=(x0+x1)//2,(y0+y1)//2; d.polygon([(cx,y0),(x1,cy),(cx,y1),(x0,cy)], outline=c, width=6)
        for px,py in [(cx,y0),(x1,cy),(cx,y1),(x0,cy)]: d.ellipse([px-12,py-12,px+12,py+12], fill=c)
        d.ellipse([cx-14,cy-14,cx+14,cy+14], fill=(255,255,255))
    elif HERO=="fairway":
        pts=[(x0+i*(x1-x0)//24, int((y0+y1)/2 + ((i*37)%90-45))) for i in range(25)]
        d.line(pts, fill=c, width=34, joint="curve"); d.line(pts, fill=(255,255,255), width=3)
        d.ellipse([x1-16,y0+30,x1+16,y0+62], fill=c)
    elif HERO=="scorecard":
        for i in range(9):
            bx=x0+i*(x1-x0)//9; h=int((y1-y0)*(0.45+0.06*((i*3)%7)))
            d.rounded_rectangle([bx+5,y1-h,bx+(x1-x0)//9-5,y1], 10, fill=c if i%2 else (60,80,105))
            d.text((bx+16,y0), str(i+1), fill=(200,215,235), font=font(26))
    elif HERO=="table":
        d.rounded_rectangle(box, 18, outline=c, width=6); cx=(x0+x1)//2
        d.line([cx,y0-16,cx,y1+16], fill=(255,255,255), width=7)
        d.line([x0,(y0+y1)//2,x1,(y0+y1)//2], fill=c, width=3)
        d.arc([x0+40,y0-70,x1-40,y1+40], 180, 350, fill=c, width=5)
        bx=int(x0+(x1-x0)*t); d.ellipse([bx-13,y0+40,bx+13,y0+66], fill=(255,255,255))
    else:
        d.rounded_rectangle(box, 14, outline=c, width=6); cx,cy=(x0+x1)//2,(y0+y1)//2
        d.line([cx,y0,cx,y1], fill=(255,255,255), width=5)
        for px,py in [(x0+50,y0+45),(cx,y0+35),(x1-50,y0+45),(x0+50,y1-45),(cx,y1-35),(x1-50,y1-45)]:
            d.line([cx,cy,px,py], fill=c, width=3); d.ellipse([px-19,py-19,px+19,py+19], fill=c)
        d.ellipse([cx-13,cy-13,cx+13,cy+13], fill=(255,255,255))
def frame(t=0.0, bars=1.0):
    img = Image.new("RGB",(1200,750),(10,14,20)); d=ImageDraw.Draw(img); c=rgb(COLOR)
    d.ellipse([880,-260,1420,280], fill=tuple(v//4 for v in c))
    d.rounded_rectangle([48,44,230,96],26,fill=c); d.text((76,58),"ARA "+N,fill=(16,19,26),font=font(30))
    d.text((48,116),NAME,fill=(232,238,246),font=font(46))
    d.text((48,176),"local-first - 127.0.0.1 - EN/PT/ES",fill=(169,184,202),font=font(26))
    d.rounded_rectangle([48,228,1152,540],26,fill=(22,29,40),outline=(52,66,84),width=2)
    hero(d,(110,268,1090,500),t)
    for i,(lab,val) in enumerate([('Handicap', '12.1'), ('Rounds', '10'), ('Trend', '-0.6')]):
        x=48+i*376; d.rounded_rectangle([x,568,x+352,696],22,fill=(22,29,40),outline=c,width=2)
        d.text((x+24,588),lab,fill=(169,184,202),font=font(24))
        d.text((x+24,622),val,fill=c,font=font(46))
        d.rectangle([x+24,680,x+24+int(300*bars*(0.5+0.16*i)),688],fill=c)
    return img
os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
frame(0.65,1.0).save(os.path.join(ROOT,"assets","print.png"))
frames=[frame(i/11, (i+1)/12) for i in range(12)]
frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=140,loop=0)
print("assets ok")
