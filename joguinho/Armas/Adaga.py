from .Arma import Arma
from funcoes_texto import print_lento

class Adaga(Arma):
    def __init__(self):
        super().__init__("Adaga de sangue", 15, "Cortante", 0.3)
        self.tem_ataque_especial = True

    def ataque_especial(self, usuario, alvo):
        if usuario.mana_atual < 33:
            print_lento('Mana insuficiente para usar o especial.')
            return
        usuario.mana_atual -= 33
        alvo.aplicar_sangramento(2, 10)


        alvo.vida_atual = max(0, alvo.vida_atual - self.dano)
        print_lento(f'{usuario.nome} usou o ataque especial da {self.nome}!\n {usuario.nome} causa {self.dano} de dano {self.tipo_dano} e deixa {alvo.nome} sangrando!.')
        if alvo.vida_atual == 0:
            alvo.derrotado = True

