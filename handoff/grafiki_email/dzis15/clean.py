import numpy as np, cv2
from PIL import Image
SRC='/home/user/lala/handoff/grafiki_email/winterly-dzis11-hero-25-11.jpg'
A=np.array(Image.open(SRC).convert('RGB')).astype(np.float32); H,W=A.shape[:2]
S=A.sum(2)
valid=np.zeros((H,W),np.float32); valid[80:1060]=1; valid[S>230]=0
for (x0,y0,x1,y1) in [(110,410,1095,665),(100,675,1100,780),(340,795,860,960),(350,970,850,1015),(480,115,710,295),(415,305,790,395)]:
    valid[y0:y1,x0:x1]=0
k=4; sA=cv2.resize(A*valid[...,None],(W//k,H//k),interpolation=cv2.INTER_AREA); sV=cv2.resize(valid,(W//k,H//k),interpolation=cv2.INTER_AREA)
num=cv2.GaussianBlur(sA,(0,0),12); den=cv2.GaussianBlur(sV,(0,0),12)[...,None]
est=cv2.resize(num/np.maximum(den,1e-4),(W,H),interpolation=cv2.INTER_CUBIC)
out=A.copy()
dot=A[150:162,40:52]-np.array([15,59,44],np.float32)   # wzór kropki (różnica od tła)
xs=[44,139,228,321,412,505,597,691,780,875,964,1059,1148]; ys=[156,259,364,466,572,674,780,882,988]
def fill(x0,y0,x1,y1):
    out[y0:y1,x0:x1]=est[y0:y1,x0:x1]
    for yy in ys:
        for xx in xs:
            if x0<=xx<x1 and y0<=yy<y1:
                out[yy-6:yy+6,xx-6:xx+6]+=dot
for b in [(110,412,1095,664),(100,677,1100,779),(350,968,850,1016)]: fill(*b)
out[835:925,395:800]=np.array([254,253,248],np.float32)   # wnętrze pola z kodem
out[12:54,100:1100]=np.array([123,31,44],np.float32)      # tekst paska u góry
Image.fromarray(out.clip(0,255).astype(np.uint8)).save('clean.png')
print('ok')
