import os
import sys
import time

os.system("")

# Define a classe BarraDeVida para exibir barras de vida no terminal
class BarraDeVida:
    simbolo_vida = "█"
    simbolo_vida_perdida = "_"
    barreira = "│"
    cores: dict = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "magenta": "\033[95m",
        "cyan": "\033[96m",
        "white": "\033[97m",
        "default": "\033[0m"
    }

    def __init__(self, personagem, tamanho: int = 20, cor: str = "red") -> None:
        self.personagem = personagem
        self.tamanho = tamanho
        self.vida_max = personagem.vida_max
        self.vida_atual = personagem.vida_atual
        self.cor = self.cores.get(cor) or self.cores["default"]

    def atualizar(self):
        self.vida_atual = self.personagem.vida_atual

    # Exibe a barra de vida no terminal
    def exibir(self):
        barras_sobrando = round(self.vida_atual / self.vida_max * self.tamanho)
        barras_perdidas = self.tamanho - barras_sobrando
        print(f'Vida do {self.personagem.nome}: {self.personagem.vida_atual}/{self.personagem.vida_max}')
        print(f'{self.barreira}'
              f'{self.cor}'
              f'{barras_sobrando * self.simbolo_vida}'
              f'{barras_perdidas * self.simbolo_vida_perdida}'
              f'{self.cores["default"]}'
              f'{self.barreira}')
        
# Função para imprimir texto lentamente, simulando digitação
def print_lento(texto, delay=0.03):
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Função para obter entrada do usuário com texto impresso lentamente
def input_lento(pergunta, delay=0.03):
    print_lento(pergunta, delay)
    return input()  # Captura a resposta normalmente
