import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
sh=lambda c:sp.run(c,shell=True,capture_output=True,text=True).stdout.strip()
sh(f'rm -rf {H}/Faugus {H}/klein {H}/vol; mkdir -p {H}/klein');mk("Faugus/poe2/drive_c/spel.dat",60);mk("Downloads/oud.zip",20);mk("Downloads/kaart.img.xz",9)
for i in range(3000):
    p=f'{H}/klein/r{i}.gba';open(p,'wb').write(b'x'*(4096*(1+i%3)))
for i in range(700):sp.run(['fallocate','-l','300000',f'{H}/klein/b{i}.gba'])
sh('truncate -s 300M /tmp/d1.img; mkfs.ext4 -q -F -L DATA /tmp/d1.img; mkdir -p /mnt/data; mount -o loop /tmp/d1.img /mnt/data; mkdir -p "/mnt/data/Films en meer"; fallocate -l 50M "/mnt/data/Films en meer/film.mkv"')
real=m.drives();print('echte lijst:',[(d['name'],d['at']) for d in real][:4])
m.drives=lambda:[dict(name='DATA',dev='/dev/x',at='/mnt/data',size=300<<20,used=60<<20,usb=False),dict(name='Oude schijf',dev='/dev/bestaatniet',at='',size=2000<<30,used=0,usb=True)]
w=m.Space(H);w.resize(1300,800);w.show_all();w.move(0,0);go(2.5);r=w.scan.root;f=lambda n,p:next(k for k in n.kids if k.name==p)
for n,p,k in((f(r,'Faugus'),'Faugus','game'),(f(f(r,'Downloads'),'oud.zip'),'zip','pack'),(f(f(r,'Downloads'),'kaart.img.xz'),'img.xz','image')):ok('soort '+p,m.main_kind(n)==k,m.main_kind(n))
shot('s1')
k=f(r,'klein');w.go(k);go(.3);B=w.map.blocks;A=w.map.get_allocation();ok('map met 3700 bestandjes helemaal gevuld',sum(b[3]*b[4] for b in B)>A.width*A.height*.98,(sum(b[3]*b[4] for b in B),A.width*A.height,len(B)));shot('s2')
# move: same drive, other drive, refusals
w.go(r);v=f(f(r,'Videos'),'Verjaardag 2025.mkv');os.makedirs(H+'/vol',exist_ok=True)
def mv(n,to,t=6):
    w.sel=n;w.move_to(n,to);e=time.time()
    while w.busy and time.time()-e<t:go(.1)
    go(.3);return w.msg.get_text()
print(mv(v,H+'/vol'));ok('verplaatst op dezelfde schijf',os.path.exists(H+'/vol/Verjaardag 2025.mkv') and not os.path.exists(H+'/Videos/Verjaardag 2025.mkv'))
g=f(r,'Projects');inh=sh(f'cd {H}/Projects && find . -type f | sort | xargs md5sum | md5sum');sh(f'ln -s modellen.gguf {H}/Projects/link; chmod 640 {H}/Projects/modellen.gguf')
print(mv(g,'/mnt/data',20));ok('map naar andere schijf: gelijk',sh('cd /mnt/data/Projects && find . -type f | sort | xargs md5sum | md5sum')==inh and os.path.islink('/mnt/data/Projects/link') and not os.path.exists('/mnt/data/Projects.part'))
ok('origineel in prullenbak, niet weg',not os.path.exists(H+'/Projects') and os.path.exists(H+'/.local/share/Trash/files/Projects/modellen.gguf'))
print(mv(f(r,'Games'),'/mnt/data'));ok('te weinig plaats: geweigerd',os.path.exists(H+'/Games/Hades II/data.pak') and not os.path.exists('/mnt/data/Games'))
os.makedirs('/mnt/data/Pictures');print(mv(f(r,'Pictures'),'/mnt/data'));ok('bestaat al: geweigerd',os.path.exists(H+'/Pictures') and not os.listdir('/mnt/data/Pictures'))
print(mv(f(r,'Downloads'),H+'/Downloads'));ok('in zichzelf: geweigerd',os.path.exists(H+'/Downloads/oud.zip'))
# a copy that goes wrong must leave the original alone
cp=m.shutil.copy2
def stuk(a,b,**k):
    cp(a,b,**k);open(b,'ab').write(b'!')
