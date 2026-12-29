import sys,base64,subprocess,cv2,numpy as np
from playwright.sync_api import sync_playwright
def go(times,cb):
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e));g.goto(__import__('pathlib').Path('film.html').resolve().as_uri());g.evaluate('ready')
        for t in times:cb(base64.b64decode(g.evaluate('t=>frame(t)',t).split(',',1)[1]))
        b.close()
if sys.argv[1]=='o':
    x,y,w,h=map(int,sys.argv[4].split(','));go([float(sys.argv[2])],lambda j:cv2.imwrite(sys.argv[3],cv2.imdecode(np.frombuffer(j,np.uint8),1)[y:y+h,x:x+w]))
elif sys.argv[1]=='s':
    ts=[float(x) for x in sys.argv[2].split(',')];L=[];go(ts,lambda j:L.append(cv2.resize(cv2.imdecode(np.frombuffer(j,np.uint8),1),(640,360),interpolation=cv2.INTER_AREA)))
    while len(L)%3:L.append(np.zeros_like(L[0]))
    cv2.imwrite(sys.argv[3],np.vstack([np.hstack(L[i:i+3]) for i in range(0,len(L),3)]))
else:
    a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    n=[0];pre=min(a,14);
    def w(j):
        n[0]+=1
        if n[0]>pre:f.stdin.write(j)
    go([i/24 for i in range(a-pre,b)],w);f.stdin.close();f.wait()
