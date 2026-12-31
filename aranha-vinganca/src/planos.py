SB=['aranha','laco']; SN=['aranha','bandana']
# ================= EPISODIO 1 =================
@shot(1,'thumb','sala','aranha','laco','turbo','part')
def f(t,d,e):
    lt('ameaca',(0,-1,1.4)); TB.led(RED,9); TB.pose((0,3.9,0),0,.3,.5,t,.34,talk=.3,sc=1.5); wind((0,2,.5),(0,-3,1.5),7,t,.8)
    SP.pose((0,-1.6,0),0,t=t,mouth=max(e['C'],.6*(t<.34)),brow=-.5,browt=.42,lid=.22,lidt=.25,low=.15,headt=.05*sin(t*2)); cam((0,-10.2+.4*ease(t/d),1.25),(0,0,2.0),50,2.4,(0,-2,1))
@shot(1,'teia','canto','sala','teia','part',*SB)
def f(t,d,e):
    u=ease(t/d); lt('dia',(0,0,3.4)); motes(t,(0,0,3.5)); webput()
    SP.pose((0,.1,2.4),.12*sin(t),t=t,mouth=e['C'],smile=1,brow=.4,browt=-.12,lid=blink(t)*.9,feet=webfeet(),headt=.12*sin(t*1.7),look=(.15*sin(t),0)); cam((-1.6+1.4*u,-13+3*u,3.7),(0,0,3.3),50,2.8)
@shot(1,'auge','canto','sala','teia','part',*SB)
def f(t,d,e):
    lt('dia',(0,0,3.4)); motes(t,(0,0,3.5)); webput()
    SP.pose((0,.1,2.4),-.25+.08*sin(t*2),t=t,mouth=e['C'],smile=1.4,brow=.5,browt=-.25,lid=.45+.5*blink(t),feet=webfeet(),headt=-.18+.08*sin(t*2.2),look=(.35*sin(t*1.1),.1)); cam((1.5-.6*t/d,-6.4,3.7),(0,-.2,3.45),50,2.)
@shot(1,'barulho','canto','sala','teia','part',*SB)
def f(t,d,e):
    k=ease((t-d*.45)/(d*.4)); lt('dia' if k<.35 else 'ameaca',(0,0,3.4),dim=1-.35*k); motes(t,(0,0,3.5)); j=.028*k; webput(T(*(WC+V((0,j*sin(t*25),j*cos(t*23))))))
    SP.pose((j*sin(t*22),.1,2.4+j*cos(t*21)),0,t=t,mouth=max(e['C'],.45*k*(t>d*.8)),brow=.2+.8*k,browt=-.35*k,lid=.1*(1-k)-.1*k,feet=webfeet(j=j),look=(-.55*ease(t*1.5)+.9*ease((t-d*.6)*3),0)); cam((0,-6.6+1.3*k,3.5),(0,-.2,3.4),50,2.,sh=.04*k,t=t)
@shot(1,'turbo','sala','janela','turbo','part')
def f(t,d,e):
    u=ease(t/(d*.55)); y=mix(9.5,1.5,u); lt('ameaca',(0,y-1,2.5),1.25); TB.led(RED if u>.4 else CY,6+6*e['T']); TB.pose((0,y,0),.06*sin(t*3)*(1-u),.28,1,t,mix(0,.36,u),talk=e['T'],open=.4+.6*u); wind((0,y-1.3,.4),(0,-7,.8),6,t,1.1); cam((1.4,-9.2,.7),(0,y*.5,3.1),36,3.,(0,y-1.2,1),sh=.03,t=t)
@shot(1,'sujeira','canto','sala','teia','part',*SB)
def f(t,d,e):
    lt('ameaca',(0,0,3.4),1.2); motes(t,(0,0,3.5)); webput(); u=t/d
    SP.pose((0,.0,2.4),.1*sin(t*3),t=t,mouth=e['C']*1.1,brow=-.2 if u>.35 else .9,browt=.35 if u>.35 else -.3,lid=.15 if u>.35 else -.1,lidt=.2*(u>.35),feet={**webfeet(),0:(-1.2,-1.0,3.9+.22*sin(t*8))} if u>.4 else webfeet(),headt=.14*sin(t*5)); cam((-.7,-6.0,3.2),(0,-.2,3.5),50,2.)
@shot(1,'succao','canto','sala','teia','turbo','part',*SB)
def f(t,d,e):
    k=ease((t-1.2)/1.6); lt('ameaca',(-.5,-1.5,2.6),2.1); TB.led(RED,8); TB.pose((-1.4+.3*k,-5.2+.8*k,0),pi-.32,.05,k,t,.35,talk=e['T']); q=V((-1.2,-3.2,.5)); wind(q,(0,2,4),6,t,1.7*k+.1)
    j=.06*k; m=T(*WC)@R(.35*k,'X')@Sc(1-.1*k,1,1-.1*k)@T(j*sin(t*24),-.4*k,j*cos(t*18)); webput(m)
    SP.pose((-.15*k+j*sin(t*17),.1-1.7*k,2.4-.7*k),-.1,.25*k,.1*sin(t*9)*k,t=t,mouth=max(e['C'],.25*k),brow=.9,browt=-.4,lid=-.1,look=(-.2,-.35),feet=webfeet(r=1.4,j=j),squash=-.12*k); cam((8.6,-8.2,4.4),(-.6,-1.9,2.5),30,3.4,(0,-1.4,2.3),sh=.05*k,t=t,roll=.04*k)
