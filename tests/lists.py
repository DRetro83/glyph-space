import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
import json,gzip,random,datetime
sh=lambda c:sp.run(c,shell=True,capture_output=True,text=True).stdout.strip()
sh(f'rm -rf {H}/Desktop {H}/klein {H}/vol {H}/Faugus {H}/Modellen {H}/Spel {H}/Papieren {H}/.local/state/glyph/space {H}/.local/share/Trash')
NU=time.time();real=os.lstat
# ctime can't be set: make the scan see the date of mtime only, for files listed here
def oud(p,d):
    p=H+'/'+p;os.utime(p,(NU-d*86400,)*2)
oudmap={}
class E: pass
_scandir=os.scandir
class Ent:
    def __init__(s,e):s.e=e;s.name=e.name;s.path=e.path
    def is_dir(s,**k):return s.e.is_dir(**k)
    def stat(s,**k):
        st=s.e.stat(**k)
        if s.path in FAKE:
            class S:pass
            o=S()
            for a in('st_dev','st_ino','st_nlink','st_blocks','st_mtime','st_size'):setattr(o,a,getattr(st,a))
            o.st_ctime=st.st_mtime;return o
        return st
FAKE=set()
class It:
    def __init__(s,i):s.i=i
    def __enter__(s):return s
    def __exit__(s,*a):s.i.close()
    def __iter__(s):return s
    def __next__(s):return Ent(next(s.i))
def nep(p):
    class D:
        path=p
        name=''
        def stat(s,**k):return real(p)
    st=Ent(D()).stat()
    if p in FAKE:
        r=real(p);st.st_mtime_ns=r.st_mtime_ns;st.st_atime=r.st_atime
    return st
class OS:
    def __getattr__(s,n):return (lambda p:It(_scandir(p))) if n=='scandir' else nep if n=='lstat' else getattr(os,n)
m.os=OS()
def old(p,mb,d,kop=None):
    mk(p,mb)
    if kop:
        with open(H+'/'+p,'r+b') as f:
            for o,b in kop:f.seek(o);f.write(b)
    oud(p,d);FAKE.add(H+'/'+p)
BOOT=[(510,b'\x55\xaa')];TOR=[(17*2048,b'\0CD001\1EL TORITO SPECIFICATION')]
mk('.cache/huggingface/model.bin',60);mk('.cache/pip/x',20)
old('Desktop/win.iso',70,10,TOR);old('Desktop/debian.iso',60,400,BOOT);old('Desktop/ps2 spel.iso',80,10);old('Desktop/vm.qcow2',90,400,BOOT)
old('Downloads/oud.zip',30,120);old('Downloads/film.mkv.part',12,20);old('Downloads/nu.part',13,1)
old('Downloads/oude map/a.bin',10,200);old('Downloads/oude map/b.bin',10,200);old('Downloads/half nieuw/a.bin',20,200);mk('Downloads/half nieuw/b.bin',1)
old('Downloads/prog/app.bin',20,200);open(H+'/Downloads/prog/x.dll','w').write('x')
old('Papieren/scans/1.pdf',12,800);old('Papieren/scans/2.pdf',14,800);old('Papieren/scans/klein.txt',.01,800);old('Papieren/mix/1.pdf',15,800);mk('Papieren/mix/nieuw.pdf',11)
def tel():
    w.count(H)
    while not w.scan.done:go(.05)
    go(.7)
w=m.Space(H);w.show_all();Gtk.Window.move(w,0,0);w.resize(1200,800)
while not w.scan.done:go(.05)
go(.7);R=w.scan.root
T={t:[n.path().replace(H,'~') for n in ns] for t,_y,ns in m.tips(R)}
for k,v in T.items():print('  ',k,v)
al=[x for v in T.values() for x in v]
ok('caches wel, AI-modellen niet',set(T['CACHES'])=={'~/.cache/pip','~/.cache/vivaldi'},T.get('CACHES'))
ok('halve download',T['HALVE DOWNLOADS']==['~/Downloads/film.mkv.part'])
ok('installatie-ISO wel, PS2 en vm niet',set(T['INSTALLATIESCHIJVEN'])=={'~/Desktop/win.iso','~/Desktop/debian.iso'},T['INSTALLATIESCHIJVEN'])
ok('oude downloads, geen half nieuwe of programma',set(T['OUDE DOWNLOADS'])=={'~/Downloads/oud.zip','~/Downloads/oude map'},T['OUDE DOWNLOADS'])
ok('kijken telt niet als openen',real(H+'/Desktop/debian.iso').st_atime<NU-300*86400,real(H+'/Desktop/debian.iso').st_atime-NU);ok('niets dubbel',len(al)==len(set(al)))
O=lambda d:{n.path().replace(H,'~') for n in m.old_things(R,d)}
print('   oud',O(365))
ok('oud: map als één regel, gemengde map per bestand',{'~/Papieren/scans','~/Papieren/mix/1.pdf','~/Desktop/debian.iso','~/Desktop/vm.qcow2'}==O(365),O(365));ok('2 jaar minder dan 1 jaar',O(730)<O(365)<O(183),(O(183)))
w.sheet(m.Tips);d=w.dups;d.resize(900,740);Gtk.Window.move(d,0,0);go(.4)
ok('niets aangevinkt',not d.picked and not d.go.get_sensitive());shot('s1')
def boxes(x):
    out=[]
    def f(c):
        if isinstance(c,Gtk.CheckButton):out.append(c)
        elif isinstance(c,Gtk.Container):
            for k in c.get_children():f(k)
    f(x);return out
