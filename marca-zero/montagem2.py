"""Montagem do episodio 2: python montagem2.py dur|som|video|tudo PASTA_QUADROS PASTA_FALAS SAIDA"""
import numpy as np, montagem as m
m.SOM='som2';m.TXT=('EPISÓDIO 2  ·  CENTO E UM','EPISÓDIO 3','“Cem contra um”');m.TIT=lambda TL:(TL['A3'][0]+.2,TL['A3'][0]+3.4)
m.ORDEM=['A1','A2','A3','A4','A5','B1','B2','B3','B4','B5','C1','C2','C3','C4','C5','C6']
V,Z,O,N='VASK','ZERO','ORRUN',''
m.R={'A1':(3.2,[('v1',1.0,'dentro',['UM!'],V)]),
'A2':(5.4,[('z1',2.32,'zero',['Para de me copiar.'],Z),('v2',.22,'dentro',['Para VOCÊ!'],V)]),
'A3':(6.2,[('n1',.8,'narra',['Eu passei a vida','caçando os outros.','Nunca pensei que o outro...','fosse EU.'],N)]),
'A4':(6.2,[('z2',.75,'zero',['Esquerda!'],Z),('v3',.16,'dentro',['Eu sei!'],V)]),
'A5':(7.9,[('v4',2.9,'dentro',['Como você sabia dos CEM?'],V),('z3',.45,'zero',['Eu vi.','Pelos olhos deles.'],Z)]),
'B1':(5.7,[('z4',.65,'zero',['Toda cópia que acordava...','fugia.','E o Orrun mandava','alguém buscar.'],Z)]),
'B2':(3.4,[('v5',1.15,'dentro',['Mandava...','a mim.'],V)]),
'B3':(6.6,[('v6',.85,'dentro',['Esse aqui tá vazio.'],V),('z5',2.1,'zero',['Tá.','Faz DEZ ANOS.'],Z)]),
'B4':(5.8,[('v7',2.7,'dentro',['Não...','Eu sou o ORIGINAL.'],V)]),
'B5':(5.7,[('z6',.95,'zero',['Ninguém apagou','a sua memória, Vask.','Você nunca TEVE uma.'],Z)]),
'C1':(5.7,[('n2',1.35,'narra',['Dez anos correndo atrás','de um passado...','que NUNCA existiu.'],N)]),
'C2':(6.5,[('z7',.8,'zero',['Então começa agora.'],Z),('v8',1.7,'dentro',['Você fala igual a mim.'],V)]),
'C3':(6.0,[('o1',1.25,'alien',['Que cena bonita.','Cento e um... ACORDE!'],O)]),
'C4':(5.2,[('z8',2.55,'zero',['Vask?','Vask, me solta.'],Z)]),
'C5':(4.2,[('v9',.8,'dentro',['Eu não... consigo...','PARAR!'],V)]),
'C6':(5.6,[])}
def efeito(f,p,u,d):
    c=lambda t0,w:np.clip(1-abs(u-t0)/w,0,1)
    if p=='A1':f+=c(.40,.09)*75
    if p=='A2':f+=c(1.07,.08)*55
    if p=='B1' and u<.25:f*=u/.25
    if p=='B4':f+=c(1.45,.10)*30
    if p=='C4':f[...,2]+=(c(1.16,.06)+c(1.42,.08)+c(1.77,.10))*75
    if p=='C6':
        f[...,2]+=c(1.97,.12)*85
        if u>d-.10:f*=max(0,(d-u)/.10)
    return f
m.efeito=efeito
if __name__=='__main__':m.principal()
