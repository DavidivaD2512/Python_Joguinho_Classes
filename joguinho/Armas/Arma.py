from random import random
from funcoes_texto import print_lento

# Classe genérica de arma
class Arma:
    def __init__(self, nome: str, dano: int, tipo_dano: str, taxa_critico: float):
        self.nome = nome
        self.dano = dano
        self.tipo_dano = tipo_dano
        self.taxa_critico = taxa_critico

    def ataque_basico(self, usuario, alvo):
        if random() < self.taxa_critico:
            dano_total = self.dano * 2
            print_lento(f'Ataque crítico! {usuario.nome} causa {dano_total} de dano {self.tipo_dano}.')
        else:
            dano_total = self.dano
            print_lento(f'{usuario.nome} atacou com {self.nome}. {alvo.nome} recebeu {dano_total} de dano {self.tipo_dano}!')

        alvo.vida_atual = max(0, alvo.vida_atual - dano_total)
        if alvo.vida_atual == 0:
            alvo.derrotado = True