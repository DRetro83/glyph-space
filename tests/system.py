"""Health, speed, nearly full, programs and cleaning. Every command that could change the system is a stand-in."""
import os,sys
STUB=os.environ['HOME']+'/stub';os.makedirs(STUB,exist_ok=True);LOG=STUB+'/log'
def stub(name,text):
    p=STUB+'/'+name;open(p,'w').write('#!/bin/sh\necho "'+name+' $*" >> '+LOG+'\n'+text+'\n');os.chmod(p,0o755)
REMV='Remv libzold [1]\\nRemv linux-image-6.1.0-old [1]\\n'
stub('pkexec','[ -f '+STUB+'/nee ] && exit 126\nexec "$@"')
stub('apt-get','case "$*" in "-s autoremove") printf "Reading...\\n"; [ -f '+STUB+'/op ] || cat '+STUB+'/remv;; "-y autoremove") touch '+STUB+'/op;; esac')
open(STUB+'/remv','w').write(REMV.replace('\\n','\n'))
stub('dpkg-query','case "$*" in *Package*) printf "groot\\t500000\\nklein\\t100\\n";; *) printf "1000\\n299000\\n";; esac')
stub('dpkg','for f in "$@"; do case $f in */groot.desktop) echo "groot: $f";; */klein.desktop) echo "klein:amd64: $f";; esac; done')
stub('journalctl','');stub('steam','');stub('glyph-software','')
stub('flatpak','case "$*" in "uninstall --unused") [ -t 0 ] && echo TTY >> '+LOG+'; [ -f '+STUB+'/fop ] && echo "Nothing unused to uninstall" || printf "\\n\\n 1.\\t   \\torg.test.Oud\\t23.08\\tr\\n 2.\\t   \\torg.test.Oud.Locale\\t23.08\\tr\\n\\nProceed? [Y/n]: n\\n";; "uninstall --unused -y") touch '+STUB+'/fop;; "list --all"*) printf "org.test.Oud\\t23.08\\t700.5\\302\\240MB\\norg.test.Oud\\t24.08\\t9 GB\\norg.test.Oud.Locale\\t23.08\\t1,5 kB\\n";; "list --app"*) printf "org.test.App\\tApp <b>\\t1.2\\302\\240GB\\ncom.valvesoftware.Steam\\tSteam\\t30 MB\\n";; esac')
os.environ['PATH']=STUB+':'+os.environ['PATH']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
import json,sqlite3
V=m.GLib.Variant
def every(x,t):
    out=[x] if isinstance(x,t) else []
    if isinstance(x,Gtk.Container):
        for c in x.get_children():out+=every(c,t)
    return out
T=lambda x:[l.get_text() for l in every(x,Gtk.Label)]
click=lambda x,t:next(b for b in every(x,Gtk.Button) if T(b)==[t]).clicked()
# --- health
U='org.freedesktop.UDisks2.'
def disk(dev,drive,**k):return {'/b/'+dev:{U+'Block':{'Device':list(('/dev/'+dev).encode()+b'\0'),'Drive':drive},**k}}
ATA=dict(SmartUpdated=5,SmartFailing=False,SmartNumAttributesFailing=0,SmartNumBadSectors=0,SmartTemperature=308.15,SmartPowerOnSeconds=86400*400)
NV=dict(SmartUpdated=5,SmartCriticalWarning=[],SmartTemperature=314,SmartPowerOnHours=2400)
D={U+'Drive':{'RotationRate':7200}};S={U+'Drive':{'RotationRate':0}}
tree={**disk('sda','/hdd'),**disk('sda1','/hdd',**{U+'Partition':{}}),**disk('sdb','/ssd'),**disk('sdc','/stuk'),**disk('sdd','/usb'),**disk('nvme0n1','/nv'),**disk('nvme1n1','/nvop'),**disk('loop0','/'),**disk('sde','/nooit'),
 '/hdd':{**D,U+'Drive.Ata':{**ATA,'SmartNumBadSectors':8}},'/ssd':{**S,U+'Drive.Ata':ATA},'/stuk':{**D,U+'Drive.Ata':{**ATA,'SmartFailing':True,'SmartTemperature':333.15}},'/usb':D,
 '/nv':{**S,U+'NVMe.Controller':NV},'/nvop':{**S,U+'NVMe.Controller':{**NV,'SmartCriticalWarning':['spare']}},'/nooit':{**D,U+'Drive.Ata':{**ATA,'SmartUpdated':0}}}
