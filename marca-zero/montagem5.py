"""Montagem do episodio 5: python montagem5.py dur|som|video|tudo PASTA_QUADROS PASTA_FALAS SAIDA"""
import numpy as np, montagem as m
m.SOM='som5';m.CONT='FIM';m.TXT=('EPISÓDIO 5  ·  FINAL','Obrigado por assistir','“Agora a gente escolhe.”');m.TIT=lambda TL:(TL['A3'][0]+.2,TL['A3'][0]+3.4)
m.ORDEM=['A1','A2','A3','B1','B2','B3','B4','B5','C1','C2','C3','C4','C5','C6','C7','D1','D2','D3']
V,Z,O,U,N='VASK','ZERO','A MARCA','UM',''
m.R={'A1':(5.0,[('z1',1.7,'fora',['Aquilo não é uma nave.','É o DONO.'],Z)]),
'A2':(5.6,[('o1',1.0,'alien',['Cento e um... venha.','Volte pra CASA.'],O)]),
'A3':(6.2,[('n1',.7,'narra',['Cem cópias. Um dono.','E eu... cego de um OLHO.'],N)]),
'B1':(8.0,[('u1',.5,'dentro',['Ele não quer te matar, Vask.','Ele quer se COMPLETAR.'],U),('z2',.5,'fora',['O anel é cortado...','porque falta uma PEÇA.'],Z)]),
'B2':(7.0,[('u2',.4,'dentro',['A peça... é VOCÊ.'],U),('v1',2.1,'fora',['Isso nunca foi uma marca.','É uma CHAVE!'],V)]),
'B3':(10.0,[('z3',.4,'fora',['Se o anel fechar,','ele acorda MILHÕES de você!'],Z),('v2',.3,'fora',['Então eu vou lá em cima.'],V),('z4',.35,'fora',['Vask... você nunca falhou','num contrato.'],Z),('v3',.4,'fora',['Eu sei. Tá na HORA.'],V)]),
'B4':(6.4,[('z5',.9,'fora',['Eu devia ter voltado por você.'],Z),('u3',.35,'fora',['Briga comigo depois.','Agora... ATIRA!'],U)]),
'B5':(3.7,[]),
'C1':(5.4,[('n2',.6,'narra',['Cem contratos. Cem capturas.','Eu nunca falhei.'],N)]),
'C2':(5.6,[('o2',1.1,'alien',['Cento e um...','contrato CUMPRIDO.'],O)]),
'C3':(6.8,[('v4',1.2,'fora',['Toda coleira...','tem DUAS pontas.'],V),('v5',.55,'fora',['ZERO! AGORA!'],V)]),
'C4':(3.0,[('k1',1.05,'fora',['KADÚM! (PAREM!)'],Z)]),
'C5':(5.4,[]),'C6':(5.0,[]),
'C7':(4.6,[('z6',3.35,'fora',['Te PEGUEI!'],Z)]),
'D1':(8.6,[('z7',1.2,'fora',['Essa aqui... não tem dono.'],Z),('v6',.9,'fora',['Contrato... perdido.'],V),('z8',.35,'fora',['O primeiro?'],Z),('v7',.4,'fora',['O primeiro.'],V)]),
'D2':(6.6,[('z9',.9,'fora',['E agora, Vask?'],Z),('v8',.6,'fora',['Agora... a gente ESCOLHE.'],V)]),
'D3':(11.0,[('n3',.8,'narra',['Meu nome é VASK.','Foram cem contratos,','cem capturas...','e UMA falha.'],N),('n4',.6,'narra',['A melhor coisa que eu já fiz.'],N)])}
def efeito(f,p,u,d):
    c=lambda t0,w:np.clip(1-abs(u-t0)/w,0,1)
    if p=='A1':f[...,2]+=c(1.17,.25)*60;f[...,1]+=c(1.17,.25)*28;f+=c(1.17,.10)*50
    if p=='B2':f[...,2]+=c(3.57,.3)*40;f[...,1]+=c(3.57,.3)*16
    if p=='C3':f[...,2]+=np.clip((u-(d-.45))/.45,0,1)*50
    if p=='C4':f[...,2]+=c(1.2,.2)*60;f+=c(1.2,.09)*50
    if p=='C5':f[...,2]+=c(2.80,.5)*70;f[...,1]+=c(2.80,.5)*40;f+=c(2.80,.22)*110
    if p=='C7':f+=c(3.06,.07)*35
    if p=='D1':
        f[...,2]+=c(3.62,.3)*18;f[...,1]+=c(3.62,.3)*10
        if u<.6:f*=u/.6
    if p=='D3' and u<.35:f+=(1-u/.35)*40
    return f
m.efeito=efeito
if __name__=='__main__':m.principal()
