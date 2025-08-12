from Personagens.Jogador import Jogador
from Personagens.Inimigo import Inimigo
from  funcoes_texto import print_lento

# Instanciar os personagens
print_lento("Bem-vindo ao Joguinho!")
jogador = Jogador("Azor Ahai", 100, 15, 100)
inimigo = Inimigo("Rei da noite", 100, 20)

# Loop principal do jogo. O jogo continua até que um dos personagens seja derrotado.
while True :
    # Processar o status do jogador e do inimigo, e realizar ações de ataque.
    jogador.processar_status()
    jogador.acao(inimigo)
    if inimigo.vida_atual <= 0:
        print_lento(f'{inimigo.nome} foi derrotado!')
        break
    inimigo.processar_status()
    inimigo.soco(jogador)
    if jogador.vida_atual <= 0:
        print_lento(f'{jogador.nome} foi derrotado!')
        break
    # Atualizar e exibir as barras de vida
    jogador.barra_de_vida.atualizar()
    inimigo.barra_de_vida.atualizar()
    jogador.barra_de_vida.exibir()
    inimigo.barra_de_vida.exibir()

jogador.barra_de_vida.atualizar()
inimigo.barra_de_vida.atualizar()
jogador.barra_de_vida.exibir()
inimigo.barra_de_vida.exibir()