@shot(1,'sugada','sala','janela','turbo','part',*SB)
def f(t,d,e):
    u=min(1,t/(d*.78)); k=u**2.4; lt('ameaca',(0,1,2),1.3); TB.led(RED,10); TB.pose((0,4.2,0),0,.28,1,t,.42,talk=.8*(u>=1)); wind((0,2.8,.45),(0,-5,2.5),7,t,2.1)
    s=mix(1,.22,k) if u<1 else .001; SP.pose((.7*sin(u*7)*(1-u),mix(-4.6,2.9,k),mix(2.6,.3,k)),.7*sin(t*5),-.5,t*3.2*u,t=t,mouth=max(.7,e['C']),brow=1,browt=-.45,lid=-.15,flail=1,sc=s); cam((.6,-10.5,1.9),(0,1.5,2.2),40,3.2,(0,mix(-4,2.5,k),1.6),sh=.06,t=t)
@shot(1,'tubo','tubo','part',*SB)
def f(t,d,e):
    lt('tubo',(0,1,0)); put(tub,R(t*1.3,'Y')@T(0,-(t*14)%1.6,0)); put(luzf,T(0,mix(46,9,(t/d)**3),0)); wind((2.2,-2,1.6),(0,30,0),5,t,1.6,30)
    SP.pose(root=T(.6*sin(t*3.1),1.2,.5*cos(t*2.7))@R(t*4.2,'Y')@R(.45*sin(t*3),'X')@R(.5*sin(t*2),'Z')@T(0,0,-.95)@Sc(.95),t=t,mouth=max(.6,e['C']),brow=1,browt=-.4,lid=-.15,look=(.5*sin(t*12),.4*cos(t*12)),flail=1); cam((0,-5.4,0),(0,3,0),30,3.,(0,.7,0),sh=.07,t=t,roll=-t*.8)
def tralha():
    sock(T(3.1,5.2,.2)@R(-.35,'X')@R(.5,'Z')@R(.25,'Y')); bisc(T(-2.6,3.3,.75)@R(1.05,'X')@R(.3,'Y')); lego(T(2.5,1.2,.35)@R(.6,'Z')@R(.15,'X')); coin(T(-1.9,.3,.55)@R(1.2,'X')@R(.5,'Y'))
CP=['copo','meia','bisc','lego','coin','part']
@shot(1,'dentro',*CP,*SB)
def f(t,d,e):
    lt('copo',(0,1,1.5)); tralha(); motes(t,(0,1,3)); u=t/d; fall=ease(t/.5); z=mix(6,0,min(1,(t/.5)**2)); q=max(0,1-abs(t-.58)/.2)*.45
    lx=.5*sin(t*1.5); SP.pose((0,1.2,z),.45*sin(t*.9)*(t>1.2),t=t,mouth=e['C'],brow=.5,browt=-.35,lid=blink(t,.6),look=(lx,.1),headt=.1*sin(t*1.3),squash=q,flail=1-fall); w=ease(u); cam((mix(-2.2,1.8,w),mix(-9.5,-8.2,w),3.3),(mix(-.6,.7,w),1.5,1.7),42,2.8,(0,.8,1))
@shot(1,'felpudo',*CP,'felpudo','aranha','laco')
def f(t,d,e):
    lt('copo',(.6,-.4,1),1.45); tralha(); motes(t,(0,0,2)); u=ease(t/.6); FL.pose((.55,-.6,mix(-1.0,.05,u)),-.15,e['F'],(-.25,.15),.2+.2*sin(t*3),t,1.35,.08*sin(t*4)); SP.pose((-2.1,1.9,0),.55,t=t,brow=.6,browt=-.2,lid=blink(t),look=(.4,-.1)); cam((.9,-6.6,1.9),(.1,-.3,1.25),50,2.,(.5,-1.2,1))
@shot(1,'hoje',*CP,*SB)
def f(t,d,e):
    lt('copo',(0,0,1.2)); tralha(); motes(t,(0,0,2)); k=ease((t-d*.42)/.35); SP.pose((0,0,0),0,t=t,mouth=e['C'],brow=.6-1.2*k,browt=-.2+.65*k,lid=.05+.28*k,lidt=.28*k,low=.3*k,look=(-.3*(1-k),0)); cam((0,mix(-5.6,-4.1,ease(t/d)),1.15),(0,-.4,1.08),50,1.8)
