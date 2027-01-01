"""Comparing two folders, and opening a partition from Disks."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
import random
def every(x,t):
    out=[x] if isinstance(x,t) else []
    if isinstance(x,Gtk.Container):
        for c in x.get_children():out+=every(c,t)
    return out
T=lambda x:[l.get_text() for l in every(x,Gtk.Label)]
btn=lambda x,t:next((b for b in every(x,Gtk.Button) if T(b) and T(b)[0].startswith(t)),None)
R=random.Random(1)
def w_(p,b):p=H+'/'+p;os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(b)
def cmp(a,b):
    c=m.Compare(H+'/'+a,H+'/'+b);c.run();return c
big=R.randbytes(700000);mid=R.randbytes(200000)
bad=bytearray(big);bad[350000]^=1                       # same size, same first and last piece, one byte other in the middle
for d in ('V','V1'):
    w_(d+'/a.bin',big);w_(d+'/sub/klein.txt',b'hoi');w_(d+'/leeg','' .encode());os.symlink('a.bin',H+f'/{d}/link')
c=cmp('V','V1');ok('hetzelfde: beide kunnen weg',c.spare(0) and c.spare(1) and c.both==[3,3],(c.only,c.other,c.bad));ok('plaats die vrijkomt',c.gain(0)>=700000)
w_('V1/extra/x.bin',mid);w_('V1/extra/diep/y.bin',mid[:9000]);c=cmp('V','V1');ok('meer in de tweede: alleen de eerste kan weg',c.spare(0) and not c.spare(1))
ok('hele map als één regel',[(r,n) for r,_s,n in m.together(c.only[1],{**c.files[1],**c.links[1]})]==[('extra',2)],c.only)
w_('V/andere naam.bin',mid);c=cmp('V','V1');ok('zelfde inhoud met andere naam telt mee',c.spare(0) and c.moved[0]==1,(c.only,c.moved))
w_('V1/a.bin',bytes(bad));c=cmp('V','V1');ok('één byte verschil in het midden gezien',not c.spare(0) and [x[0] for x in c.other]==['a.bin'],c.other)
w_('V1/oud.bin',big);c=cmp('V','V1');ok('andere inhoud onder zijn naam, maar elders wel aanwezig',c.spare(0) and not c.spare(1) and ('a.bin' in [x[0] for x in c.only[1]]) and not c.other,(c.only,c.other))
w_('V/leeg2',b'');c=cmp('V','V1');ok('leeg bestand met andere naam telt niet als hetzelfde',not c.spare(0) and [x[0] for x in c.only[0]]==['leeg2']);os.unlink(H+'/V/leeg2')
os.unlink(H+'/V/link');os.symlink('elders',H+'/V/link');c=cmp('V','V1');ok('andere koppeling gezien',not c.spare(0));os.unlink(H+'/V/link');os.symlink('a.bin',H+'/V/link')
os.mkfifo(H+'/V/pijp');c=cmp('V','V1');ok('wat niet te vergelijken is: geen "kan weg"',not c.spare(0) and c.bad[0]==1);os.unlink(H+'/V/pijp')
dig=m.Compare.digest
def stuk(s,p,z,h):
    if p.endswith('V/a.bin'):raise OSError('leesfout')
    return dig(s,p,z,h)
m.Compare.digest=stuk;c=cmp('V','V1');m.Compare.digest=dig;ok('leesfout: geen "kan weg"',not c.spare(0) and c.bad[0]==1)
os.makedirs(H+'/L1');os.makedirs(H+'/L2');w_('L1/x',big);os.link(H+'/L1/x',H+'/L2/x');c=cmp('L1','L2');ok('zelfde bestand onder twee namen: wint niets',c.spare(0) and c.gain(0)==0)
os.makedirs(H+'/E1');os.makedirs(H+'/E2');ok('lege mappen: geen advies',not cmp('E1','E2').spare(0))
ok('gold is geen oude g',m.bare('gold')=='gold' and m.bare('gba-old')=='gba')
ok('kale naam',[m.bare(x) for x in ('emu@vault1','emu@vault','gba (copy)','gba_backup 2','2024','PSX')]==['emu@vault','emu@vault','gba','gba','2024','psx'],[m.bare(x) for x in ('emu@vault1','emu@vault','gba (copy)','gba_backup 2','2024','PSX')])
# the window
for d in ('Emu/vault','Emu/vault1'):w_(d+'/rom.gba',big);w_(d+'/bios/b.bin',mid)
w_('Emu/vault1/nieuw/save.srm',mid[::-1]);w_('Emu/vault/zelfde',b'een');w_('Emu/vault1/zelfde',b'twee!')
w=m.Space(H);w.show_all();Gtk.Window.move(w,0,0);w.resize(1200,800)
def tel():
    while not w.scan.done:go(.05)
    go(.8)
f=lambda n,p:next(k for k in n.kids if k.name==p)
def klaar():
    e=time.time()
    while (w.page.timer or w.page.working) and time.time()-e<20:go(.05)
    go(.3)
tel();E=f(w.scan.root,'Emu');w.go(E);w.select(f(E,'vault'));go(.2);b=btn(w.side,'Vergelijk met vault1');ok('knop voor de map die erop lijkt',b is not None,T(w.side));shot('s1')
b.clicked();klaar();d=w.page;t=T(d);ok('elk iets eigen: geen prullenbakknop',isinstance(d,m.Folders) and 'Elk heeft iets dat de andere niet heeft.' in t and btn(d,'Naar de prullenbak') is None,t);shot('s2')
os.unlink(H+'/Emu/vault/zelfde');w.close_page();w.show_page(m.Folders,H+'/Emu/vault',H+'/Emu/vault1');klaar();d=w.page;t=T(d)
ok('advies in gewone woorden','Alles in vault zit ook in vault1.' in t,t);shot('s3');B=[b for b in every(d,Gtk.Button) if T(b)[0].startswith('Naar de prullenbak')];ok('één map kan weg',len(B)==1)
w.ask=lambda *a:False;d.trash(0);ok('nee is nee',os.path.exists(H+'/Emu/vault/rom.gba') and not d.working)
ask=[];w.ask=lambda t,*a:(ask.append(t),True)[1];w_('Emu/vault/net nieuw',b'!');d.trash(0);klaar();ok('intussen veranderd: niets weg',os.path.exists(H+'/Emu/vault/rom.gba') and 'veranderd' in d.msg.get_text() and d.list.get_sensitive(),d.msg.get_text())
os.unlink(H+'/Emu/vault/net nieuw');g=H+'/Emu/vault1/rom.gba';st=os.stat(g);os.rename(g,g+'x');d.trash(0);klaar();ok('andere map veranderd: niets weg',os.path.exists(H+'/Emu/vault/rom.gba'));os.rename(g+'x',g)
d.trash(0);klaar();ok('in de prullenbak, andere blijft',not os.path.exists(H+'/Emu/vault') and os.path.exists(g) and d.back.get_visible(),d.msg.get_text());ok('vraag noemt beide',ask and 'vault1' in ask[0] and ask[0].rstrip().endswith('vault'),ask[:1])
d.undo();go(.3);ok('teruggezet',os.path.exists(H+'/Emu/vault/bios/b.bin') and 'Teruggezet' in d.msg.get_text());d.trash(0);klaar();s=w.scan;w.close_page();ok('blokken worden opnieuw geteld',w.scan is not s);tel();ok('map weg uit de blokken','vault' not in [k.name for k in f(w.scan.root,'Emu').kids])
w.compare(f(w.scan.root,'Emu'),f(f(w.scan.root,'Emu'),'vault1'));ok('map in zichzelf: geweigerd',w.page is None and 'zit in de andere' in w.msg.get_text(),w.msg.get_text())
lk=m.locked;m.locked=lambda p:'mag niet';w.show_page(m.Folders,H+'/V',H+'/V1');klaar();b=btn(w.page,'Naar de prullenbak');ok('mag niet weg: knop uit',b is not None and not b.get_sensitive());m.locked=lk
w.show_page(m.Folders,H+'/V',H+'/V1');w.close_page();go(.5);ok('stoppen tijdens het vergelijken',w.page is None)
# Open in Disks
opened=[];base=dict(dev='/dev/sda',name='Grote schijf',size=5*10**12,usb=True,table='GPT',system=False)
pt=lambda dev,fs,at='':dict(dev=dev,name=dev[-4:],fs=fs,kind='',size=10**12,used=0,room=0,at=at,free=False)
m.disks=lambda:[dict(base,parts=[pt('/dev/sda1','exfat','/media/x' if '/dev/sda1' in opened else ''),pt('/dev/sda2','ext4'),pt('/dev/sda3','swap'),pt('/dev/sda4','crypto_LUKS')])]
m.health=lambda:{};wh=m.shutil.which;m.shutil.which=lambda x:'/usr/bin/'+x if x=='udisksctl' else wh(x);run=m.subprocess.run
def nep(a,**k):
    if a[0]!='udisksctl':return run(a,**k)
    time.sleep(.3);good=a[-1]=='/dev/sda1';good and opened.append(a[-1]);ok('alleen openen',a[:3]==['udisksctl','mount','-b'],a);return m.subprocess.CompletedProcess(a,0 if good else 1,'','' if good else 'Kan niet')
m.subprocess.run=nep;w.show_page(m.Disks);go(.6);d=w.page;B=[b for b in every(d,Gtk.Button) if T(b)==['Openen']];ok('Openen alleen waar het kan',len(B)==2,T(d));shot('s4')
B[0].clicked();go(.1);ok('bezig','Bezig met openen…' in T(d));go(1);ok('open: nu meten en tonen',btn(d,'Snelheid meten') is not None and btn(d,'Toon blokken') is not None,T(d))
[b for b in every(d,Gtk.Button) if T(b)==['Openen']][0].clicked();go(1);ok('fout getoond',d.msg.get_text()=='Kan niet',d.msg.get_text())
