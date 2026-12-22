# (cena, texto, pausa depois). {legenda|fala}
L=[
("hook","Olhe bem para o seu cachorro.",.15),
("hook","Ele é, basicamente, um lobo!",.2),
("hook","Mais de {99%|noventa e nove por cento} do DNA é igual.",.2),
("hook2","Então, como é que isso... virou isso?",.35),
("ice","Era do Gelo. Mais de {15|quinze} mil anos atrás.",.2),
("ice","Uma linhagem de lobos, hoje extinta, disputava comida com os humanos.",.3),
("camp","A principal hipótese? Os lobos menos medrosos chegavam perto dos acampamentos, atrás de restos de carne.",.2),
("camp2","Os agressivos eram expulsos!",.12),
("camp2","Os mansos comiam, sobreviviam, e tinham filhotes.",.3),
("bond","Geração após geração, nasceu uma parceria.",.15),
("bond","Ele dava o alarme. Nós dávamos comida e calor.",.25),
("grave","Na Alemanha, há {14|quatorze} mil anos, um filhote foi enterrado junto com duas pessoas.",.2),
("grave","Já não era só um bicho. Era família.",.4),
("starch","E o corpo mudou! Muitos cães ganharam cópias extras de um gene que digere amido.",.15),
("starch","Ele evoluiu para comer o nosso pão!",.35),
("fox","Dá para repetir isso? Em {1959|mil novecentos e cinquenta e nove}, na Sibéria, cientistas testaram com raposas.",.15),
("fox","A regra: só as mais mansas tinham filhotes.",.2),
("fox2","Em poucas gerações, elas abanavam o rabo!",.12),
("fox2","Depois, surgiram orelhas caídas e manchas no pelo.",.35),
("mut","Nos cães, uma mutação encurtou as patas: nasceu o salsicha!",.15),
("mut2","Outra, em um gene de crescimento, ajudou a criar os cães minúsculos.",.35),
("vic","No século {19|dezenove}, virou moda: concursos, raças padronizadas, e cruzamento entre parentes.",.2),
("breeds","Hoje, são mais de {300|trezentas} raças!",.15),
("price","Mas teve um preço: focinhos tão achatados, que muitos mal conseguem respirar.",.4),
("end","De predador, a melhor amigo.",.2),
("end","Nós mudamos o lobo. E ele mudou a gente.",.3),
("cta","Agora comenta: qual é a raça do seu?",.6),
]
import re
def spoken(t): return re.sub(r"\{([^|]*)\|([^}]*)\}",r"\2",t)
def tokens(t):
    out=[]
    for m in re.finditer(r"\{([^|]*)\|([^}]*)\}(\S*)|(\S+)",t):
        out.append((m[1]+m[3],m[2]+m[3]) if m[1] else (m[4],m[4]))
    return out
