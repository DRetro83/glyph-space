import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
from gi.repository import Gdk
mk("Games/The Legend of Zelda/spel.nsp",60);mk("Downloads/Zelda update.nsp",14);mk("Downloads/oud/zelda-muziek.flac",9);mk("Desktop/Zelda/kaart.png",4);mk("Desktop/Zelda/roms/zelda-lttp.sfc",2)
Q=m.read_query;ok('groottes lezen',Q('zelda >1gb')==(['zelda'],1e9,None) and Q('<1,5g')==([],0,1.5e9) and Q('> .iso')==(['.iso'],0,None) and Q('>500mb <2t x>y')==(['x>y'],5e8,2e12),Q('>500mb <2t x>y'))
w=m.Space(H);w.resize(1100,760);w.show_all();Gtk.Window.move(w,0,0);go(2.5);r=w.scan.root
def zoek(t):w.find.set_text(t);go(.6);return sorted(n.path().replace(H+'/','') for n in w.hits)
h=zoek('zelda');print('  ',h);ok('zoekt mappen en bestanden, niet dubbel',h==['Desktop/Zelda','Downloads/Zelda update.nsp','Downloads/oud/zelda-muziek.flac','Games/The Legend of Zelda'])
ok('blokken vullen het vlak',sum(b[3]*b[4] for b in w.map.blocks if b[0] in w.hits)>w.map.get_allocation().width*w.map.get_allocation().height*.98);shot('s1')
ok('zoek op soort bestand',zoek('.iso')==['Downloads/debian-13.8.0-kde.iso','Downloads/glyph-0.9.9.iso','Games/ROMs/Okami.iso'],w.hits)
ok('woord uit de map telt mee',zoek('zelda png')==['Desktop/Zelda/kaart.png'],zoek('zelda png'));print('  ',zoek('zelda png'))
ok('grootte',all(n.size>=90e6 and n.kids is None for n in w.hits) if zoek('>90mb') else False);print('  ',zoek('>90mb'))
ok('niets gevonden',zoek('bestaatniet')==[]);shot('s2')
zoek('Zelda');n=next(k for k in w.hits if k.name=='Zelda update.nsp');w.select(n);was=r.size;w.trash();go(.4);ok('gevonden bestand naar prullenbak, zoeken blijft',len(w.hits)==3 and r.size<was and w.query=='Zelda');w.undo();go(.3);ok('terug',len(w.hits)==4)
f=next(k for k in w.hits if k.name=='The Legend of Zelda');w.go(f);ok('map openen stopt het zoeken',w.query=='' and w.find.get_text()=='' and w.cur is f)
# typing: Backspace and Delete belong to the search box
w.go(r);w.find.grab_focus();go(.2)
def key(k,st=0):
    e=Gdk.Event.new(Gdk.EventType.KEY_PRESS);e.keyval=k;e.state=Gdk.ModifierType(st);return w.on_key(w,e)
w.select(r.kids[0]);ok('Delete en Backspace tijdens typen doen niets met bestanden',key(Gdk.KEY_Delete) is False and key(Gdk.KEY_BackSpace) is False)
zoek('okami');w.find.grab_focus();key(Gdk.KEY_Escape);ok('Escape stopt',w.query=='' );ok('Ctrl+F',key(Gdk.KEY_f,4) and w.find.is_focus())
