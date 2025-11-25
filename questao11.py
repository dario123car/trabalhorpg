class personagem:
    def __init__(self, nome, vida,inventario):
        self.nome = nome
        self.vida = vida
        self.inventario = inventario

from questao11 import personagem
#importa os atriputos da classe mae
class guerreiro (personagem):
    def __init__(self,nome,vida,inventario,dano):
        super().__init__(nome,vida,inventario,)
        self.dano = dano
        self.arma = None