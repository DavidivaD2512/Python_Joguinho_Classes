from funcoes_texto import print_lento

# Classe genérica de personagem
class Personagem:
    def __init__(self, nome: str, vida_max: int, dano: int):
        self.nome = nome
        self.vida_atual = vida_max
        self.vida_max = vida_max
        self.dano = dano
        # permite que o personagem tenha um status de sangramento
        self.sangrando = False
        self.sangramento_stack = 0
        self.sangramento_dano = 0
        self.derrotado = False # Indica se o personagem foi derrotado

    # Método de ataque desarmado genérico
    def soco(self, alvo):
        if alvo.vida_atual - self.dano <= 0:
            alvo.vida_atual = 0
            alvo.derrotado = True
            print_lento(f'{self.nome} socou.')
        else:
            alvo.vida_atual -= self.dano
            print_lento(f'{self.nome} socou. {alvo.nome} recebeu {self.dano} de dano!')

    # Método para aplicar sangramento
    def aplicar_sangramento(self, stacks, dano):
        self.sangrando = True
        self.sangramento_stack = min(3, self.sangramento_stack + stacks)
        self.sangramento_dano = dano

    # Método para processar efeitos de status
    def processar_status(self):
        # atualemnte apenas o sangramento é processado, é possível adicionar mais efeitos no futuro
        if self.sangrando and self.sangramento_stack > 0:
            dano_total = self.sangramento_dano * self.sangramento_stack
            self.vida_atual = max(0, self.vida_atual - dano_total)
            print_lento(f"{self.nome} sofre {dano_total} de dano por sangramento ({self.sangramento_stack} stacks).")
            self.sangramento_stack -= 1
            if self.vida_atual == 0:
                self.derrotado = True