@shot(1,'sobe',*CP,'fio',*SB)
def f(t,d,e):
    z=1.5+4.6*t/d; lt('copo',(0,1,z+1),1.1); tralha(); motes(t,(0,1,z+1)); fio(0,(0,.55,40),(0,.55,z+.4)); ph=t*1.1
    ft={i:(.10*(-1)**i,.5,z+(1.9,1.5,.35,0)[i%4]+.28*sin(ph*2*pi+(i%4)*1.6+(i>3)*pi)-.2) for i in range(8)}; ft[3]=ft[7]=None
    SP.pose((0,.75,z-.5),.18*sin(t*2),-.12,.1*sin(t*2.4),t=t,mouth=e['C'],brow=-.4,browt=.4,lid=.12,lidt=.22,low=.1,look=(0,.25),feet=ft); cam((1.9,-7.4,z-1.3),(0,.4,z+.9),42,2.6)
@shot(1,'noite','sala','janela','turbo','dock','part',*SB)
def f(t,d,e):
    dock(); lt('noite',(0,3,2.6),1.15); motes(t,(0,1,4)); TB.led(CY,1.5+sin(t*2)); TB.pose((0,4.4,0),0,.02,0,t,.0,open=.1); u=ease(t/d)
    SP.pose((0,3.7,1.36),0,t=t,mouth=e['C'],brow=-.35,browt=.4,lid=.25,lidt=.25,low=.2,look=(0,-.1),sc=.9,feet=None,reach=1.25); cam((-1.8+1.0*u,-8.6+2.6*u,2.6),(0,3.2,2.5),42,2.4,(0,3.1,2.2))
@shot(1,'olhos','sala','janela','turbo','dock','part')
def f(t,d,e):
    dock(); k=1 if t>.55 else 0; lt('noite',(0,3,1.5),1.); motes(t,(0,1,2)); TB.led(RED if k else CY,14 if k else .8); TB.pose((0,4.4,0),0,.02,.4*k,t,.36*k,open=.06+.94*min(1,max(0,(t-.55)*5)),talk=e['T'])
    if k: li('ex',(0,1.5,1.4),(0,-4,.2),160,(1,.05,.02))
    cam((0,-5.2+.9*ease(t/d),1.2),(0,3,1.75),50,2.,sh=.02*k,t=t)
def dock():
    put(DK[0],T(0,6.2,.2)); put(DK[1],T(0,6.6,3)); put(DK[2],T(.45,6.33,5.6))
QG=['qg','mural','part']
def quartel(): mural(T(.2,7.0,3.4))
@shot(1,'fim',*QG,*SB)
def f(t,d,e):
    quartel(); lt('qg',(0,0,1.2)); motes(t,(0,1,2.5)); SP.pose((0,0,0),0,t=t,mouth=e['C'],smile=1,brow=.1,browt=.25,lid=.12+blink(t)*.8,lidt=.15,feet={4:(1.15,-.95,1.75+.3*sin(t*9))},headt=.1*sin(t*3)); cam((0,-7.4,1.5),(0,0,1.9),45,2.4,(0,-.6,1))
# ================= EPISODIO 2 =================
@shot(2,'thumb',*QG,'felpudo',*SB)
def f(t,d,e):
    quartel(); lt('qg',(0,0,1.4),1.15); motes(t,(0,1,2.5)); FL.pose((1.3,-.9,0),-.3,0,(-.4,.2),.7,t,1.05); SP.pose((-.55,-.3,0),.1,t=t,mouth=max(e['C'],.6*(t<.34)),smile=.8,brow=-.4,browt=.4,lid=.2,lidt=.22,low=.15,feet={0:(-1.7,-.6,2.5+.12*sin(t*9))}); cam((0,-9.2+.4*ease(t/d),1.7),(0,0,1.8),41,2.6,(0,-1,1))
@shot(2,'qg',*QG,'felpudo',*SB)
def f(t,d,e):
    quartel(); u=ease(t/d); lt('qg',(0,0,1.4)); motes(t,(0,1,2.5)); FL.pose((1.7,-.2,0),-.5,0,(-.2,0),.2,t,1.1,squash=.1*sin(t*5)); SP.pose((-.7,.2,0),.25*ease((t-d*.6)*2),t=t,mouth=e['C'],brow=-.1,browt=.2,lid=.1+blink(t),look=(.6*ease((t-d*.72)*3),0),headt=.06*sin(t*3)); cam((3.2-3*u,-12+2.2*u,2.6),(.2,1,2.4),40,3.)
@shot(2,'bola',*QG,'felpudo','aranha','laco')
def f(t,d,e):
    quartel(); lt('qg',(.4,-.4,.9)); motes(t,(0,0,2)); FL.pose((.4,-.7,0),.0,e['F'],(-.4+.3*(t>d*.6),.2),.6+.3*sin(t*5),t,1.3,.12*sin(t*3)); SP.pose((-2.3,1.5,0),.6,t=t,lid=blink(t,1),brow=.1,look=(.3,0)); cam((.6,-6.2,1.4),(.1,-.4,1.15),50,2.,(.4,-1.3,.8))
