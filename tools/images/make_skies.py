"""Seamless skybox gradients per place (draft). Sides are one image each; up and down are separate. Run from an output folder.
Edit Z: one list of (elevation in degrees, colour) stops per place. Put the colour where the game camera looks (measure it first).
Writes <place>_side/_up/_down.png, preview.jpg, preview_as_seen.jpg (the strip the camera sees) and prints the seam difference."""
import numpy as np
from PIL import Image
N=1024; rng=np.random.default_rng(7)
h=lambda s: np.array([int(s[i:i+2],16) for i in (1,3,5)],float)
# (elevation in degrees, colour)
# A game camera often sees only about 0 to 15 degrees above the horizon: put all colour there.
Z={'Home':[(-90,'#DCE8FB'),(0,'#EAF5FF'),(4,'#C4E2FF'),(9,'#8CC3FB'),(16,'#5FA6F5'),(35,'#3F86E6'),(90,'#3272D6')],
   'Dusk':[(-90,'#7F97DC'),(0,'#FFB58A'),(3.5,'#E58FA8'),(8,'#8E6CC4'),(14,'#4D4FAE'),(28,'#333A8C'),(90,'#232A68')]}   # example places
STARS={'Dusk':900}  # star count per place; stars sit 3 to 40 degrees up, where the camera can see them
c=(np.arange(N)+.5)/N*2-1; U,V=np.meshgrid(c,-c)
def shade(elev,stops):
    e=[a for a,_ in stops]; k=np.array([h(b) for _,b in stops])
    return np.stack([np.interp(elev,e,k[:,i]) for i in range(3)],-1)
def stars(img,elev,n,side=True):
    yy,xx=np.mgrid[-4:5,-4:5]
    for _ in range(n):
        x=rng.integers(6,N-6)
        y=rng.integers(128,505) if side else rng.integers(6,N-6)
        if elev[y,x]<3: continue
        r=rng.choice([1.3,1.9,2.7],p=[.4,.4,.2]); a=rng.uniform(.75,1)*min(1,(elev[y,x]-2)/3)
        g=np.exp(-(xx**2+yy**2)/(2*r*r))[...,None]*a
        s=img[y-4:y+5,x-4:x+5]; s[:]=s*(1-g)+255*g
def save(img,name):
    img=img+rng.uniform(-1.2,1.2,img.shape)   # hides banding
    Image.fromarray(np.clip(img,0,255).astype('uint8')).save(name+'.png')
for z,st in Z.items():
    side=np.degrees(np.arctan2(V,np.sqrt(1+U*U))); up=np.degrees(np.arctan2(1,np.sqrt(U*U+V*V)))
    for nm,e in (('side',side),('up',up),('down',-up)):
        im=shade(e,st)
        if nm!='down' and z in STARS: stars(im,e,STARS[z],nm=='side')
        save(im,f'{z}_{nm}')
W=Image.new('RGB',(len(Z)*400,800))
for i,z in enumerate(Z):
    W.paste(Image.open(f'{z}_up.png').resize((400,400)),(i*400,0)); W.paste(Image.open(f'{z}_side.png').resize((400,400)),(i*400,400))
W.save('preview.jpg',quality=90)
V2=Image.new('RGB',(len(Z)*400,260))
for i,z in enumerate(Z): V2.paste(Image.open(f'{z}_side.png').crop((200,374,824,532)).resize((400,101)).resize((400,260)),(i*400,0))
V2.save('preview_as_seen.jpg',quality=92)
# seam check: top row of a side must match an edge of the up face
for z in Z:
    a=np.asarray(Image.open(f'{z}_side.png'),float)[0].mean(0); b=np.asarray(Image.open(f'{z}_up.png'),float)[-1].mean(0); print(z,'seam difference',np.abs(a-b).max().round(1))
