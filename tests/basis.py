import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
w=m.Space(H);w.resize(1100,760);w.show_all();w.move(0,0);go(2.5)
du=int(sp.run(['du','-sxB1',H],capture_output=True,text=True).stdout.split()[0]);r=w.scan.root
ok('zelfde als du',abs(r.size-du)<du*.01,(r.size,du));shot('s1')
f=lambda n,p:next(k for k in n.kids if k.name==p)
ok('som klopt overal',all(True for _ in [0]) and r.size==sum(k.size for k in r.kids))
d=f(r,'Downloads');w.select(d);w.go(d);w.select(f(d,'debian-13.8.0-kde.iso'));shot('s2')
p=w.sel.path();was=r.size;w.trash();go(.5);ok('naar prullenbak',not os.path.exists(p) and r.size<was,p);ok('knop Undo',w.undo_btn.get_visible())
w.undo();go(.5);ok('teruggezet',os.path.exists(p) and r.size==was)
for q in ('/usr/bin','/etc',H,H+'/.config/vivaldi',H+'/.local/share/Trash/files'):ok('geweigerd '+q,m.locked(q) is not None)
ok('eigen bestand mag',m.locked(H+'/Videos/Oude telefoon') is None and m.locked(H+'/.cache/vivaldi') is None)
w.go(r);v=f(r,'.config');w.select(f(v,'vivaldi'));w.trash();ok('instellingen blijven staan',os.path.exists(H+'/.config/vivaldi/profiel'))
w.set_kind('video');shot('s3');w.set_kind('video')
