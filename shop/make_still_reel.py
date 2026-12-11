import subprocess, random, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS,T=1080,1920,30,10
src=Image.open('scene_akita_2.jpg').convert('RGB')
bg=src.resize((H,H)).crop(((H-W)//2,0,(H-W)//2+W,H)).filter(ImageFilter.BoxBlur(30))
bg=Image.eval(bg,lambda v:min(255,int(v*1.02+5)))
F='fonts/Yomogi-Regular.ttf'
def txt(layer,s,size,y):
    d=ImageDraw.Draw(layer);f=ImageFont.truetype(F,size)
    w=d.textlength(s,font=f);d.text(((W-w)/2,y),s,font=f,fill='white',stroke_width=4,stroke_fill=(70,50,40))
def mk(top):
    l=Image.new('RGBA',(W,H),(0,0,0,0));txt(l,top,92,300);txt(l,'秋田犬のお年玉袋',84,1620);txt(l,'minne で販売中',64,1740);return l
t1=mk('ゆき、きもちいい…');t2=mk('…もうちょっとだけ');TS=4.8
random.seed(3)
fl=[dict(x=random.uniform(0,W),y=random.uniform(-200,1080),r=random.uniform(2,6),v=random.uniform(40,110),ph=random.uniform(0,6.3),a=random.uniform(140,230)) for _ in range(140)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart','video_base/akita_reel.mp4'],stdin=subprocess.PIPE)
for n in range(FPS*T):
    t=n/FPS; z=1+0.07*(t/T); s=1254/z; cx,cy=640,600
    x0=cx-s/2;y0=cy-s/2; x0=min(max(x0,0),1254-s);y0=min(max(y0,0),1254-s)
    sq=src.resize((W,W),Image.LANCZOS,box=(x0,y0,x0+s,y0+s)).convert('RGBA')
    sn=Image.new('RGBA',(W,W),(0,0,0,0));d=ImageDraw.Draw(sn)
    for f in fl:
        y=(f['y']+f['v']*t)%1280-200; x=f['x']+18*math.sin(t*1.3+f['ph'])
        d.ellipse((x-f['r'],y-f['r'],x+f['r'],y+f['r']),fill=(255,255,255,int(f['a'])))
    sq=Image.alpha_composite(sq,sn.filter(ImageFilter.GaussianBlur(1.2)))
    fr=bg.copy().convert('RGBA');fr.paste(sq,(0,420))
    fr=Image.alpha_composite(fr,t1 if t<TS else t2)
    p.stdin.write(fr.convert('RGB').tobytes())
p.stdin.close();p.wait()