@shot(2,'isca',*QG,'felpudo',*SB)
def f(t,d,e):
    quartel(); lt('qg',(.2,0,1.2)); motes(t,(0,0,2)); k=ease((t-d*.42)*5); FL.pose((1.3,-.5,.5*max(0,sin((t-d*.45)*7))*(t>d*.45)*(t<d*.45+.45)),-.7+.5*k,e['F'],(-.5,.3),1.5*k,t,1.15); SP.pose((-.75,0,0),.45,t=t,mouth=e['C'],smile=1.3,brow=-.1,browt=.3,lid=.3,lidt=.1,low=.2,look=(.4,-.15),headt=.1); cam((.1,-7.6,1.7),(.25,0,1.45),36,2.4)
@shot(2,'plano1','sala','janela','teiona','part','postes',*SB)
def f(t,d,e):
    lt('dia',(0,1,2.5)); motes(t,(0,0,3)); k=ease(t/(d*.6)); put(bigweb,T(0,2.4,3.5)@R(.0,'Z')@Sc(1.12*k)); SP.pose((-1.3,-.9,0),.2,t=t,mouth=e['C'],smile=1,brow=.2,browt=.25,lid=.1+blink(t),feet={4:(-.1,-1.4,1.9+.2*sin(t*8))},headt=.1*sin(t*3)); cam((1.0-1*t/d,-12.4,2.6),(0,1,2.3),42,3.2,(-.8,-.8,1.5))
@shot(2,'comeu','sala','janela','teiona','turbo','part','postes',*SB)
def f(t,d,e):
    k=ease((t-.5)/.7); lt('dia',(0,1,2.5)); TB.led(RED,8); y=mix(11,3.6,ease(t/1.0)); TB.pose((0,y,0),0,.28,1,t,.36,talk=e['T'],fill=1+.3*k); s=1.12*(1-k); put(bigweb,T(.0,mix(2.4,y-1.3,k),mix(3.5,.45,k))@R(k*7,'Y')@Sc(s,1,s)); wind((0,y-1.3,.4),(0,-1,3),6,t,1.6*(1 if t<d*.7 else .3)); a=t>d*.55
    SP.pose((-1.25,-2.4,0),.0 if a else 2.4,t=t,mouth=e['C'],brow=.2 if a else 1,browt=-.1,lid=.5 if a else 0,look=(0,0)); cam((.5,-12.2,2.3),(-.2,1,2.1),42,3.2,(-1.4,-2.6,1.2) if a else (0,2,1.5))
@shot(2,'plano2','sala','janela','turbo','part',*SB)
def f(t,d,e):
    lt('dia',(0,-1,2.2)); motes(t,(0,0,3)); TB.led(CY,2); TB.pose((.9,3.2,0),pi-.35,.05,0,t,0,open=.1); k=t>d*.70; u=t/d
    SP.pose((-1.05+.85*sin(t*1.6)*(1-ease((t-d*.62)/.6)),-1.5,0),0 if k else .9*cos(t*1.6),t=t,mouth=e['C'],brow=1 if k else 0,browt=-.3 if k else .25,lid=-.12 if k else .15,look=(0,0) if k else (.4*sin(t*4),-.2),squash=-.1 if k else 0); cam((0,mix(-9.6,-8.0,ease((u-.66)*6)),2.3),(-.5,0,1.8),36,2.8,(-1,-1.9,1))
@shot(2,'moderno','sala','janela','turbo','felpudo','part')
def f(t,d,e):
    lt('dia',(0,-.5,1)); motes(t,(0,0,2)); TB.led(CY,2); TB.pose((1.2,4.2,0),pi-.35,.05,0,t,0,open=.1); FL.pose((-.1,-.6,0),.1,e['F'],(0,0),.5,t,1.3,.15*sin(t*3)); cam((0,-6.0,1.2),(0,-.3,1.15),50,2.,(0,-1.2,.8))
@shot(2,'plano3',*QG,'meia','felpudo',*SB)
def f(t,d,e):
    quartel(); k=ease((t-d*.68)/.4); lt('qg',(0,.4,1.6),1-.35*k); motes(t,(0,1,2.5)); sock(T(.9,1.6,.05+2.5*(1-k)*0+5*(1-k))@R(t*.9,'Z')@Sc(1.05))
    if k>0: li('ex',(.9,.2,6.4),(.9,1.6,1.5),420*k,(1,.85,.5))
    FL.pose((2.1,-.2,0),-.3+.0,0,(-.3,.3),.8*k,t,.95); SP.pose((-1.25,-.2,0),.15+.35*k,t=t,mouth=e['C'],smile=.6,brow=-.2,browt=.35,lid=.15,lidt=.2,look=(.4*k,.1)); cam((.2,-10.4+1.4*ease(t/d),2.2),(.2,.8,2.2),36,2.8,(-.6,-.2,1.4))
