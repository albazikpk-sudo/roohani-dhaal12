#!/usr/bin/env python3
"""Generate all app/store icons from www/img/logo.png (the single approved brand asset)."""
import os, io
from PIL import Image, ImageDraw
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=os.path.join(ROOT,"www","img","logo.png")
logo=Image.open(SRC).convert("RGBA")
logo.thumbnail((512,512),Image.Resampling.LANCZOS)
base=Image.new("RGBA",(512,512),(11,93,59,255))
base.alpha_composite(logo,((512-logo.width)//2,(512-logo.height)//2))
res=os.path.join(ROOT,"android","app","src","main","res")
for density,px in {"mdpi":48,"hdpi":72,"xhdpi":96,"xxhdpi":144,"xxxhdpi":192}.items():
    for name in ("ic_launcher.png","ic_launcher_round.png"):
        im=base.resize((px,px),Image.Resampling.LANCZOS)
        if name.endswith("_round.png"):
            mask=Image.new("L",(px,px),0); ImageDraw.Draw(mask).ellipse((0,0,px-1,px-1),fill=255); im.putalpha(mask)
        path=os.path.join(res,"mipmap-"+density,name); os.makedirs(os.path.dirname(path),exist_ok=True); im.save(path)
# Adaptive foreground stays inside the safe zone.
fg=Image.new("RGBA",(432,432),(0,0,0,0)); mark=base.resize((264,264),Image.Resampling.LANCZOS); fg.alpha_composite(mark,((432-264)//2,(432-264)//2))
p=os.path.join(res,"drawable-nodpi","ic_launcher_foreground.png"); os.makedirs(os.path.dirname(p),exist_ok=True); fg.save(p)
os.makedirs(os.path.join(ROOT,"store-assets"),exist_ok=True); base.save(os.path.join(ROOT,"store-assets","play_store_icon_512.png"))
sp=Image.new("RGB",(1080,1920),(11,93,59)); mark=base.resize((820,820),Image.Resampling.LANCZOS); sp.paste(mark,((1080-820)//2,(1920-820)//2)); sp.save(os.path.join(ROOT,"store-assets","splash_1080x1920.png"))
print("Generated all icons from the approved www/img/logo.png")
