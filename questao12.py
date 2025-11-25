@property
def vida(self):
        return self._vida

@vida.setter
def vida(self, valor):
        if valor < 0:
            self._vida = 0
        else:
            self._vida = valor