def nep(path='',face='',method='GetManagedObjects',args=None):
    if method=='GetManagedObjects':return tree
    if path=='/nvop':raise m.GLib.Error('nee')
    return {'percent_used':3,'media_errors':0} if 'NVMe' in face else [(177,'wear-leveling-count',0,88,88,0,0,0,{}),(5,'x',0,1,1,0,0,0,{})]
echt=m.udisks;m.udisks=nep;X=m.health();print('  ',X)
ok('alleen hele schijven die iets zeggen',set(X)=={'/dev/sda','/dev/sdb','/dev/sdc','/dev/nvme0n1','/dev/nvme1n1'},set(X))
ok('oordeel',[X['/dev/'+d]['state'] for d in ('sda','sdb','sdc','nvme0n1','nvme1n1')]==['watch','good','bad','good','bad'])
ok('temperatuur, dagen, slijtage',(X['/dev/sdb']['temp'],X['/dev/sdb']['days'],X['/dev/sdb']['worn'],X['/dev/nvme0n1']['worn'],X['/dev/nvme0n1']['temp'])==(35,400,12,3,41),X);ok('harde schijf heeft geen slijtage',X['/dev/sda']['worn'] is None)
def weg(*a,**k):raise m.GLib.Error('geen udisks')
m.udisks=weg;ok('zonder udisks: leeg, geen fout',m.health()=={});m.udisks=nep
# --- nearly full
ok('bijna vol',m.nearly_full(100e9,9e9) and not m.nearly_full(100e9,11e9) and not m.nearly_full(4e12,300e9) and m.nearly_full(4e12,40e9) and not m.nearly_full(5e8,1))
# --- speed
before=sp.run(['find',H+'/Videos',H+'/Games','-type','f','-printf','%p %s %T@ %A@\n'],capture_output=True,text=True).stdout
for i in range(3):open(f'{H}/Videos/echt{i}.bin','wb').write(os.urandom(1<<20)*40)
os.sync();n=m.read_speed(H+'/Videos',2);print('   snelheid',n and m.human(n)+'/s');ok('snelheid gemeten',n and n>1e6);os.makedirs(H+'/niets',exist_ok=True);ok('te weinig om te meten',m.read_speed(H+'/niets') is None and m.read_speed(H+'/bestaat-niet') is None)
for i in range(3):os.unlink(f'{H}/Videos/echt{i}.bin')
ok('meten verandert niets',before==sp.run(['find',H+'/Videos',H+'/Games','-type','f','-printf','%p %s %T@ %A@\n'],capture_output=True,text=True).stdout)
# --- programs
def w_(p,t):p=H+'/'+p;os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w').write(t)
mk('.local/share/Steam/steamapps/common/Hades/data',40);w_('.local/share/Steam/steamapps/appmanifest_1145360.acf','"AppState"\n{\n "appid" "1145360"\n "name" "Hades: \'test\'"\n "installdir" "Hades"\n "SizeOnDisk" "41000000"\n}')
mk('SteamLib/steamapps/common/Portal/data',20);w_('SteamLib/steamapps/appmanifest_400.acf','"name" "Portal"\n"installdir" "Portal"\n');w_('SteamLib/steamapps/appmanifest_401.acf','"name" "Weg"\n"installdir" "BestaatNiet"\n')
w_('.local/share/Steam/steamapps/libraryfolders.vdf',f'"0" {{ "path" "{H}/.local/share/Steam" }} "1" {{ "path" "{H}/SteamLib" }}')
mk('Games/Heroic/Control/x',30);w_('.config/heroic/legendaryConfig/legendary/installed.json',json.dumps({'a':{'title':'Control','install_path':H+'/Games/Heroic/Control'},'b':None}));w_('.config/heroic/gog_store/installed.json','stuk{')
mk('Faugus/poe2/drive_c/x',60);w_('.var/app/io.github.Faugus.faugus-launcher/config/faugus-launcher/games.json',json.dumps([{'title':'PoE 2','prefix':H+'/Faugus/poe2'},{'title':'Tool','prefix':H+'/Faugus/poe2'},{'title':'x','prefix':H}]))
mk('Lutris/Doom/x',15);os.makedirs(H+'/.local/share/lutris',exist_ok=True);c=sqlite3.connect(H+'/.local/share/lutris/pga.db');c.execute('create table games(name,directory,installed)');c.executemany('insert into games values(?,?,?)',[('Doom',H+'/Lutris/Doom',1),('Oud',H+'/Muziek',0)]);c.commit();c.close()
mk('.var/app/org.test.App/data/x',25)
apps=H+'/apps';os.makedirs(apps,exist_ok=True)
for f,t in (('groot','Name=Groot programma\n[Desktop Action x]\nName=Nee\nNoDisplay=true'),('klein','Name=Klein'),('weg','Name=Weg\nNoDisplay=true')):open(f'{apps}/{f}.desktop','w').write('[Desktop Entry]\n'+t+'\n')
P=m.Path;m.Path=lambda *a:P(apps) if a==('/usr/share/applications',) else P(*a)
R=m.programs();N={r['name']:r for r in R}
for r in R:print('  ',r['name'],r['where'],m.human(r['size']),m.human(r.get('data',0)))
ok('alles gevonden, niets te veel',set(N)=={"Hades: 'test'",'Portal','Control','PoE 2, Tool','Doom','App <b>','Steam','Groot programma','Klein'},set(N))
ok('groottes',N['App <b>']['size']==1200000000 and N['App <b>']['data']>=25e6 and N['Groot programma']['size']==512000000 and abs(N['Portal']['size']-20e6)<1e5)
ok('grootste eerst',[r['size']+r.get('data',0) for r in R]==sorted((r['size']+r.get('data',0) for r in R),reverse=True))
ok('flatpak-grootte lezen',[m.flat_size(x) for x in ('1.2\u00a0GB','1,5 kB','512 bytes','3.0?MB','')]==[1200000000,1500,512,3000000,0])
# --- the system
rooms={'/var/cache/apt/archives':300e6,'/var/log/journal':900e6};room=m.room_of;m.room_of=lambda p:rooms[p] if p in rooms else room(p)
Q={r[0]:r for r in m.system_tips()};print('  ',Q)
ok('vier dingen',set(Q)=={'cache','packages','log','flatpak'});ok('namen en groottes',Q['packages'][4]==['libzold','linux-image-6.1.0-old'] and Q['packages'][3]==300000*1024 and Q['log'][3]==700e6 and Q['flatpak'][4]==['org.test.Oud 23.08','org.test.Oud.Locale 23.08'] and Q['flatpak'][3]==700501500,Q)
for x in ('glyph-desktop','linux-image-'+os.uname().release):
    open(STUB+'/remv','w').write(f'Remv {x} [1]\nRemv libzold [1]\n');ok('nooit Glyph of de kernel die draait',m.unused_packages()==([],0))
