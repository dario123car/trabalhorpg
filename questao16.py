
from questao11 import personagem
#importa os atriputos da classe mae
class guerreiro (personagem):
    def receber_dano(self, quantidade):
        self.vida = self.vida - quantidade
        print(f"{self.nome} recebeu {quantidade} de dano! Vida restante: {self.vida}")
    def __init__(self,nome,vida,inventario,dano):
        super().__init__(nome,vida,inventario,)
        self.dano = dano
        self.arma = None
        
            