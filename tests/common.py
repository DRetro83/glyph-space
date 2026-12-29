"""Makes a Home with files in it and loads the program. See run.sh."""
import os,sys,time,subprocess as sp,importlib.machinery as im,importlib.util as iu
H=os.environ['HOME']
if not os.path.exists(H+'/.glyph-space-test'):sys.exit('These tests delete things in HOME: start them with tests/run.sh')
def mk(p,mb):
    p=H+'/'+p;os.makedirs(os.path.dirname(p),exist_ok=True);sp.run(['fallocate','-l',str(int(mb*1e6)),p],check=True)
sp.run(f'rm -rf {H}/Videos {H}/Games {H}/Downloads {H}/Pictures {H}/Projects {H}/Muziek {H}/.cache {H}/.local/share/Trash {H}/.config/vivaldi',shell=True)
for p,mb in [("Videos/Vakantie Ardennen.mp4",140),("Videos/Verjaardag 2025.mkv",89),("Videos/Oude telefoon/VID_2019.mp4",31),("Games/Hades II/data.pak",98),("Games/Stardew Valley/content.bin",9),("Games/ROMs/Okami.iso",42),("Downloads/debian-13.8.0-kde.iso",42),("Downloads/glyph-0.9.9.iso",12),("Downloads/handleiding.pdf",1),("Pictures/2024/zomer.raw",28),("Pictures/2025/zee.jpg",14),("Muziek/album.flac",41),("Projects/dbash/target.bin",57),("Projects/modellen.gguf",76),(".cache/vivaldi/blob",38),(".config/vivaldi/profiel",6)]:mk(p,mb)
for i in range(300):
    p=H+f'/Projects/dbash/src/f{i}.js';os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w').write('x'*9000)
os.link(H+'/Muziek/album.flac',H+'/Muziek/zelfde.flac');os.symlink('/usr',H+'/Downloads/naar-usr')
os.makedirs(H+'/dicht',exist_ok=True)
l=im.SourceFileLoader('space',os.environ['SPACE']);m=iu.module_from_spec(iu.spec_from_loader('space',l));l.exec_module(m)
from gi.repository import Gtk,GLib
def go(t):
    # keep the window working for t seconds
    e=time.time()+t
    while time.time()<e:
        while Gtk.events_pending():Gtk.main_iteration()
        time.sleep(.01)
def ok(n,c,x=''):print('OK  ' if c else 'FOUT',n,'' if c else x)
TEST=os.path.basename(sys.argv[0])[:-3]
def shot(n):go(.4);os.environ['SHOTS'] and sp.run(['import','-window','root',os.environ['SHOTS']+f'/{TEST}-{n}.png'])
