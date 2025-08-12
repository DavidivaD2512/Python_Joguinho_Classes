from .Personagem import Personagem
from funcoes_texto import BarraDeVida

# Classe Inimigo que herda de Personagem
class Inimigo(Personagem):
    def __init__(self, nome: str, vida_max: int, dano: int):
        super().__init__(nome, vida_max, dano)
        self.barra_de_vida = BarraDeVida(self, tamanho=20, cor="red")