@shot(2,'entope',*QG,'meia','felpudo',*SB)
def f(t,d,e):
    quartel(); lt('qg',(0,0,1.2)); motes(t,(0,0,2)); sock(T(.15,2.4,.05)@R(.5,'Z')); a=t>d*.5; FL.pose((1.05,-.7,0),.35,e['F'],(.4,.1),.5,t,1.15); SP.pose((-.8,-.2,0),-.3 if not a else .1,t=t,mouth=e['C'],smile=1.5,brow=.1,browt=.3,lid=.15,lidt=.2,look=(.45,0) if not a else (0,0),headt=.12*sin(t*6)*a); cam((0,-7.2,1.6),(.1,0,1.5),35,2.2,(0,-.9,1))
@shot(2,'atras',*QG,'turbo','meia','felpudo',*SB)
def f(t,d,e):
    quartel(); k=ease(t/.8); lt('qg',(0,0,1.4),1-.55*k); li('rim',(0,3.5,3),(0,-1,.8),700*k,(1,.06,.03)); TB.led(RED,13*k); TB.pose((0,4.1,.9),0,1.12,.6,t,.4,talk=e['T'],open=k,sc=.8); sock(T(-2.9,1.4,0)@R(.6,'Z')); wind((0,2.5,.4),(0,-4,1),5,t,.6)
    a=t>1.0; FL.pose((1.45,-1.2,0),-.1,e['F'],(-.45*sin(t*3)*a,0),1.4*a,t,1.1,.04*sin(t*18)*a); SP.pose((-1.25,-.8,0),.05,t=t,brow=1*a,browt=-.35*a,lid=.1-.2*a,look=(.55*a,0),mouth=.2*a); cam((0,-8.4,1.5),(0,0,1.9),35,2.8,(0,-1.4,1),sh=.02*a,t=t)
@shot(2,'corre','sala','janela','turbo','felpudo','part',*SB)
def f(t,d,e):
    y=0; lt('ameaca',(0,-2,1.8),1.5); w=t*9; TB.led(RED,11); TB.pose((.4*sin(t*2),6.0-1.8*t/d,0),.08*sin(t*3),.35,1,t,.42,talk=.4)
    for n in('sala',): pass
    wind((0,4,.5),(0,-9,1.5),8,t,2.4); SP.pose((-.95+.2*sin(t*3),-2.4,.12*abs(sin(t*14))),.08*sin(t*7),-.1,t=t,walk=t*2.5,mouth=max(.35,e['C']),brow=1,browt=-.35,lid=-.12,look=(.5*sin(t*4),0)); FL.pose((1.15,-1.7+.7*t/d,.45*abs(sin(t*8))),.1,.6,(-.3,0),1.5,t,1.05,squash=.25*cos(t*16)); cam((0,-9.6,1.2),(0,0,2.3),34,3.,(0,-2.2,1),sh=.09,t=t,roll=.03*sin(t*5))
@shot(2,'levado','sala','janela','turbo','felpudo','part')
def f(t,d,e):
    u=min(1,t/(d*.72)); k=u**2.2; lt('ameaca',(0,1,1.8),1.35); TB.led(RED,11); TB.pose((0,4.0,0),0,.28,1,t,.42,talk=.7*(u>=1),fill=1.2+.3*(u>=1)); wind((0,2.7,.45),(0,-5,2.),6,t,2.2); FL.pose((.6*sin(u*5)*(1-u),mix(-3.4,2.7,k),mix(1.3,.1,k)),0,max(.6,e['F']),(0,.2),1.6,t,mix(1.35,.3,k) if u<1 else .001,t*5*u); cam((-.5,-9.4,1.7),(0,1,1.9),42,3.,(0,mix(-3,2.5,k),1.2),sh=.05,t=t)
@shot(2,'raiva','sala','janela','part',*SN)
def f(t,d,e):
    u=ease(t/d); lt('noite',(0,0,1.4),1.2-.1*u); li('rim',(3.5,4.5,4.5),(0,0,1),900*u+200,(1,.3,.1)); motes(t,(0,0,2)); a=t/d>.34; SP.pose((0,0,0),0,t=t,mouth=e['C'],brow=.4 if not a else -.55,browt=-.35 if not a else .48,lid=.2,lidt=-.15 if not a else .3,low=.2,look=(0,-.25*(not a)),headt=.0); cam((0,mix(-7.6,-4.5,u),1.0),(0,-.3,1.25),50,1.9)
@shot(2,'fim',*QG,*SN)
def f(t,d,e):
    quartel(); lt('qg',(0,0,1.2)); li('rim',(3.6,3.6,4),(0,0,1.2),600,(1,.15,.06)); motes(t,(0,1,2.5)); SP.pose((0,0,0),0,t=t,mouth=e['C'],brow=-.4,browt=.42,lid=.2,lidt=.25,low=.15,smile=.8,feet={4:(1.2,-1.0,1.9+.12*sin(t*8))}); cam((0,-7.4,1.4),(0,0,1.9),45,2.4,(0,-.6,1))
