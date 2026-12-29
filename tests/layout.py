import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
import random
N=lambda s:m.Node('x',None,None,s,'other')
for naam,L in (('gelijk 90',[60+random.random()*8 for _ in range(90)]),('dll',[8.1]*6+[3.5,3.3,2.9]+[1.2]*8+[1.1]*14+[.97]*4+[.8]*5+[.6]*24+[.56]*25+[.5]*30),('gemengd',[64,53,38,27,23,17,15,10,6,5.8,5.8,4.2,3.9,2.3,2.2,1.9,1.8,1.7,1.4,1.1]),('priem 7',[5]*7),('één',[9])):
    for w,h in((900,600),(170,150),(300,900)):
        items=[N(x*1e8) for x in L];o=m.layout(items,0,0,w,h)
        area=sum(b[3]*b[4] for b in o);inb=all(b[1]>=-.01 and b[2]>=-.01 and b[1]+b[3]<=w+.01 and b[2]+b[4]<=h+.01 for b in o)
        ov=sum(1 for i,a in enumerate(o) for b in o[i+1:] if a[1]+a[3]>b[1]+.01 and b[1]+b[3]>a[1]+.01 and a[2]+a[4]>b[2]+.01 and b[2]+b[4]>a[2]+.01)
        tot=sum(L);worst=max(max((b[3]*b[4]/(w*h))/(b[0].size/1e8/tot),(b[0].size/1e8/tot)/(b[3]*b[4]/(w*h))) for b in o)
        ok(f'{naam} {w}x{h}: vol, binnen, geen overlap',len(o)==len(L) and abs(area-w*h)<1 and inb and not ov and worst<1.7,(len(o),area,inb,ov,worst))
sp.run(f'rm -rf {H}/Desktop {H}/klein {H}/vol {H}/Faugus {H}/Modellen {H}/Spel',shell=True)
for i in range(90):mk(f'Desktop/ev/f{i}.dat',.9+random.random()*.13)
for i,x in enumerate([8.1]*6+[3.5,3.3,2.9]+[1.2]*8+[1.1]*14+[.97]*4+[.8]*5+[.6]*24+[.56]*25+[.5]*30):mk(f'Desktop/dll/{i}/ddraw.dll',x)
for i in range(65):mk(f'Videos/Conan/e{i}.mkv',2.1)
w=m.Space(H);w.resize(1300,800);w.show_all();Gtk.Window.move(w,0,0);go(2.5);shot('s1');w.find.set_text('ddraw');go(.8);shot('s2')
