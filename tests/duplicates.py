import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'common.py')).read())
sh=lambda c:sp.run(c,shell=True,capture_output=True,text=True).stdout.strip()
sh(f'rm -rf {H}/Desktop {H}/klein {H}/vol {H}/Faugus {H}/Modellen {H}/Spel;rm -rf {H}/.local/share/Trash')
def rnd(p,mb,kop=b''):
    p=H+'/'+p;os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(kop+os.urandom(int(mb*1e6)));return p
def cp(a,b):os.makedirs(os.path.dirname(H+'/'+b),exist_ok=True);sp.run(['cp',H+'/'+a,H+'/'+b],check=True)
for i in range(6):rnd(f'Desktop/emu@vault/roms/snes/spel{i}.bin',3);cp(f'Desktop/emu@vault/roms/snes/spel{i}.bin',f'Desktop/emu@vault1/roms/snes/spel{i}.bin')
rnd('Desktop/emu@vault1/roms/snes/uniek.bin',3)
rnd('Modellen/Qwen3.5-9B.gguf',25);cp('Modellen/Qwen3.5-9B.gguf','Downloads/old/qwen-kopie.gguf');cp('Modellen/Qwen3.5-9B.gguf','Desktop/nog een.gguf')
# same size, same begin and end, one byte different in the middle
a=bytearray(os.urandom(5_000_000));open(H+'/Downloads/bijna1.bin','wb').write(a);a[2_500_000]^=1;open(H+'/Downloads/bijna2.bin','wb').write(a)
rnd('Spel/data.bin',8);open(H+'/Spel/motor.dll','w').write('x');cp('Spel/data.bin','Downloads/losse-data.bin')       # a program folder
rnd('.config/app/groot.bin',4);cp('.config/app/groot.bin','Downloads/groot-los.bin')
os.link(H+'/Muziek/album.flac',H+'/Downloads/hardlink.flac')
w=m.Space(H);w.show_all();go(2.5);w.find_duplicates();d=w.dups
while not d.finder.done:go(.1)
go(.6);R=d.finder.rows
for x in R:print('  ',m.human(x['size']),len(x['files']),[p.replace(H,'~') for p in x['places']])
P=[p.replace(H,'~') for x in R for g in x['files'] for p,_ in g]
ok('twee mappen als één rij',any(x['places']==(H+'/Desktop/emu@vault',H+'/Desktop/emu@vault1') and len(x['files'])==6 for x in R))
ok('model staat er 3 keer',any(len(x['places'])==3 and len(x['files'])==1 for x in R))
ok('één byte verschil is niet gelijk',not any('bijna' in p for p in P));ok('programma, instellingen en hardlink niet erbij',not any(q in p for p in P for q in('Spel/','.config','hardlink','losse-data','groot-los')))
ok('gelijk volgens md5',all(len({sh(f'md5sum "{p}"').split()[0].lstrip(chr(92)) for p,_ in g})==1 for x in R for g in x['files']))
d.resize(900,700);d.move(0,0);d.present();shot('s1')
row=next(x for x in R if len(x['files'])==6);w.ask=lambda *a:False;d.keep(row,0);ok('nee is nee',os.path.exists(H+'/Desktop/emu@vault1/roms/snes/spel0.bin'))
w.ask=lambda t,*a:(print('  vraag:',t.replace(H,'~').replace(chr(10),' | ')),True)[1]
open(H+'/Desktop/emu@vault/roms/snes/spel1.bin','ab').write(b'!');os.unlink(H+'/Desktop/emu@vault/roms/snes/spel2.bin')
d.keep(row,0);go(.5);left=sorted(os.listdir(H+'/Desktop/emu@vault1/roms/snes'));print('  ',d.msg.get_text())
ok('veranderd of verdwenen origineel: kopie blijft',left==['spel1.bin','spel2.bin','uniek.bin'],left)
d.undo();go(.4);ok('alles teruggezet',len(os.listdir(H+'/Desktop/emu@vault1/roms/snes'))==7,d.msg.get_text())
row=next(x for x in R if len(x['places'])==3);i=row['places'].index(H+'/Modellen/Qwen3.5-9B.gguf');d.keep(row,i);go(.4)
ok('één blijft over, twee in prullenbak',os.path.exists(H+'/Modellen/Qwen3.5-9B.gguf') and not os.path.exists(H+'/Downloads/old/qwen-kopie.gguf') and len(os.listdir(H+'/.local/share/Trash/files'))==2)
d.destroy();go(1);ok('sluiten telt opnieuw',w.dups is None)
