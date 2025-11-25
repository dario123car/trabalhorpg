from questao11 import personagem
class mago(personagem):
    def atacar(self, alvo):
        print(f"{self.nome} conjurou uma bola de fogo em {alvo.nome}, causando {self.dano} de dano mágico!")
from questao11 import personagem
class arqueiro(personagem):
    def atacar(self, alvo):
        print(f"{self.nome} disparou uma flecha precisa em {alvo.nome}, causando {self.dano} de dano à distância!")