# ================= EPISODIO 3 =================
@shot(3,'thumb','sala','janela','turbo','meia','part',*SN)
def f(t,d,e):
    lt('duelo',(0,-1,1.6)); TB.led(RED,10); TB.pose((0,4.4,0),0,.28,.5,t,.4,talk=.3); motes(t,(0,0,3)); sock(T(1.45,-1.2,.05)@R(-.5,'Z')@R(.12,'X')@Sc(.85)); SP.pose((-.75,-1.7,0),.12,t=t,mouth=max(e['C'],.6*(t<.34)),smile=1,brow=-.45,browt=.45,lid=.2,lidt=.28,low=.15,feet={4:(.75,-1.6,1.5)}); cam((0,-10.4+.4*ease(t/d),1.3),(0,0,1.95),43,2.6,(0,-2,1))
@shot(3,'duelo','sala','janela','turbo','bolinha','part',*SN)
def f(t,d,e):
    u=ease(t/d)
    if 0<=t-d*.45<1/FPS: corte()
    lt('duelo',(0,0,2),1.1); TB.led(RED,8); TB.pose((0,8.2,0),0,.22,.1,t,.34); motes(t,(0,0,3)); put(BOL,T(mix(-5.5,6.5,t/d),2.6,.55+.35*abs(sin(t*4)))@R(t*4,'Y')); SP.pose((0,-3.6,0),pi+.0,t=t,brow=-.4,browt=.4,lid=.2) if t<d*.45 else SP.pose((0,-3.6,0),0,t=t,mouth=e['C'],brow=-.4,browt=.42,lid=.2,lidt=.25,look=(0,0))
    if t<d*.45: cam((.9,-10.8,1.0),(0,2,2.7),40,3.4,(0,-3.4,1.2))
    else: cam((-.3,-9.2+.6*u,1.15),(0,-3.4,1.5),45,2.,(0,-4.2,1))
@shot(3,'persist','sala','janela','turbo','part')
def f(t,d,e):
    lt('duelo',(0,3,1.8),1.15); motes(t,(0,1,2)); TB.led(RED,8+8*e['T']); TB.pose((0,4.4,0),0,.24,.3,t,.40,talk=e['T'],look=.4*sin(t*2)); cam((.5,-4.6+.7*ease(t/d),1.1),(0,3,2.3),40,2.6)
@shot(3,'nome','sala','janela','part',*SN)
def f(t,d,e):
    lt('duelo',(0,0,1.2)); motes(t,(0,0,2)); SP.pose((0,0,0),0,t=t,mouth=e['C'],brow=-.5,browt=.48,lid=.25,lidt=.3,low=.2); cam((0,-4.9+.8*ease(t/d),1.1),(0,-.4,1.12),50,1.8)
@shot(3,'potencia','sala','janela','turbo','part')
def f(t,d,e):
    k=ease((t-d*.45)/.6); lt('ameaca',(0,3,2.4),1.4); TB.led(RED,9+12*k); TB.pose((0,4,0),0,.28-.1*k,.3+1.2*k,t,.44,talk=max(e['T'],k*.9)); wind((0,2.7,.45),(0,-7,2),8,t,.5+2.2*k); cam((-1.6,-7.4,.8),(0,3,3.1),36,3.,(0,2.6,1.4),sh=.09*k,t=t)
@shot(3,'puxa','sala','janela','turbo','meia','fio','part',*SN)
def f(t,d,e):
    k=ease(t/.6); lt('ameaca',(0,-1,2),1.4); TB.led(RED,11); TB.pose((-1.0,5.4,0),0,.28,1.2,t,.44,talk=.7); wind((-1,4.1,.45),(1,-6,2.4),7,t,2.4); j=.05; p=V((-.35+j*sin(t*18),-1.7+.25*sin(t*3),.35+j*cos(t*15))); sock(T(1.35,-2.3,.15)@R(-.4,'Z')@R(-.22-.05*sin(t*11),'X')@Sc(.85))
    fio(0,(p.x+.3,p.y-.2,p.z+.8),(1.35,-2.3,1.6)); fio(1,(p.x-.3,p.y-.4,p.z+.6),(-3.2,-7,.05)); fio(2,(p.x,p.y-.4,p.z+.6),(1.2,-8,.05)); SP.pose(tuple(p),.1,.18,.07*sin(t*11),t=t,mouth=e['C'],smile=1.3,brow=-.3,browt=.42,lid=.12,lidt=.2,flail=.12); cam((.7,-10.0,1.7),(0,0,2.1),37,3.,(0,-2.4,1.2),sh=.05,t=t)
