from .Arma import Arma
from funcoes_texto import print_lento, input_lento

# Classe Espada que herda de Arma
class Espada(Arma):
    def __init__(self):
        super().__init__("Espada Longa", 20, "Cortante", 0.1)
        self.ataque_especial = False
        self.carregado = False # Espada pode ser carregada para um ataque mais forte

    # Método de ataque básico modificado para permitir carregar o ataque
    def ataque_basico(self, usuario, alvo):
        dano_total = 0

        if self.carregado:
            dano_total = self.dano * 3
            self.carregado = False
            print_lento(f'Ataque carregado!\n {usuario.nome} causa {dano_total} de dano {self.tipo_dano}.')
        else:
            # Pergunta se o jogador quer carregar o ataque
            carregar = input_lento(f'Carregar ataque com {self.nome}? custo: 40 de mana(S/N): ')
            if carregar.upper() == 'S':
                if usuario.mana_atual < 40:
                    print_lento('Mana insuficiente para carregar o ataque.')
                    return
                usuario.mana_atual -= 40
                print_lento(f'{usuario.nome} está carregando um ataque forte.')
                self.carregado = True
            else:
                super().ataque_basico(usuario, alvo)
        
        alvo.vida_atual = max(0, alvo.vida_atual - dano_total)
        if alvo.vida_atual == 0:
            alvo.derrotado = True