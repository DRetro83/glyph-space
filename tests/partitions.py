"""The Disks window, with made-up lsblk answers: no real disk is needed or touched."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
import json
G=10**9;M=10**6
def P(path,size,fs='',**k):return dict(path=path,type='part',size=size,fstype=fs,**k)
tree=[
 dict(path='/dev/nvme0n1',type='disk',size=1000*G,model='Samsung SSD 980',tran='nvme',pttype='gpt',children=[
  P('/dev/nvme0n1p3',500*G,'ext4',fssize=490*G,fsused=300*G),           # not in order on purpose
  P('/dev/nvme0n1p1',512*M,'vfat',parttypename='EFI System',fssize=510*M,fsused=6*M),
  P('/dev/nvme0n1p2',16*G,'swap',mountpoint='[SWAP]'),
  P('/dev/nvme0n1p4',200*G,'crypto_LUKS',children=[dict(path='/dev/mapper/kluis',type='crypt',size=200*G,fstype='btrfs',label='Kluis',fssize=200*G,fsused=50*G)])]),
 dict(path='/dev/sda',type='disk',size=2000*G,model='Oude schijf',tran='sata',pttype='dos',children=[
  P('/dev/sda1',1000*G,'ntfs',label='Games'),P('/dev/sda2',1024,parttype='0x5'),P('/dev/sda5',900*G,'ntfs',label='Filmpjes met een heel lange naam')]),
 dict(path='/dev/sdb',type='disk',size=32*G,model='Stick',tran='usb',fstype='exfat',label='FOTO',fssize=32*G,fsused=8*G),
 dict(path='/dev/sdc',type='disk',size=64*G,model='Leeg',tran='usb'),
 dict(path='/dev/sdd',type='disk',size=0,model='Kaartlezer'),dict(path='/dev/loop0',type='loop',size=5*G),dict(path='/dev/zram0',type='disk',size=8*G),dict(path='/dev/sr0',type='rom',size=G)]
START={'/dev/nvme0n1p1':M,'/dev/nvme0n1p2':513*M,'/dev/nvme0n1p3':16513*M,'/dev/nvme0n1p4':600*G,'/dev/sda1':M,'/dev/sda5':1100*G}
MOUNTS='/dev/nvme0n1p3 / ext4 rw 0 0\n/dev/nvme0n1p1 /boot/efi vfat rw 0 0\n/dev/mapper/kluis /mnt/kluis btrfs rw 0 0\n/dev/sdb /media/ik/FOTO\\040S exfat rw 0 0\nproc /proc proc rw 0 0\n'
run,calls=m.subprocess.run,[];broken=False
def fake(a,**k):
    if a[0]=='lsblk':
        'FSSIZE' in a[4] and calls.append(a)      # Space itself also looks for drives now and then
        return m.subprocess.CompletedProcess(a,0,'' if broken else json.dumps({'blockdevices':tree}),'')
    return run(a,**k)
m.subprocess.run=fake;m.part_start=lambda d:START.get(d)
read=m.Path.read_text
m.Path.read_text=lambda s,*a,**k:MOUNTS if str(s)=='/proc/self/mounts' else read(s,*a,**k)
D=m.disks();ok('vier schijven, geen loop, zram, cd of lege lezer',[d['name'] for d in D]==['Samsung SSD 980','Oude schijf','Stick','Leeg'],[d['name'] for d in D])
n,a,u,e=D;S=lambda d:[('vrij' if p['free'] else os.path.basename(p['dev']),p['size']) for p in d['parts']]
print('  ',*map(S,D),sep='\n   ')
ok('op volgorde, met vrije plaats ertussen',[x[0] for x in S(n)]==['nvme0n1p1','nvme0n1p2','nvme0n1p3','vrij','nvme0n1p4','vrij'],S(n))
ok('samen de hele schijf',all(abs(sum(p['size'] for p in d['parts'])-d['size'])<=m.GAP for d in D))
ok('uitgebreide partitie is geen stuk',[x[0] for x in S(a)]==['sda1','vrij','sda5'],S(a))
ok('systeemschijf herkend, andere niet',[d['system'] for d in D]==[True,False,False,False])
k=n['parts'][4];ok('geopende kluis: plaats en gebruik',k['at']=='/mnt/kluis' and k['used']==50*G,k)
ok('stick zonder partities, spatie in map',u['parts'][0]['at']=='/media/ik/FOTO S' and len(u['parts'])==1 and u['usb'])
ok('onbekende schijf heet nooit vrij',len(e['parts'])==1 and not e['parts'][0]['free'])
tree[3]['pttype']='gpt';ok('lege schijf met indeling is één stuk vrij',m.disks()[3]['parts']==[{'free':True,'size':64*G}]);del tree[3]['pttype']
tree[2].pop('fstype');ok('open, maar lsblk kent het niet: soort uit de mounts',m.disks()[2]['parts'][0]['fs']=='exfat');tree[2]['fstype']='exfat'
iso=dict(path='/dev/sdf',type='disk',size=8*G,model='Live',tran='usb',hotplug=True,pttype='dos',fstype='iso9660',label='GLYPH',fssize=3*G,fsused=3*G,children=[P('/dev/sdf1',3*G,'iso9660',label='GLYPH'),P('/dev/sdf2',5*M,'vfat',parttypename='EFI')])
tree.append(iso);old=MOUNTS;MOUNTS+='/dev/sdf /media/ik/Mijn\\040stick\\011x iso9660 ro 0 0\n'
x=[d for d in m.drives() if d['dev'].startswith('/dev/sdf')];ok('ISO-stick open als geheel: één knop',[(d['dev'],d['at']) for d in x]==[('/dev/sdf','/media/ik/Mijn stick\tx')],x)
x=m.disks()[-1];ok('en één stuk in Schijven',len(x['parts'])==1 and x['parts'][0]['at']=='/media/ik/Mijn stick\tx',x)
MOUNTS=old;x=[d['dev'] for d in m.drives() if d['dev'].startswith('/dev/sdf')];ok('ISO-stick dicht: ook één knop',x==['/dev/sdf1'],x);tree.remove(iso)
START.pop('/dev/sda5');ok('begin onbekend: geen verzonnen vrije plaats',[x[0] for x in S(m.disks()[1])]==['sda1','sda5']);START['/dev/sda5']=1100*G
for sizes in ([1,1000*G,5],[1]*200,[5],[]):
    W=m.Disks.widths(sizes,600);ok(f'balk past ({len(sizes)})',not sizes or abs(sum(W)-600)<.01 and min(W)>0,W)
w=m.Space(H);w.show_all();Gtk.Window.move(w,0,0);w.resize(1200,800);go(1.5)
def every(x,t):
    out=[x] if isinstance(x,t) else []
    if isinstance(x,Gtk.Container):
        for c in x.get_children():out+=every(c,t)
    return out
T=lambda x:[l.get_text() for l in every(x,Gtk.Label)]
b=next(b for b in every(w.top,Gtk.Button) if T(b)==['Schijven']);b.clicked();go(.8);d=w.page;go(.3);ok('in het hoofdvenster, blokken weg',d.get_toplevel() is w and not w.map.get_mapped())
t=T(d);print('  ',t);ok('vier kaders met namen',all(x in t for x in ('Systeem','Games','FOTO','Vrije plaats')) and len(d.list.get_children())==4)
ok('geen Engels',not any(x in ' '.join(t) for x in ('Free','Swap','not ','Show','Encrypted','disk')),t);shot('s1')
d.list.get_parent().get_parent().get_vadjustment().set_value(9999);shot('s2')
old=d.list.get_children()[0];go(3.3);ok('zelfde antwoord: venster blijft rustig',d.list.get_children()[0] is old)
tree.append(dict(path='/dev/sde',type='disk',size=16*G,model='Nieuwe stick',tran='usb'));go(3.5);ok('nieuwe stick verschijnt vanzelf','Nieuwe stick' in T(d))
b.clicked();go(.2);ok('tweede klik: zelfde venster',w.page is d and len([1 for c in w.root.get_children() if isinstance(c,m.Page)])==1)
got=[];w.count=got.append;next(x for x in every(d,Gtk.Button) if T(x)==['Toon blokken']).clicked();go(.3)
ok('Toon blokken telt die plaats en sluit',got==['/'],got)
broken=True;ok('lsblk stuk: netjes gemeld',m.disks() is None);w.close_page();w.show_page(m.Disks);go(.6);ok('uitleg in venster','Je schijven konden niet gelezen worden.' in T(w.page),T(w.page))
w.close_page();go(.3);c=len(calls);go(3.5);ok('dicht: kijkt niet meer',len(calls)==c)
ok('alleen lsblk met lezen, met NAME (anders geen boom)',all(x[:4]==['lsblk','-J','-b','-o'] and x[4].startswith('NAME,') for x in calls))