def vink(*names):
    for c in boxes(d.list):
        if c.get_accessible().get_name() in names:c.set_active(True)
vink('oud.zip','oude map','win.iso','vivaldi');ok('vier aangevinkt',len(d.picked)==4,d.picked);shot('s2')
d.space.ask=lambda *a:False;d.trash();ok('nee is nee',os.path.exists(H+'/Downloads/oud.zip'))
d.space.ask=lambda t,*a:(print('  vraag:',t.replace(chr(10),' | ')),True)[1]
open(H+'/Downloads/oud.zip','ab').write(b'!');mk('Downloads/oude map/net nieuw.bin',1);NUL=os.utime(H+'/Downloads/oude map/net nieuw.bin',(NU+5,NU+5))
d.trash();go(.5);print('  ',d.msg.get_text())
ok('veranderd bleef staan',os.path.exists(H+'/Downloads/oud.zip') and os.path.exists(H+'/Downloads/oude map'))
ok('rest in prullenbak',not os.path.exists(H+'/Desktop/win.iso') and not os.path.exists(H+'/.cache/vivaldi') and len(os.listdir(H+'/.local/share/Trash/files'))==2)
ok('knop prullenbak legen',d.empty.get_visible());d.undo();go(.4);ok('teruggezet',os.path.exists(H+'/Desktop/win.iso') and os.path.exists(H+'/.cache/vivaldi/blob'),d.msg.get_text())
w.sheet(m.Old);go(1.5);ok('ander venster telt eerst opnieuw',w.dups is None)
while not w.scan.done:go(.05)
go(.6);w.sheet(m.Old);d=w.dups;d.resize(900,600);Gtk.Window.move(d,0,0);go(.3);shot('s3');d.set_days(730);go(.2);ok('knop 2 jaar',len(boxes(d.list))==len(O(730)));vink('scans');d.trash();go(.3);ok('hele map weg',not os.path.exists(H+'/Papieren/scans'),d.msg.get_text())
d.empty_trash();go(1.5);ok('prullenbak leeg, venster dicht',w.dups is None and not os.listdir(H+'/.local/share/Trash/files'))
# grown
C=m.counts(H);ok('één telling per dag',len(C)==1,C);ok('alleen voor jou leesbaar',oct(real(C[0][1]).st_mode)[-3:]=='600')
tel();f=C[0][1];key=f.name.split('-')[0]
first=m.sizes(w.scan.root);R0=w.scan.root.size
json.dump(first,gzip.open(f.parent/f'{key}-{int(NU-7*86400)}.json.gz','wt'));json.dump(first,gzip.open(f.parent/f'{key}-{int(NU-86400)}.json.gz','wt'))
mk('Videos/nieuwe map/a.mkv',55);mk('Videos/nieuwe map/b.mkv',25);mk('Downloads/debian-13.8.0-kde.iso',70);os.unlink(H+'/Games/ROMs/Okami.iso');sh(f'rm -rf "{H}/Games/Hades II"')
for i in range(200):open(H+f'/Projects/dbash/src/g{i}.js','wb').write(b'x'*100000)
tel();o=m.grown(w.scan.root,first);diff=w.scan.root.size-R0
for x in o:print('  ',m.Grown.signed(x[0]),x[1].replace(H,'~'),x[2],'klein' if x[4] else '')
G={x[1].replace(H+'/',''):x for x in o}
ok('som klopt',abs(sum(x[0] for x in o)-diff)<10e6,(sum(x[0] for x in o),diff))
ok('nieuwe map één regel',G['Videos/nieuwe map'][2] is None and 'Videos/nieuwe map/a.mkv' not in G);ok('gegroeid bestand',abs(G['Downloads/debian-13.8.0-kde.iso'][0]-28e6)<1e5)
ok('weg: diepste plaats één keer','Games/Hades II' in G and 'Games/Hades II/data.pak' not in G and 'Games/ROMs/Okami.iso' in G);ok('kleine dingen samen',G['Projects/dbash/src'][4]);ok('verder niets',len(G)==5,list(G))
w.sheet(m.Grown);d=w.dups;d.resize(900,640);Gtk.Window.move(d,0,0);go(.3);ok('vergelijkt met gisteren',len(d.had)==3 and d.at==d.had[1],d.had);shot('s4')
n=G['Videos/nieuwe map'];d.show_block(n[3],n[1]);ok('Show springt naar blok',w.sel is n[3] and w.cur is n[3].up);d.destroy();go(.2)
for i in range(400):m.keep_count(w.scan.root,NU-i*86400)
L=m.counts(H);print('   bewaard na 400 dagen:',len(L));ok('opruimen van tellingen',len(L)<=20)
sh(f'rm -rf {H}/.local/state/glyph/space');w.counted=0;w.sheet(m.Grown);d=w.dups;d.resize(900,300);go(.3);shot('s5');ok('eerste keer: uitleg',d.at is None);d.destroy()
f.parent.mkdir(parents=True,exist_ok=True);(f.parent/f'{key}-5.json.gz').write_bytes(b'stuk');w.counted=NU;w.sheet(m.Grown);go(.2);ok('stukke telling crasht niet',True);w.dups.destroy()