open(STUB+'/remv','w').write(REMV.replace('\\n','\n'))
full=m.full_places;m.full_places=lambda more:[('/',5e9,100e9)]
w=m.Space(H);w.show_all();Gtk.Window.move(w,0,0);w.resize(1200,800)
while not w.scan.done:go(.05)
go(.8);ok('waarschuwing bovenaan',w.full.get_visible() and w.full.get_text()=='Systeem: bijna vol, nog maar 5.0 GB vrij van 100 GB.',w.full.get_text());shot('s1');m.full_places=lambda more:[];w.warn();ok('weg als er weer plaats is',not w.full.get_visible())
click(w.top,"Programma's");d=w.page;go(1);t=T(d);ok('lijst met knoppen','Verwijderen in Steam' in t and 'Open Software' in t and 'App <b>' in t and 'Klein' not in t,t);shot('s2')
open(LOG,'w').close();click(d,'Verwijderen in Steam');click(d,'Open Software');go(.5);l=open(LOG).read();ok('Steam en Software openen','steam steam://uninstall/1145360' in l and 'glyph-software installed' in l,l);
click(w.top,'Systeem opruimen');ok('andere pagina in de plaats',w.page is not d and not d.open);d=w.page;go(1);C={c.get_accessible().get_name():c for c in every(d.list,Gtk.CheckButton)}
ok('niets aangevinkt, knop uit',len(C)==4 and not any(c.get_active() for c in C.values()) and not d.go.get_sensitive(),C);C['Bestanden van updates'].set_active(True);C['Pakketten die niet meer nodig zijn'].set_active(True);shot('s3')
changes=lambda:[x for x in open(LOG).read().splitlines() if x.startswith(('pkexec','apt-get clean','apt-get -y','journalctl','flatpak uninstall --unused -y'))]
def klaar():
    e=time.time()
    while d.working and time.time()-e<15:go(.05)
    go(.2)
