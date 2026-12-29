import re
p=open('port.js').read();H=p[5:p.index('/*C*/')];Cx=p[p.index('/*C*/')+5:p.index('/*S*/')];S=p[p.index('/*S*/')+5:]
Cx=Cx[Cx.index('function hud'):]
m=open('main.js').read().replace('/*PORT_C*/',Cx).replace('/*PORT_S*/',S)
m=m.replace('/*RIG*/',open('rig.js').read())
open('film.html','w').write('<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0;background:#000}</style><canvas id="c" width="1920" height="1080"></canvas><script src="imgs.js"></script><script src="font.js"></script><script>const SCH='+open('sched.json').read()+';\n'+H+'\n'+m+'</script>')
