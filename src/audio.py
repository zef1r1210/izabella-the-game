import numpy as np,wave
sr=44100;D=119.813;N=int(sr*D);A=np.zeros((2,N+sr*2));rng=np.random.default_rng(2)
B=60/144;m=lambda n:440*2**((n-69)/12);T=lambda d:np.arange(int(sr*d))/sr
def put(t,x,g,pan=0):
    i=int(t*sr)
    if i<0 or i>=N:return
    A[0,i:i+len(x)]+=g*(1-max(0,pan))*x;A[1,i:i+len(x)]+=g*(1+min(0,pan))*x
C={}
def sq(n,d,du=.5,vib=0):
    k=(n,round(d,3),du,vib)
    if k not in C:
        t=T(d);f=m(n)*(1+vib*.006*np.sin(2*np.pi*6*t)*np.minimum(1,t*6));ph=np.cumsum(np.full(len(t),1)*f)/sr;x=np.zeros(len(t));f0=m(n)
        for h in range(1,int(min(14,7500/f0))+1):x+=2*np.sin(np.pi*h*du)/(np.pi*h)*np.cos(2*np.pi*h*ph)
        C[k]=x*np.minimum(1,t*300)*np.exp(-t*2.6/max(d,.2)*.6)*np.minimum(1,(d-t)*90)
    return C[k]
def tri(n,d):
    k=('t',n,round(d,3))
    if k not in C:
        t=T(d);p=(m(n)*t)%1;C[k]=(4*np.abs(p-.5)-1)*np.minimum(1,t*300)*np.minimum(1,(d-t)*70)
    return C[k]
def pluck(n,d=.5):
    k=('p',n)
    if k not in C:
        L=int(sr/m(n));b=rng.uniform(-1,1,L);M=int(sr*d);o=np.zeros(M);o[:L]=b
        for s in range(L,M,L):
            p=o[s-L:s];q=.5*(p+np.roll(p,1))*.994;o[s:s+L]=q[:M-s]
        C[k]=o*np.linspace(1,0,M)**.3
    return C[k]
t=T(.3);kick=np.sin(2*np.pi*(48*t+110*(1-np.exp(-t*32))/32))*np.exp(-t*10)
def nz(d,k,lp=0):
    x=rng.normal(size=int(sr*d));x=np.diff(x,prepend=0) if not lp else np.convolve(x,np.ones(lp)/lp,'same')*2;return x*np.exp(-T(d)*k)
sn=nz(.2,20)*.6+.5*np.sin(2*np.pi*190*T(.2))*np.exp(-T(.2)*24);hat=nz(.045,95);oh=nz(.16,24);clap=nz(.14,30,3)
def tom(f):t=T(.28);return np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*20))/20))*np.exp(-t*11)
# C G Am F | C G F G
CH=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69)),(48,(60,64,67)),(43,(59,62,67)),(41,(60,65,69)),(43,(59,62,67))]
M1=[[(0,76),(1,79),(1.5,79),(2,81),(3,79)],[(0,74),(.5,76),(1,74),(2,71),(3,67)],[(0,72),(1,76),(1.5,76),(2,79),(3,76)],[(0,77),(.5,76),(1,74),(1.5,72),(2,74),(3,76)],
[(0,76),(1,79),(1.5,79),(2,84),(3,83)],[(0,83),(.5,81),(1,79),(2,74),(3,79)],[(0,77),(.5,79),(1,81),(1.5,79),(2,77),(2.5,76),(3,74)],[(0,74),(1,71),(1.5,74),(2,79)]]
# dance: minor folk-like, original
CD=[(45,(57,60,64)),(43,(55,59,62)),(41,(57,60,65)),(40,(56,59,64))]
M2=[[(0,81),(.5,80),(.75,81),(1,84),(1.5,83),(2,81),(2.5,79),(3,76)],[(0,79),(.5,78),(.75,79),(1,83),(1.5,81),(2,79),(2.5,77),(3,74)],[(0,77),(.5,76),(.75,77),(1,81),(1.5,79),(2,77),(2.5,76),(3,72)],[(0,76),(.5,77),(1,80),(1.5,83),(2,84),(2.5,83),(3,80),(3.5,83)]]
import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto(__import__('pathlib').Path('film.html').resolve().as_uri());PT=g.evaluate('PT');PHO=g.evaluate('PH.map(q=>q[6])');b.close()
PHT=0;SCH=json.load(open('sched.json'));Q={q['id']:q for q in SCH}
def W(x):
    for s in PT:
        if s['p'] and s['p'][0][1]<=x<=s['p'][-1][1]:return float(np.interp(x,[q[1] for q in s['p']],[q[0] for q in s['p']]))
    return -9