open(LOG,'w').close();w.ask=lambda *a,**k:False;d.clean();ok('nee is nee',not d.working and not changes())
ask=[];w.ask=lambda t,*a,**k:(ask.append(t),True)[1];open(STUB+'/nee','w').close();d.clean();ok('dicht gaat niet tijdens het werk',d.working and (w.close_page(),w.count('/'),w.show_page(m.Disks),w.page is d and w.scan.root.name==H and w.closing())[-1] and 'Nog bezig' in d.msg.get_text());klaar();ok('geen wachtwoord: niets gedaan, netjes gezegd','Geen wachtwoord' in d.msg.get_text() and not [x for x in changes() if not x.startswith('pkexec')],(d.msg.get_text(),changes()));os.unlink(STUB+'/nee')
def vink(*n):
    for c in every(d.list,Gtk.CheckButton):
        if c.get_accessible().get_name() in n:c.set_active(True)
vink('Pakketten die niet meer nodig zijn');open(STUB+'/remv','a').write('Remv nieuw [1]\n');open(LOG,'w').close();d.clean();klaar();ok('lijst veranderd: pakketten blijven',not any('-y autoremove' in x and not x.startswith('pkexec') for x in changes()) and 'niet gelukt' in d.msg.get_text(),(changes(),d.msg.get_text()))
ok('nieuwe lijst getoond',any('nieuw' in x for x in T(d)),T(d));open(LOG,'w').close();vink('Bestanden van updates','Pakketten die niet meer nodig zijn','Oud systeemlogboek','Flatpak-onderdelen die niet meer nodig zijn');d.clean();klaar();l=changes();print('  ',[x for x in l if not x.startswith('pkexec')])
ok('alle vier gedaan',all(x in l for x in ('apt-get clean','apt-get -y autoremove','journalctl --vacuum-size=200M','flatpak uninstall --unused -y')),l);ok('één keer wachtwoord',sum(x.startswith('pkexec') for x in l)==1);ok('klaar gezegd, pakketten en Flatpak weg uit lijst',d.msg.get_text()=='Klaar.' and len(every(d.list,Gtk.CheckButton))==2,d.msg.get_text())
rooms.update({k:0 for k in rooms});d.find_out();go(1);ok('niets meer: gezegd','Er is niets om op te ruimen.' in T(d),T(d));shot('s4');click(d,'Terug naar de blokken');go(.3);ok('terug: blokken weer daar',w.page is None and w.map.get_mapped() and w.find.get_mapped() and not d.open)
# --- the Disks window with health and speed
base=dict(usb=False,table='GPT',system=False)
pt=lambda dev,at:[dict(dev=dev,name='',fs='ext4',kind='',size=10**12,used=3*10**11,room=10**12,at=at,free=False)]
m.disks=lambda:[dict(base,dev='/dev/nvme0n1',name='Goede schijf',size=10**12,parts=pt('/dev/nvme0n1p1',H+'/Videos')),dict(base,dev='/dev/sda',name='Oudere schijf',size=10**12,parts=pt('/dev/sda1','')),dict(base,dev='/dev/sdc',name='Zieke schijf',size=10**12,parts=pt('/dev/sdc1','')),dict(base,dev='/dev/sdd',name='Stick',size=10**12,parts=pt('/dev/sdd1',''))]
m.read_speed=lambda at:(time.sleep(.6),512e6)[1]
w.show_page(m.Disks);go(.8);d=w.page;click(d,'Snelheid meten');go(.2);ok('bezig met meten','Bezig met meten…' in T(d));go(1);t=' | '.join(T(d));print('  ',t)
ok('gezondheid en snelheid in beeld',all(x in t for x in ('Gezondheid: goed · 41 °C · 3% versleten','hou hem in het oog · 8 slechte plekken','maak nu een back-up','Veel USB-schijven','leest 512 MB/s')),t);shot('s5')
click(d,'Snelheid meten');go(.1);w.close_page();go(1);ok('sluiten tijdens meten gaat goed',w.page is None)
w.count(H);b=[x for x in every(w.side,Gtk.Button) if T(x)==['Opruimtips…']];ok('tijdens het tellen: knop er al, maar uit',len(b)==1 and not b[0].get_sensitive())
while not w.scan.done:go(.05)
go(.8);ok('na het tellen: aan',next(x for x in every(w.side,Gtk.Button) if T(x)==['Opruimtips…']).get_sensitive())