@shot(3,'come','sala','janela','turbo','meia','part',*SN)
def f(t,d,e):
    lt('ameaca',(0,0,2),1.45); g=(t-d*.52)/.75; TB.led(RED,11); TB.pose((0,4.6,0),0,.28,1.2 if g<1 else .4,t,.44 if g<1 else -.35,talk=.7,open=1); wind((0,3.4,.45),(0,-6,2.4),7,t,2.4 if g<1 else .2)
    if g<0: m=T(1.25,-1.7,.9)@R(2.2*t/(d*.52)*0+.3*sin(t*9),'Y')@Sc(.85)
    elif g<1: k=g**1.5; m=T(mix(1.25,0,k),mix(-1.7,3.0,k),mix(1.4,.35,k)+1.6*sin(pi*g))@R(g*9,'X')@R(g*3,'Y')@Sc(mix(.85,.55,k))
    else: m=T(0,4.0,.45)@R(pi/2,'X')@R(.2*sin(t*14),'Z')@T(0,0,-.9)@Sc(.62)
    sock(m); SP.pose((-.5,-1.9,0),.1 if g<0 else mix(.1,pi*.8,min(1,g*2)),t=t,mouth=e['C'],smile=1,brow=-.4,browt=.45,lid=.1,lidt=.2,feet={4:(1.1,-1.8,2.0+.2*sin(t*9)),5:(1.3,-1.3,1.7)} if g<0 else None); cam((-.6,-10.2,2.0),(0,.6,1.6),36,3.,(0,-2,1.2) if g<.3 else (0,2.6,1),sh=.04,t=t)
@shot(3,'erro','sala','janela','turbo','meia','part')
def f(t,d,e):
    lt('ameaca',(0,3,2),1.3); u=t/d; bl=int(t*7)%2; TB.led((1,.5,.02) if bl else RED,12*(.3+.7*bl)); TB.pose((0,4.4,0),.09*sin(t*11),.28+.08*sin(t*23),.8+1.6*u,t,-.38,talk=e['T'],look=.6*sin(t*15),fill=1.1+.5*u,tilt=.03*sin(t*27)); sock(T(0,4.0,.45)@R(pi/2,'X')@R(.35*sin(t*12),'Z')@T(0,0,-.9)@Sc(.66)); wind((0,3,.6),(0,-2,1.2),4,t,.3); cam((.4,-5.6,1.5),(0,3,2.6),38,2.6,(0,3,1.2),sh=.05+.09*u,t=t)
@shot(3,'bum','sala','janela','turbo','meia','felpudo','part','teiona')
def f(t,d,e):
    b=1.05; k=t-b
    if 0<=k<1/FPS: corte()
    if k<0:
        lt('ameaca',(0,3,3),1.3); TB.led(RED,14*(int(t*12)%2)); s=1+.05*sin(t*22); TB.pose((0,4.6,0),.05*sin(t*14),.2,2.2,t,-.4,fill=1.4+1.0*t,sc=s+.08*t); put(bigweb,T(0,0,-60)); nopart(); FL.pose((0,0,-40)); sock(T(0,4.2,.45)@R(pi/2,'X')@T(0,0,-.9)@Sc(.66)); cam((0,-9.6,1.7),(0,3,3.4),38,3.,sh=.05+.12*t,t=t)
    else:
        fl_=math.exp(-k*5); lt('dia',(0,3,3),1.05+2.2*fl_); li('ex',(0,2,4),(0,-4,3),2600*fl_,(1,.7,.35)); TB.led(CY,.5); TB.pose((0,4.6,0),.1,.5+.1*math.exp(-k*3)*sin(k*20),0,t,-.3,open=.12,fill=0.02); burst((0,3.6,3.6),k,10); u=min(1,k/1.5); FL.pose((mix(0,1.1,u),mix(3,-3.0,u),mix(3.6,.0,u)+3.2*sin(pi*u)),0,.8,(0,.2),1.5,t,1.2,pitch=4*pi*u); sock(T(mix(0,-1.9,u),mix(3,-1.6,u),mix(1,.5,u)+4.2*sin(pi*u))@R(4*pi*u+1.2,'X')@Sc(.85)); s=min(1.,k*1.6)*1.0; put(bigweb,T(0,2.4-1.5*k,4.6+1.2*k-1.3*k*k)@R(k*1.5,'Y')@R(.6*k,'X')@Sc(s)); cam((0,-9.6,1.7),(0,2,3.2),38,3.2,sh=.2*math.exp(-k*3),t=t)
@shot(3,'voltei','sala','janela','felpudo','part','aranha','bandana')
def f(t,d,e):
    lt('dia',(0,-.5,1.1)); motes(t,(0,0,2)); h=.5*abs(sin(t*6)); FL.pose((.55,-.8,h if t<.9 else .06*abs(sin(t*9))),-.1,e['F'],(-.2,.2),1.2,t,1.3,.1*sin(t*5),squash=.12*cos(t*12)); SP.pose((-1.6,.9,0),.45,t=t,mouth=.35*(t<1),smile=1.6,brow=.7,browt=-.2,lid=blink(t),look=(.3,-.1)); cam((.3,-7.0,1.5),(-.1,-.2,1.4),38,2.2,(.4,-1.2,1))
@shot(3,'vitoria','sala','janela','turbo','felpudo','meia','part',*SN)
def f(t,d,e):
    u=ease(t/d); lt('duelo',(0,2.5,2.8),1.05); motes(t,(0,1,3)); TB.led(CY,.6); TB.pose((0,4.4,0),.12,.62,0,t,-.3,open=.1,fill=.05); FL.pose((-2.4,1.6,0),.3,0,(.2,.4),.6,t,1.0,squash=.12*sin(t*9)); sock(T(2.6,2.2,.3)@R(1.2,'X')@Sc(.8)); SP.pose((0,3.6,1.36),0,t=t,mouth=e['C'],smile=1.2,brow=-.2,browt=.3,lid=.25,lidt=.15,look=(0,-.1),feet={4:(1.05,3.0,3.6)},reach=1.25,sc=.95); cam((-1.4+1.4*u,-8.2,1.2),(0,3,2.8),37,2.8,(0,3,2.4))
