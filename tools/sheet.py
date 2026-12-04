import sys,os
from PIL import Image,ImageDraw,ImageFont
fr,vid,start,end,step,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
cols=8; W,H=240,135
ts=list(range(start,end+1,step))
ts=[t for t in ts if os.path.exists(f"{fr}/{vid}/{t+1:05d}.jpg")]
rows=(len(ts)+cols-1)//cols
img=Image.new('RGB',(cols*W,rows*H),'black')
d=ImageDraw.Draw(img)
try: font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',22)
except: font=ImageFont.load_default()
for i,t in enumerate(ts):
    im=Image.open(f"{fr}/{vid}/{t+1:05d}.jpg")
    x,y=(i%cols)*W,(i//cols)*H
    img.paste(im,(x,y))
    lab=f"{t//60}:{t%60:02d}"
    d.rectangle([x,y,x+62,y+26],fill='black')
    d.text((x+3,y+1),lab,fill='yellow',font=font)
img.save(out,quality=70)
