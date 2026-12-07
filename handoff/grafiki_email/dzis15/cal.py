import json,subprocess,numpy as np
from PIL import Image
D='/tmp/claude-0/-home-user-lala/9af5c72f-959d-5981-b926-47b34d7272d6/scratchpad/mail15/'
from gen import page
TGT={'strip':(120,21,1076,44),'l1':(131,427,1076,544),'l2':(335,541,861,654),'s1':(123,686,1075,720),'s2':(261,734,938,768),'code':(416,847,773,910),'date':(368,980,830,1006)}
P={'strip':dict(top=18,fs=22,ls=3.2),'l1':dict(top=405,fs=107),'l2':dict(top=519,fs=107),'s1':dict(top=680,fs=31),'s2':dict(top=728,fs=31),'code':dict(top=835,fs=89,ls=8),'date':dict(top=975,fs=24)}
T=dict(strip='TYLKO DZIŚ 25.11 ✦ −11% NA WSZYSTKO ✦ KOD DZIAŁA DO PÓŁNOCY',pct='−11%',s1='Na kurtynę LED, lampki na choinkę i kostkę USB, także na',s2='ceny Black Month. Wpisz kod w koszyku:',code='DZIS11',date='Kod ważny dziś, 25.11, do godz. 23:59',bx=1042,by=1142,br=121,bs=20.5,bb=82)
def bbox(f):
    a=np.array(Image.open(f))[...,3]; ys,xs=np.where(a>110); return (xs.min(),ys.min(),xs.max(),ys.max())
for it in range(3):
    open(D+'cal.html','w').write(page(P,T,badge=False))
    subprocess.run(['node',D+'render.js',D+'cal.html',D+'cal.png','1'],check=True)
    for k,t in TGT.items():
        b=bbox(D+f'cal_{k}.png'); tw=t[2]-t[0]; w=b[2]-b[0]
        if it==0:
            s=float(tw/w); P[k]['fs']=round(P[k]['fs']*s,2)
            if 'ls' in P[k]: P[k]['ls']=round(P[k]['ls']*s,2)
        else:
            P[k]["top"]=float(round(P[k]["top"]+(t[1]-b[1]),1)); P[k]["dx"]=float(round(P[k].get("dx",0)+((t[0]+t[2])-(b[0]+b[2]))/2,1))
        print(it,k,'tgt',t,'got',tuple(int(v) for v in b))
json.dump(P,open(D+'P.json','w'),indent=1)
