class guerreiro :
    def __init__(self,nome,vida,inventario,dano):
        self.nome = nome
        self.vida = vida
        self.inventario = inventario
        self.dano = dano
        self.arma = None
        
guerreiro_1 = guerreiro("Dario", 120,20, 30)

from questao7 import arma
espada = arma("Espada Longa", 20)
guerreiro_1.arma = espada   