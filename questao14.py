def atacar(self, alvo):
    dano_arma = self.arma.dano if self.arma else 0
    dano_total = self.dano + dano_arma
    print(f"{self.nome} atacou {alvo.nome} causando {dano_total} de dano")
    alvo.receber_dano(dano_total)