m.shutil.copy2=stuk;d=f(f(r,'Downloads'),'oud.zip');print(mv(d,'/mnt/data'));m.shutil.copy2=cp
ok('slechte kopie: origineel blijft, kopie weg',os.path.exists(H+'/Downloads/oud.zip') and not [x for x in os.listdir('/mnt/data') if 'oud' in x])
# the drive and the trash
w.count('/mnt/data');go(1.5);ok('schijf geteld',w.label(w.scan.root)=='DATA' and any(k.name=='Films en meer' for k in w.scan.root.kids));ok('map op schijf mag weg',m.locked('/mnt/data/Films en meer') is None and m.locked('/mnt/data') is not None)
w.show_trash();go(1.5);t=w.scan.root;ok('prullenbak getoond',any(k.name=='Projects' for k in t.kids),[k.name for k in t.kids]);p=f(t,'Projects');w.select(p);shot('s3')
w.put_back();go(.5);ok('uit prullenbak teruggezet',os.path.exists(H+'/Projects/modellen.gguf') and not os.path.exists(H+'/.local/share/Trash/info/Projects.trashinfo'))
sh(f'gio trash "{H}/Downloads/oud.zip" "{H}/Pictures"');w.show_trash();go(1.2);t=w.scan.root;w.select(f(t,'oud.zip'));w.ask=lambda *a:False;w.delete();ok('nee is nee',os.path.exists(H+'/.local/share/Trash/files/oud.zip'))
w.ask=lambda *a:True;w.delete();go(.3);ok('voorgoed weg, rest blijft',not os.path.exists(H+'/.local/share/Trash/files/oud.zip') and not os.path.exists(H+'/.local/share/Trash/info/oud.zip.trashinfo') and os.path.exists(H+'/.local/share/Trash/files/Pictures'))
x=f(f(w.scan.root,'Pictures'),'2024');w.select(x);w.delete();ok('deel van een weggegooide map: niet apart',os.path.exists(H+'/.local/share/Trash/files/Pictures/2024'))
w.count(H);go(2);r=w.scan.root;w.select(f(r,'Videos'));w.scan.is_trash=False;w.delete();ok('buiten de prullenbak nooit voorgoed wissen',os.path.exists(H+'/Videos'))
w.open_drive(m.drives()[1]);go(1.5);print('dichte schijf:',w.msg.get_text())
w.sel=None;w.refresh();shot('s4');m.os.makedirs('/mnt/data/.Trash-0/files',exist_ok=True);open('/mnt/data/.Trash-0/files/x','w').write('x');w.empty_trash();go(2);ok('prullenbak op andere schijf ook leeg',not os.listdir('/mnt/data/.Trash-0/files') and os.path.exists('/mnt/data/Films en meer/film.mkv'));ok('prullenbak leeg',not os.path.exists(H+'/.local/share/Trash/files/Pictures'),os.listdir(H+'/.local/share/Trash/files'))
sh('umount /mnt/data; rm -f /tmp/d1.img')
# real partitions on a loop device: does lsblk answer the way disks() thinks?
sh("truncate -s 300M /tmp/d2.img; printf 'label: gpt\\n,50M,U\\n,100M,L\\n' | sfdisk -q /tmp/d2.img");L=sh('losetup -f --show /tmp/d2.img');sh(f'partx -a {L}');go(.5);run=m.subprocess.run
if sh(f'lsblk -nro TYPE {L}').count('part')==2:
    def asdisk(a,**k):
        q=run(a,**k)
        if a[0]=='lsblk':q.stdout=q.stdout.replace('"type": "loop"','"type": "disk"').replace('"type":"loop"','"type":"disk"')
        return q
    m.subprocess.run=asdisk;st=m.str if hasattr(m,'str') else None
    class NoLoop(str):
        def startswith(s,x,*a):return False if isinstance(x,tuple) and '/dev/loop' in x else str.startswith(s,x,*a)
    js=m.json.loads;m.json=type('J',(),dict(loads=staticmethod(lambda t:fix(js(t))),dumps=staticmethod(m.json.dumps)))
    def fix(x):
        for d in x['blockdevices']:d['path']=NoLoop(d['path'])
        return x
    d=next(x for x in m.disks() if x['dev']==L);S=[(p['free'],round(p['size']/2**20)) for p in d['parts']];print('  ',S)
    ok('echte partities: twee stukken en de rest vrij',[x[0] for x in S]==[False,False,True] and [x[1] for x in S[:2]]==[50,100] and 140<S[2][1]<150,S);m.subprocess.run=run
else:print('   (partities op loop kan hier niet)')
sh(f'partx -d {L}; losetup -d {L}; rm -f /tmp/d2.img')
