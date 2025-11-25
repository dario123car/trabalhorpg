def receber_dano(self, quantidade):
        self.vida = self.vida - quantidade
        print(f"{self.nome} recebeu {quantidade} de dano! Vida restante: {self.vida}")