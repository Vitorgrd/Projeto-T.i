"""Cenas das capas. Uso: AM=48 python capas.py PASTA E2:0:1 E3:0:1 (ESC=1.5 = 1080x1920)"""
import episodio3 as e3
from episodio3 import *
P={}
def plano(nome,dur):
    def f(g):P[nome]=(dur,g);return g
    return f
@plano('E2',1.)
def _(D):   # dois iguais, frente a frente com quem olha
    I=Nave();c,z,lv,sv,sz=dupla();sz.on(False);sv.on(False);lv.set(0,1.4);Y=11.;I.key.data.energy=0
    luz('AREA',(1.7,Y-1.5,2.3),(.42,Y,1.5),62,(.02,.28,1.),.8);luz('AREA',(-1.7,Y-1.5,2.3),(-.42,Y,1.5),62,(1.,.07,.015),.8)
    luz('AREA',(.0,Y-2.6,2.4),(0,Y,1.45),9,(1,.88,.75),1.2);luz('AREA',(1.3,Y+1.5,2.6),(.4,Y,1.6),130,(.08,.45,1.),.7);luz('AREA',(-1.3,Y+1.5,2.6),(-.4,Y,1.6),130,(1.,.12,.03),.7)
    def q(t):
        I.calma(t,.35,0);cam=camera((0,Y-2.05,1.42),(0,Y,1.36),42,foco=(0,Y-.2,1.6),fstop=4.);I.po.ini(cam)
        parado(c,3.,(.31,Y),pi,chao0,vento=(.12,.5,0),vf=.4,cabeca=(-.03,-.16,.04));parado(z,3.,(-.31,Y),pi,chao0,vento=(-.12,.5,0),vf=.4,cabeca=(-.03,.16,-.04))
        for i in range(16):I.po.puff((1.8*math.sin(i*2.4),Y+.9+1.2*math.cos(i*1.7),.5),(i/16)*3.2,3.2,1.5,.30,(.1,.1,.45))
        I.po.fim()
    return q
@plano('E3',1.)
def _(D):   # cem atras de um
    ceu(sol_az=2.45,sol_el=.26,forca=4.6,planeta=(-1.72,.40,3000,640));Terreno(duna3,0,10);z=Z(duna3);c,zr,lv,sv,sz=dupla();sv.on(False);sz.on(False);lv.set(0,1.6);zr.esconder();tr=Tropa(100);po=Po(110);v=5.6
    r=tr.r;pos=[((j%10-4.5)*.98+.30*r[j][0]+(.45 if (j//10)%2 else 0),-(j//10)*1.35-.35*r[j][1]) for j in range(100)]
    def q(t):
        t=1.62;y=0.;cam=camera((.25,y+2.15,z(0,y+2.1)+1.86),(.05,y-1.2,z(0,y)+.86),29,foco=(0,y,z(0,y)+1.5),fstop=8.);po.ini(cam)
        andar(c,t,V((0,y,0)),0,y+30,z,1.,vento=(.35,-1,.15),vf=1.25,cabeca=(-.10,0,0));tr.corre(t,v*t)
        for j,(a,b) in enumerate(pos):yy=y-1.9+b;tr.por(j,T(a,yy,z(a,yy))@Rz(.05*r[j][2]))
        for i in range(70):
            a=(i*.137)%1.;x=(i%13-6)*.9;yy=y-2.5-(i%7)*2.3;po.puff((x,yy,z(x,yy)+.3),a*1.3,1.3,1.4,.35,(.3,-.6,1.))
        po.fim()
    return q
if __name__=='__main__':e1.rodar(P,sys.argv[1:])
