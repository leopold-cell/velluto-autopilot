import numpy as np
from PIL import Image
exec(open('../unify.py').read().split("# generated:")[0])  # loads V, VB, alpha, lx0.., rowfill, bgfield
h=ly1-ly0
t=np.linspace(0,1,h)[:,None,None]
top=np.array([212.,213.,218.]); bot=np.array([150.,152.,158.])
inkg=top*(1-t)+bot*t   # silver gradient
a=(alpha*0.92)[...,None]
def put(G,y0):
    G[y0:y0+h,lx0:lx1]=G[y0:y0+h,lx0:lx1]*(1-a)+inkg*a
    return G
# Viola: remove black logo, add silver at same spot
Vc=rowfill(V,lx0,ly0,lx1,ly1)
Image.fromarray(np.clip(put(Vc,ly0),0,255).astype(np.uint8)).save('gen42/viola_v4.jpg',quality=93)
cfg={'nero':((838,839,980,885),861),'espresso':((830,873,973,919),896),'arancia':((829,873,968,919),896)}
for n,(box,cy) in cfg.items():
    G=load(f'gen42/{n}_final.jpg'); G=rowfill(G,*box); G=G+(VB-bgfield(G))
    y0=int(cy-(876-ly0))
    Image.fromarray(np.clip(put(G,y0),0,255).astype(np.uint8)).save(f'gen42/{n}_v4.jpg',quality=93)
