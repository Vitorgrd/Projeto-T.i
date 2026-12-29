"""Gera texturas ladrilháveis (cor+rugosidade no alfa, relevo) de calçamento, reboco e tijolo."""
import numpy as np, os, sys
from PIL import Image
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True); R=np.random.default_rng(3); N=2048
def noise(beta,lo=1,hi=N,ax=1,ay=1):
    f=np.fft.fftfreq(N)*N; fx,fy=np.meshgrid(f*ax,f*ay); r=np.hypot(fx,fy); r[0,0]=1; a=r**(-beta); a[(r<lo)|(r>hi)]=0
    z=np.fft.ifft2(np.fft.fft2(R.normal(size=(N,N)))*a).real; z-=z.mean(); return np.clip(z/z.std()/2.6*.5+.5,0,1)
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def bricks(nx,ny,mort,off,wob=0):
    v,u=np.mgrid[0:N,0:N]/N; u=u+(noise(1.6)-.5)*wob; v=v+(noise(1.6)-.5)*wob
    b=v*ny; row=np.floor(b).astype(int); a=u*nx+(row%2)*off; c=np.floor(a).astype(int); fx=a-c; fy=b-row
    d=np.minimum(np.minimum(fx,1-fx)*ny/nx*(nx/ny)*(1/nx),np.minimum(fy,1-fy)/ny) # em fração do ladrilho
    ids=R.random((ny+2,nx+3)); return S(mort*.4,mort*1.6,d),ids[row%ny,c%nx]
def save(n,colr,rough,h,m,k):
    """m: lado do ladrilho em metros; h em metros"""
    px=m/N; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px); gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px); nr=np.stack([-gx*k,-gy*k,rough*2-1],-1)
    Image.fromarray((np.clip(colr,0,1)**(1/2.2)*255).astype('uint8')[::-1]).save(f'{OUT}/{n}_c.png'); Image.fromarray((np.clip(nr*.5+.5,0,1)*255).astype('uint8')[::-1]).save(f'{OUT}/{n}_n.png')
C=lambda *c:np.array(c)[None,None]
fine=noise(.7,20); mid=noise(1.3,4); big=noise(2,1,10); pud=S(.62,.80,noise(1.7,1.5,60))
# rua: 6.24 x 6.3 m -> tile 6.24
e,i=bricks(24,42,.0011,.5,.004); col=(C(.30,.285,.27)*(1-i[...,None])+C(.17,.165,.165)*i[...,None])*(.55+.75*fine[...,None])*(.7+.6*mid[...,None]); col=col*e[...,None]+C(.045,.042,.04)*(1-e[...,None]); col*=(1-.3*pud[...,None])
save('rua',col,(.78-.12*fine)*(1-pud)+.2*pud,(.006*e+.0022*fine+.002*mid)*(1-.8*pud),6.24,1.0)
e,i=bricks(10,10,.0009,0); col=(C(.36,.34,.32)*(1-i[...,None])+C(.27,.26,.25)*i[...,None])*(.65+.55*fine[...,None])*(.65+.65*big[...,None]); col=col*e[...,None]+C(.07,.065,.06)*(1-e[...,None])
save('calc',col*(1-.35*pud[...,None]),(.8-.1*fine)*(1-pud)+.35*pud,.004*e+.0016*fine,6.0,1.0)
drip=noise(1.4,2,400,1,.12); 
def plaster(n,a,b):
    pe=S(.60,.64,noise(1.25,3,500)); col=(C(*a)*(1-big[...,None])+C(*b)*big[...,None])*(.8+.4*fine[...,None])*(.55+.8*drip[...,None]); col=col*(1-pe[...,None])+C(.3,.27,.23)*(.6+.6*fine[...,None])*pe[...,None]*.8
    save(n,col,.9-.1*fine,.0025*fine+.003*mid-.006*pe,6.0,.9)
plaster('pA',(.40,.20,.11),(.55,.32,.19)); plaster('pB',(.44,.37,.25),(.6,.52,.38)); plaster('pC',(.14,.23,.25),(.25,.36,.36)); plaster('pD',(.36,.16,.15),(.52,.27,.23))
def brick(n,a,b):
    e,i=bricks(24,72,.0009,.5); col=(C(*a)*(1-i[...,None])+C(*b)*i[...,None])*(.6+.7*fine[...,None])*(.6+.7*drip[...,None]); col=col*e[...,None]+C(.24,.22,.2)*(.6+.5*fine[...,None])*(1-e[...,None]); save(n,col,.9-.1*fine,.006*e+.002*fine,6.0,1.0)
brick('tj',(.34,.12,.07),(.2,.065,.045)); brick('tk',(.27,.18,.13),(.15,.1,.085))
