"""Montagem do episodio 3: python montagem3.py dur|som|video|tudo PASTA_QUADROS PASTA_FALAS SAIDA"""
import numpy as np, montagem as m
m.SOM='som3';m.TXT=('EPISÓDIO 3  ·  CEM CONTRA UM','EPISÓDIO 4','“O preço”');m.TIT=lambda TL:(TL['A3'][0]+.2,TL['A3'][0]+3.4)
m.ORDEM=['A1','A2','A3','A4','A5','B1','B2','B3','B4','C1','C2','C3','C4','C5','C6','C7','C8']
V,Z,O,N='VASK','ZERO','ORRUN',''
m.R={'A1':(4.2,[('v1',.5,'dentro',['Zero...','CORRE!'],V)]),
'A2':(3.2,[('z1',.7,'zero',['Eu VOLTO por você!'],Z)]),
'A3':(6.2,[('n1',.7,'narra',['Cem caçadores,','com a minha cara.','E o primeiro da fila...','era EU.'],N)]),
'A4':(5.2,[('z2',.3,'fora',['Vask! Sou EU!'],Z),('v2',.3,'fora',['Eu SEI!','A perna é que não me obedece!'],V)]),
'A5':(3.0,[]),
'B1':(4.4,[('z3',1.62,'fora',['KADÚM! (PAREM!)'],Z)]),
'B2':(6.0,[('v3',1.0,'fora',['Eles te obedeceram.'],V),('z4',.5,'fora',['Porque essa ordem...','fui EU que escrevi.'],Z)]),
'B3':(8.0,[('v4',.4,'fora',['O que você fez, Zero?'],V),('z5',1.0,'fora',['Eu DESENHEI vocês.','Todos.','Um por um.'],Z)]),
'B4':(7.0,[('v5',.4,'fora',['Dez anos...','e era VOCÊ.'],V),('z6',.7,'fora',['Mas em você,','eu escondi um defeito.','A ESCOLHA.'],Z)]),
'C1':(5.8,[('o1',1.1,'alien',['O pai voltou para casa.','Cento e um... ACABE COM ELE!'],O)]),
'C2':(7.6,[('z7',.9,'fora',['Escolhe, Vask.'],Z),('v6',.7,'fora',['Eu não sou... o cento e um.','Eu sou o VASK!'],V)]),
'C3':(4.2,[('z8',.5,'fora',['Cem contra um...'],Z),('v7',.4,'fora',['Cem contra DOIS.'],V)]),
'C4':(4.8,[('v8',1.36,'fora',['E eu conheço alguém...','com FOME.'],V)]),
'C5':(3.8,[]),
'C6':(5.2,[('z9',.6,'fora',['Você é LOUCO!'],Z),('v9',.35,'fora',['Foi você que me DESENHOU!'],V)]),
'C7':(6.2,[('n3',.5,'narra',['Naquele dia, eu parei','de caçar o meu passado.','E fui caçar...','o ORRUN.'],N)]),
'C8':(5.4,[('o2',.7,'alien',['Isso...','Traga ele... até mim.'],O)])}
def efeito(f,p,u,d):
    c=lambda t0,w:np.clip(1-abs(u-t0)/w,0,1)
    if p=='A1':f+=c(2.95,.08)*60
    if p=='B1':f+=c(1.98,.10)*70
    if p=='C2':
        f[...,0]+=c(TA+.03,.22)*95;f+=c(TA+.03,.10)*50
    if p=='C8':
        f[...,2]+=(c(3.58,.07)+c(4.0,.09)+c(4.47,.14))*70
        if u>d-.10:f*=max(0,(d-u)/.10)
    return f
TA=5.3
m.efeito=efeito
if __name__=='__main__':m.principal()
