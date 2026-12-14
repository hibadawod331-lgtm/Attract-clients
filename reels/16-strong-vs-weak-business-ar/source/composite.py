import json,sys,glob,subprocess,numpy as np
from PIL import Image
tl=json.load(open('timeline.json'));FPS=30;W,H=1080,1920;N=int(round(tl['dur']*FPS))
mp={}
for f in glob.glob('front/map_*.json'): mp.update({int(k):v for k,v in json.load(open(f)).items()})
z=np.ones(N);cur=1.0
for f in range(N):
    t=f/FPS;tg=1.13 if any(a<=t<b for a,b in tl['sec']) else 1.0
    cur+=(tg-cur)*0.2;z[f]=cur
def run(f0,f1,out):
    dec=subprocess.Popen(['ffmpeg','-v','error','-ss',str(f0/FPS),'-i','../cut.mp4','-frames:v',str(f1-f0),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    cache={}
    for f in range(f0,f1):
        raw=dec.stdout.read(W*H*3)
        if len(raw)<W*H*3: break
        im=Image.frombytes('RGB',(W,H),raw);zz=z[f]
        if zz>1.001:
            cw,ch=W/zz,H/zz;x0=(W-cw)/2;y0=min(max(H*0.33-ch/2,0),H-ch)
            im=im.resize((W,H),Image.BICUBIC,box=(x0,y0,x0+cw,y0+ch))
        im=im.convert('RGBA');fp=mp.get(f)
        if fp:
            if fp not in cache: cache={fp:Image.open(fp).convert('RGBA')}
            im.alpha_composite(cache[fp])
        enc.stdin.write(im.convert('RGB').tobytes())
    enc.stdin.close();enc.wait()
if __name__=='__main__': run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