SEQ=['in','bi','cl','co','ro','ak','fr','bu','ha','inn','ok','re','la','da','ba','fa','ki','fi']
def mode(t):
    i=max(k for k,s in enumerate(PT) if s['a']<=max(t,0));z=SEQ[i]
    if z=='in':return'in' if t<Q['a2']['t0'] else 'lt' if t<Q['a5']['t0'] else 'full' if t<Q['a6']['t1'] else 'st'
    if z=='cl':return'soft' if t<Q['b6']['t0'] else 'full'
    if z=='ha':return'full' if t<Q['d2']['seg'][1][0] else 'none'
    if z=='inn':return'dark' if t<Q['d5']['t0']-.1 else 'st'
    if z=='la':return'sneak' if t<Q['e2']['t0']-.1 else 'st'
    if z=='fi':return'full' if t<Q['g1']['t0']-.25 else 'none' if t<Q['f2']['t0'] else 'big' if t<Q['f3']['t1']+1.1 else 'none'
    return dict(bi='full',co='code',ro='road',ak='road',fr='big',bu='full',ok='big',re='code',da='dance',ba='big',fa='big',ki='soft' if t<Q['e8']['t0'] else 'full')[z]
for bar in range(int(D/(4*B))+1):
    b0=bar*4*B
    for s in range(16):
        t=b0+s*B/4;z=mode(t+1e-6)
        if z in('none','st'):continue
        if z=='dance':
            r,ch=CD[bar%4]
            if s in(0,6,8,14):put(t,kick,.8)
            if s in(4,12):put(t,sn,.32)
            if s in(3,7,10,11,15):put(t,tom(150 if s%2 else 210),.35,.2)
            put(t,hat,.09 if s%2 else .13,-.3)
            if s%2==0:put(t,tri(r-12+(12 if s%4 else 0),B*.42),.42);[put(t,pluck(c+12),.22,(-.4,0,.4)[i]) for i,c in enumerate(ch)]
            for p,n in M2[bar%4]:
                if abs(p*4-s)<.01:put(t,sq(n,B*.45,.25),.26,.1);put(t+.09,sq(n,B*.45,.25),.09,-.6);put(t,pluck(n),.35,-.1)
            continue
        r,ch=CH[bar%8];full=z in('full','big','road')
        if z=='dark':
            if s%2==0:put(t,sq((57,60,64,68)[(s//2)%4]+(12 if bar%2 else 0),B*.4,.125),.13,(-.5,.5)[s//2%2])
            if s%8==0:put(t,tri(33,B*1.6),.4)
            if s%4==2:put(t,hat,.07)
            continue
        if z=='sneak':
            if s in(0,6,10):put(t,tri((33,36,38,40)[bar%4]+(3 if s==6 else 0),B*.4),.5)
            if s in(4,12):put(t,clap,.25)
            if s in(2,8,14):put(t,pluck(69+(s%5)),.35,.3)
            continue
        if z=='code':
            put(t,sq(ch[s%3]+12*(1+(s//3)%2),B*.22,.25),.11,(-.5,.5)[s%2])
            if s%4==0:put(t,kick,.45);put(t,tri(r-12,B*.8),.35)
            if s%4==2:put(t,hat,.12)
        if z in('in','lt','soft'):
            if s%2==0:put(t,pluck(ch[(s//2)%3]+12),.42,(-.4,0,.4)[(s//2)%3])
            if s%8==0:put(t,tri(r-12,B*1.6),.33)
            if z!='in':
                if s%4==0:put(t,kick,.35)
                if s%4==2:put(t,hat,.1)
        if full:
            if s%4==0:put(t,kick,.72)
            if s in(4,12):put(t,sn,.34);put(t,clap,.3)
            if s%4==2:put(t,oh,.11,.25)
            elif s%2==1:put(t,hat,.05,-.25)
            put(t,tri(r-12+(12 if s%4==2 else 0),B*.22),.4) if s%2==0 or z=='big' else None
            if s%2==0 and s%4:[put(t,sq(c+(12 if z=='big' else 0),B*.2,.5),.055,(-.5,0,.5)[i]) for i,c in enumerate(ch)]
            if z in('big','road'):put(t,sq(ch[s%3]+24,B*.2,.125),.05,(-.7,.7)[s%2])
        if z!='in':
            for p,n in M1[bar%8]:
                if abs(p*4-s)<.01:
                    k=.22 if full else .13;put(t,sq(n,B*(.8 if p%1==0 else .42),.25,1),k,.08);put(t+B*.75,sq(n,B*.4,.25),k*.22,-.7)
                    if z=='big':put(t,sq(n+12,B*.5,.5),.06,.5)
def seq(t,ns,dt=.07,g=.2,d=.12):
    for i,n in enumerate(ns):put(t+i*dt,sq(n,d,.5),g)
def up(t):seq(t,(72,79,84),.05,.16,.09)
def sweep(a,b,d,g=.25,c=0):
    t=T(d);ph=np.cumsum(a+(b-a)*t/d)/sr;return np.sign(np.sin(2*np.pi*ph))*np.minimum(1,(d-t)*30)*.6
Z=Q;st=lambda k,i:Q[k]['seg'][i][0]
re_ph=PHO
for t in[Z['a2']['t0']-.55,Z['a4']['t0']+.3]:up(t)
for q in PT[1:]:
    put(q['a']-.35,nz(.8,1.5,6)*np.linspace(.1,1,int(sr*.8)),.2)
for k in('b1','b4','c1','c3','c5','c6','d1','h1','e1','e6'):seq(Q[k]['t0']-.1,(76,83),.08,.13)
t0=Z['a5']['t0'];seq(t0,(60,64,67,72,76,79,84),.07,.16);put(t0+.6,nz(.7,5),.2);seq(Z['a6']['t1'],(84,91,96),.06,.2,.12)
for i in range(6):put(W(16)+i*.2,sq(79+i%3*2,.07,.25),.1)
seq(st('b5',1),(60,67,72),.05,.2);seq(st('b5',2),(64,71,76),.05,.2);seq(Z['b6']['t0'],(72,76,79,84,88,91),.09,.15,.2)
for i in range(6):put(W(35.5+i*.36),sq((72,74,76,79,81,84)[i],.18,.5),.17)
for i in range(4):up(W(38.5+i*.5))
fz=st('d2',1);put(fz,sweep(500,40,.7),.32);put(fz,nz(.4,8),.25);put(Z['d3']['t1']-.3,sweep(200,1500,.6),.13)
for i in range(4):put(W(63.7+i*.55),nz(.05,60),.3)
t0=Z['d5']['t1']+.1;seq(t0,(60,64,67,72,76,79,84,88),.05,.2,.16);put(Z['d6']['t0']-.35,nz(.7,5),.3)
FX=[2.9]
for k in re_ph:put(k-.02,nz(.03,60),.45);put(k,nz(.22,14,3),.3)
u=st('h1',1)
for i in range(26):put(u-.6+i*.07,pluck(76+(i*5)%12,.12),.13,(-.5,.5)[i%2])
seq(u+2.2,(60,64,67,72,76),.06,.16)
for i in range(5):put(Z['h2']['t0']+.35+i*.2,sq((84,84,76,84,84)[i],.1,.5),.13)
seq(Z['h2']['t0']+1.6,(79,84,91),.07,.18)
for t in[73.9,74.6,75.2,75.9]:put(W(t),sq(50,.12,.5),.2);put(W(t),clap,.35)
t0=Z['e2']['t0'];put(t0,sweep(120,900,.18),.2);seq(t0+.2,(67,55),.13,.25,.2)
seq(Z['e5']['t1']-.7,(72,76,79,84),.09,.2,.2);seq(Z['e8']['t0'],(72,74,76,79,81,84,86,88),.07,.14,.2)
t0=Z['f2']['t0'];seq(t0,(72,76,79,84,88),.06,.22,.2);put(t0,nz(.8,4),.25)
for i in range(17):put(Z['f3']['t0']-.2+i*.05,nz(.03,60),.2)
E_=Z['f3']['t1']+1.1
for i,n in enumerate((48,60,64,67,72,76,79,84)):put(E_+i*.02,sq(n,1.2,.5,1),.09,(-.5,.5)[i%2]);put(E_,pluck(min(n,72)),.3)
# voice
import subprocess
V=np.zeros(N)
for f in 'abcdefgh':
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'../voice/{f}.wav','-af','atempo=1.04','-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    x/=np.sqrt(np.mean(x[np.abs(x)>.03]**2))+1e-9
    for q in SCH:
        if q['f']!=f:continue
        for a,b,c in q['seg']:
            y=x[max(0,int((b-.03)/1.04*sr)):int((c+.05)/1.04*sr)].copy();n=int(.012*sr);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);i=int((a-.029)*sr);i=max(i,0);V[i:i+len(y)]+=y[:N-i]*.24
V=np.tanh(V*1.25)
from scipy.ndimage import uniform_filter1d,maximum_filter1d
e=uniform_filter1d((maximum_filter1d(np.abs(V[::441]),35)>.03).astype(float),25);e=np.interp(np.arange(N),np.arange(len(e))*441,e)
A=A[:,:N];A=np.tanh(A*.9)*.8*(1-.64*e)*.8;A=A+V;A=np.tanh(A*.95)*.93;f=int(sr*.6);A[:,-f:]*=np.linspace(1,0,f)
with wave.open('a.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((A.T*32767).astype('<i2').tobytes())
print('music/voice rms',np.sqrt(np.mean(V[np.abs(V)>.02]**2)),A.max())
