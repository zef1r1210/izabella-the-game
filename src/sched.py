import json,re,subprocess
raw=subprocess.run(['python3','seg.py'],capture_output=True,text=True).stdout
SG={l.split()[0]:[tuple(map(float,x.split('-'))) for x in l.split()[3:]] for l in raw.splitlines()}
SP=1.04;CAP=.2
# id, scene, file, seg from,to, lead gap before, text, extra gaps {idx:gap}
G=[('a1','in','a',0,3,.35,"Hi! I'm Izabella. The real one."),('a2','in','a',3,5,.75,"And this is also me. Just smaller."),('a3','in','a',5,7,.2,"Oh, and that's my classmate. He never interrupts."),('a4','in','a',7,9,.35,"Why pixels? Because I love building games."),('a5','in','a',9,10,.25,"So I turned my life into one!"),('a6','in','a',10,12,.3,"Ready? Press start!"),
('b1','bi','b',0,3,.85,"Level one: Bishkek! This is where I grew up."),('b2','bi','b',3,4,.2,"Mountains on one side, traffic on the other."),('b3','bi','b',4,7,.25,"It was me, my mom... and about a million questions."),
('b4','cl','b',7,10,.75,"Why this? Why that? I asked about everything!"),('b5','cl','b',10,13,.2,"And my numbers had colors. 7 is blue. 4 is green."),('b6','cl','b',13,14,.2,"So math never looked grey to me."),('b7','cl','b',14,16,.25,"Math gave me answers. And then I found something that let me build."),
('c1','co','c',0,2,.6,"I was thirteen. My first program solved a math problem, step by step."),('c2','co','c',2,4,.2,"After that, I wanted to build everything!"),
('c3','ro','c',4,5,.75,"I changed schools a few times..."),('c4','ro','c',5,6,.25,"And then the road took me here."),('c5','ak','c',6,8,.55,"Akylman, right on the shore of Issyk-Kul."),
('c6','fr','c',8,10,.45,"And here's the best part: my friends!"),('c7','fr','c',10,12,.15,"I have a lot of friends. Like, a lot!"),('c8','bu','c',12,14,1.2,"And when you have friends, you build crazy things together."),
('d1','ha','d',0,2,.7,"NASA Space Apps! We made a space game for kids."),('d2','ha','d',2,4,.2,"And right before the final... it froze."),('d3','ha','d',4,5,.6,"So I went in."),('d4','in2','d',5,6,.8,"One scene wasn't passing control to the next."),('d5','in2','d',6,7,.3,"Found you!"),('d6','ok','d',7,9,.85,"We fixed it. And it ran!"),
('h1','re','h',0,99,1.8,"And I still ask questions. Why do shaken balls organize themselves?"),('h2','re','h',0,0,.15,"Can a tiny AI check its own answers?"),
('e1','la','e',0,5,.7,"So now you think: okay, math girl. Quiet. Plays chess. Loves Rubik's cubes."),('e2','la','e',5,6,.3,"Nope!"),
('e3','da','e',6,7,.75,"I dance!"),('e4','ba','e',7,8,6.3,"I bake!"),('e5','fa','e',8,9,1.9,"Our team even won a fashion show, with a flower umbrella!"),
('e6','ki','e',9,11,.75,"And one summer, I taught kids math online."),('e7','ki','e',11,12,.12,"For many of them, numbers were just grey."),('e8','ki','e',12,13,.15,"So I try to share my colors."),
('f1','fi','f',0,2,.75,"So, that's my game so far."),('g1','fi','g',0,2,.35,"Okay... but why is 7 blue?"),('f2','fi','f',2,4,.2,"Finally! Somebody asked!"),('f3','fi','f',4,6,.45,"Next level... loading!")]
h=SG['h'];print('h',h)
cut=next(i for i in range(1,len(h)) if h[i][0]>4.6) if len(h)>1 else 1
t=0;out=[]
for g in G:
    i,sc,f,a,b,lead,tx=g
    if i=='h1':b=cut
    if i=='h2':a,b=cut,len(h)
    t+=lead;s=SG[f][a:b];st=[];u=t
    for k,(x,y) in enumerate(s):
        if k:
            gap=min(CAP,(x-s[k-1][1])/SP)
            if i=='d2':gap=.42
            if i=='e1':gap=.14
            u+=gap
        st.append([round(u,3),x,y]);u+=(y-x)/SP
    out.append(dict(id=i,sc=sc,f=f,t0=round(t,3),t1=round(u,3),seg=st,tx=tx));t=u
    print(i,sc,round(t0:=out[-1]['t0'],2),round(u,2),[q[0] for q in st])
json.dump(out,open('sched.json','w'));print('END',t)
