from questao4 import monstro
class FabricaDeMonstros:
    @staticmethod
    def goblin_padrao():
        return monstro(
        nome="Goblin",
            vida=40,
            dano=8)