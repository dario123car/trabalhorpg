def dano_total(self):
        if self.arma:
            return self.dano + self.arma.dano
        else:
            return self.dano