@shot(3,'ajudar','sala','janela','turbo','part')
def f(t,d,e):
    lt('noite',(0,3,1.6),1.1); motes(t,(0,1,2)); k=ease(t/.8); TB.led((.2,.5,1),4*k+3*e['T']); TB.pose((0,4.4,0),.06*sin(t*1.3),.45,0,t,-.42,open=.62*k,talk=e['T'],fill=.05,look=.2*sin(t)); cam((0,-4.0+.6*ease(t/d),1.3),(0,3,1.7),42,2.2)
@shot(3,'pena','sala','janela','felpudo','part',*SN)
def f(t,d,e):
    lt('dia',(0,0,1.1),.85); motes(t,(0,0,2)); FL.pose((1.75,1.1,0),-.3,0,(-.3,.1),1.0,t,1.05,.1*sin(t*2)); SP.pose((-.3,0,0),0,t=t,mouth=e['C'],brow=.5,browt=-.45,lid=.25+blink(t),lidt=-.25,look=(.1,-.25),headt=.14); cam((0,-5.6,1.1),(.1,-.2,1.15),43,2.)
@shot(3,'paz','sala','janela','turbo','teiona','felpudo','laco','aranha','fio','part')
def f(t,d,e):
    u=ease(t/d); lt('dia',(0,2.5,3),1.05); motes(t,(0,1,3)); x=.5*sin(t*.9); TB.led(CY,6+6*e['T']); TB.pose((x,3.6,0),.1*sin(t*.9),.12,.12,t,-.12,talk=e['T'],fill=.4); K=TB.K; put(bigweb,TB.B@T(1.15,-.15,3.6)@R(-.2,'Z')@Sc(.42)); q=TB.B@V((0,-.5,1.38)); SP.pose((q.x,q.y+.1,q.z),.05,t=t,mouth=e['C'],smile=1.6,brow=.3,browt=-.1,lid=.35+.6*blink(t),sc=.85,plant=False,headt=.1*sin(t*2),reach=1.2,bowroot=False)
    for o in SP.bow: put(o,K@T(.55,-.95,5.3)@Sc(1.9))
    for i in range(4): fio(i,(0,0,-40),(0,0,-41))
    FL.pose((-2.3+.3*x,.6,.15*abs(sin(t*5))),.3,0,(.3,.3),.6,t,1.05); cam((1.2-1.6*u,-9.0,2.4),(0,2.4,3.1),36,3.,(0,2.2,2.4))
@shot(3,'sombra','sala','janela','felpudo','aranha','bandana','chinelo','part')
def f(t,d,e):
    k=ease(t/1.4); a=t>d*.45; z=(t-d+.62)/.5; lt('dia',(0,-.5,1.3),dim=1-.55*k); motes(t,(0,0,2)); FL.pose((1.15,-.5,0),-.1,e['F'],(-.1,.6),1.3,t,1.15,.03*sin(t*14)); SP.pose((-.85,0,0),.1,-.16,t=t,mouth=e['C'],brow=1,browt=-.42,lid=-.12,look=(.1,.55),squash=.1*k)
    zz=mix(4.6,3.9,k) if z<0 else mix(3.9,1.0,min(1,z)**2); put_ch(T(.1,mix(1.2,-1.6,max(0,min(1,z))),zz+.35)@R(1.1-.8*max(0,min(1,z)),'X')@R(.12*sin(t*2),'Y')@Sc(1.25)); cam((0,-9.0,1.0),(0,0,2.6),37,3.2,(0,-.8,1.1),sh=.03*k,t=t)
def put_ch(m):
    for o in CH: put(o,m)
@shot(3,'fim',*QG,'felpudo',*SB)
def f(t,d,e):
    quartel(); lt('qg',(0,0,1.2),1.1); motes(t,(0,1,2.5)); FL.pose((1.6,-.3,0),-.25,0,(-.1,.1),.4,t,1.0,squash=.1*sin(t*7)); SP.pose((-.5,0,0),0,t=t,mouth=e['C'],smile=1.2,brow=.5,browt=-.1,lid=blink(t)*.9,feet={0:(-1.65,-1.0,1.8+.3*sin(t*9))},headt=.12*sin(t*3)); cam((0,-8.0,1.5),(0,0,2.05),36,2.4,(0,-.6,1))
# postes da teiona e bola de poeira rolante
for x in(-3.7,3.7): cyl('postes',Mt['wood2'],.3,9,(x,2.4,4.5),r2=.38)
BOL=sph('bolinha',Mt['dust'],.5,seg=16); hair(BOL,1500,.4,Mt['dust'],.013,.25,2)
