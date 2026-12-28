from PIL import Image, ImageFilter
import numpy as np
W,H=1800,2100
def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.float64)
def rowfill(a,x0,y0,x1,y1,k=4):
    a=a.copy()
    L=a[y0:y1,x0-k:x0].mean(1); R=a[y0:y1,x1:x1+k].mean(1)
    t=np.linspace(0,1,x1-x0)[None,:,None]
    a[y0:y1,x0:x1]=L[:,None,:]*(1-t)+R[:,None,:]*t
    return a
def bgfield(a):
    f=20; small=np.asarray(Image.fromarray(a.astype(np.uint8)).resize((W//f,H//f),Image.BOX)).astype(float)
    my0,my1,mx0,mx1=760//f,1500//f,160//f,1650//f
    s=small.copy()
    top=s[my0-1]; bot=s[my1]
    t=np.linspace(0,1,my1-my0)[:,None,None]
    s[my0:my1,mx0:mx1]=(top[None]*(1-t)+bot[None]*t)[:,mx0:mx1]
    im=Image.fromarray(np.clip(s,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    # float upsample
    return np.asarray(im.resize((W,H),Image.BICUBIC)).astype(float)
V=load('viola.jpg'); VB=bgfield(V)
# Viola logo alpha from blue channel
lx0,ly0,lx1,ly1=820,854,958,898
vbg=rowfill(V,lx0,ly0,lx1,ly1)
reg=V[ly0:ly1,lx0:lx1]; bgr=vbg[ly0:ly1,lx0:lx1]
inkB=np.percentile(reg[...,2],1); 
alpha=np.clip((bgr[...,2]-reg[...,2])/(bgr[...,2]-inkB),0,1)
alpha[alpha<0.06]=0
ink=np.array([np.average(reg[...,c],weights=alpha**4+1e-9) for c in range(3)])
ink=np.array([22.,21.,23.]); print('ink',ink)
Image.fromarray((alpha*255).astype(np.uint8)).resize(((lx1-lx0)*4,(ly1-ly0)*4)).save('viola_alpha.png')
# generated: logo removal boxes (x0,y0,x1,y1) and target logo vertical center
cfg={'nero':((838,839,980,885),861),'espresso':((830,873,973,919),896),'arancia':((829,873,968,919),896)}
for n,(box,cy) in cfg.items():
    G=load(f'gen42/{n}_final.jpg')
    G=rowfill(G,*box)
    G=G+(VB-bgfield(G))
    h=ly1-ly0; y0=cy-h//2+ ( (ly0+ly1)//2 - (ly0+ly1)//2 )
    y0=int(cy-(876-ly0))  # viola logo vertical center ~876
    a=alpha[...,None]
    G[y0:y0+h,lx0:lx1]=G[y0:y0+h,lx0:lx1]*(1-a)+ink[None,None,:]*a
    Image.fromarray(np.clip(G,0,255).astype(np.uint8)).save(f'gen42/{n}_v3.jpg',quality=93)
