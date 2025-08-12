from .Personagem import Personagem
from Armas.Espada import Espada
from Armas.Adaga import Adaga
from funcoes_texto import BarraDeVida, print_lento, input_lento

# Classe Jogador que herda de Personagem
class Jogador(Personagem):
    def __init__(self, nome: str, vida_max: int, dano: int, mana_max: int):
        super().__init__(nome, vida_max, dano)
        self.mana_max = mana_max
        self.mana_atual = mana_max
        self.arma = Adaga()  # Equipando o jogador com uma espada por padrão
        self.barra_de_vida = BarraDeVida(self, tamanho=20, cor="green")

    # Método de ataque. Verifica se o jogador tem uma arma equipada e realiza o ataque adequado
    def ataque(self, alvo):
        if self.arma is None:
            self.soco(alvo)
        else:
            self.arma.ataque_basico(self.nome, alvo)

    # Método de ataque com magia
    def bola_de_fogo(self, alvo):
        custo = 33
        dano_magico = 30

        # Verifica se o jogador tem mana suficiente
        if self.mana_atual < custo:
            print_lento('Mana insuficiente para essa magia')
            return

        # Verifica se o ataque derrotará o inimigo
        if dano_magico >= alvo.vida_atual:
            alvo.vida_atual = 0
            alvo.derrotado = True
            self.mana_atual -= custo
            print_lento(f'{self.nome} lança bola de fogo.')
        else:
            self.mana_atual -= custo
            alvo.vida_atual -= dano_magico
            print_lento(f'{self.nome} lança bola de fogo. {alvo.nome} recebeu {dano_magico} de dano!') 

    # Método para recarregar mana
    def recarregar(self):
        if self.mana_atual < self.mana_max:
            self.mana_atual += 10
            print_lento(f'{self.nome} recarregou 10 de mana. Mana atual: {self.mana_atual}')
        else:
            print_lento(f'{self.nome} já está com mana máxima!')


    # Método de ação do jogador. Permite ao jogador escolher entre atacar, usar magia ou recarregar mana
    def acao(self, alvo):
        acao = input_lento(f'{self.nome} está preparado para atacar...\n[1] Ataque\n[2] Magia\n[3]Recarregar\nEscolha uma ação: ')
        if acao == '1':
            if self.arma.tem_ataque_especial:
                opcoes = input_lento(f'[1] Ataque Básico com {self.arma.nome}\n[2] Ataque Especial com {self.arma.nome}\nEscolha uma opção: ')
                if opcoes == '1':
                    self.arma.ataque_basico(self, alvo)
                elif opcoes == '2':
                    self.arma.ataque_especial(self, alvo)
                else:
                    print_lento('Opção inválida, digite novamente')
                    self.acao(alvo)
            else:
                self.ataque(alvo)
        elif acao == '2':
            self.bola_de_fogo(alvo)
        elif acao == '3':
            self.recarregar()
        else:
            print_lento('Ação inválida! Escolha novamente.')
            self.acao(alvo)