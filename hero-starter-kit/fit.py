from PIL import Image, ImageFilter
import numpy as np, sys
def bbox(im):
    a=np.asarray(im.convert('RGB')).astype(int)
    bg=np.median(np.concatenate([a[:40].reshape(-1,3),a[-40:].reshape(-1,3)]),axis=0)
    d=np.abs(a-bg).sum(2)>60
    ys,xs=np.where(d)
    # robust: percentile
    return np.percentile(xs,0.5),np.percentile(ys,0.5),np.percentile(xs,99.5),np.percentile(ys,99.5)
ref=Image.open('viola.jpg'); W,H=ref.size
rx0,ry0,rx1,ry1=bbox(ref); print('ref',rx0,ry0,rx1,ry1, (rx1-rx0)/W)
rcx=(rx0+rx1)/2; rcy=(ry0+ry1)/2; rw=rx1-rx0
for n in ['nero','espresso','arancia']:
    im=Image.open(f'gen42/{n}.png').convert('RGB')
    x0,y0,x1,y1=bbox(im); w=x1-x0; cx=(x0+x1)/2; cy=(y0+y1)/2
    s=rw/w  # scale factor gen->ref
    print(n,x0,y0,x1,y1,'scale',s)
    big=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    # crop so that glasses center maps to ref center
    left=round(cx*s-rcx); top=round(cy*s-rcy)
    # pad with bg if needed
    a=np.asarray(im); bg=tuple(int(v) for v in np.median(a[:40].reshape(-1,3),axis=0))
    canvas=Image.new('RGB',(W,H),bg)
    canvas.paste(big,(-left,-top))
    canvas.save(f'gen42/{n}_final.jpg',quality=92)
    print(' crop',left,top,big.size)
