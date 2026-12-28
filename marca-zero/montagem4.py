"""Montagem do episodio 4: python montagem4.py dur|som|video|tudo PASTA_QUADROS PASTA_FALAS SAIDA"""
import numpy as np, montagem as m
m.SOM='som4';m.TXT=('EPISÓDIO 4  ·  O PREÇO','EPISÓDIO 5','“Marca Zero”');m.TIT=lambda TL:(TL['A3'][0]+.2,TL['A3'][0]+3.4)
m.ORDEM=['A1','A2','A3','A4','B1','B2','B3','B4','B5','C1','C2','C3','C4','C5','C6','C7','C8']
V,Z,O,U,N='VASK','ZERO','ORRUN','UM',''
m.R={'A1':(5.0,[('z1',.4,'fora',['Vask... a sua lente.'],Z),('v1',.25,'fora',['Ele tá me PUXANDO, Zero.'],V)]),
'A2':(4.6,[('z2',.5,'fora',['Então deixa puxar.','Toda coleira tem DUAS pontas.'],Z)]),
'A3':(6.2,[('n1',.4,'narra',['Dez anos ele me mandou caçar.','Naquele dia, eu levei a caça...','até ELE.'],N)]),
'A4':(4.6,[('v2',.85,'fora',['AGORA!'],V)]),
'B1':(5.2,[('z3',.6,'fora',['Eu conheço esse lugar.'],Z),('v3',.2,'fora',['Eu também.','E eu NUNCA estive aqui.'],V)]),
'B2':(6.8,[('o1',1.1,'alien',['Enfim em casa, Zero.','Cento e um... DE JOELHOS!'],O)]),
'B3':(4.0,[('z4',1.0,'fora',['Ele é só LUZ, Vask!'],Z)]),
'B4':(5.5,[('v4',3.45,'fora',['Quem... é você?'],V)]),
'B5':(7.6,[('u1',1.0,'dentro',['Você conhece a minha voz, Vask.','É a SUA.'],'???'),('u2',.7,'dentro',['Eu sou o número UM.'],U)]),
'C1':(9.0,[('z5',.4,'fora',['A primeira cópia.','Eu achei que você tinha morrido.'],Z),('u3',.35,'dentro',['Você me largou no escuro.','E no escuro...','eu aprendi a MANDAR.'],U)]),
'C2':(6.0,[('u4',.9,'dentro',['A liberdade tem um preço,','Cento e Um.','O preço... é ELE.'],U)]),
'C3':(6.6,[('z6',.5,'fora',['Tudo bem, Vask. Paga.'],Z),('v5',.8,'fora',['Eu pago.','Mas não com VOCÊ.'],V)]),
'C4':(4.4,[('z7',.5,'fora',['Vask, NÃO!'],Z)]),
'C5':(5.4,[('u5',.8,'dentro',['Você tá CEGO!'],U),('v6',.7,'fora',['Eu nunca enxerguei tão bem.'],V)]),
'C6':(3.2,[]),
'C7':(6.6,[('u6',.6,'dentro',['Vocês acham...','que EU sou o dono?'],U),('u7',.5,'dentro',['Olhem pra CIMA.'],U)]),
'C8':(6.9,[('n2',1.6,'narra',['No céu, tinha uma marca.','A mesma... do meu PEITO.'],N)])}
def efeito(f,p,u,d):
    c=lambda t0,w:np.clip(1-abs(u-t0)/w,0,1)
    if p=='B3':f+=c(2.87,.09)*70;f[...,0]+=c(2.9,.2)*50
    if p=='B4':f[...,0]+=c(2.12,.16)*90;f+=c(2.12,.10)*60
    if p=='C4':f[...,2]+=c(1.77,.2)*80;f+=c(1.77,.08)*110
    if p=='C6':f+=c(.75,.08)*80
    if p=='C8':
        f[...,2]+=c(4.27,.25)*60;f[...,1]+=c(4.27,.25)*28;f+=c(4.27,.10)*45
        if u>d-.10:f*=max(0,(d-u)/.10)
    return f
m.efeito=efeito
if __name__=='__main__':m.principal()
