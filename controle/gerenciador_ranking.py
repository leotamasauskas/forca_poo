import random
from typing import List
from modelo.jogador import Jogador
from persistencia.repositorio_jogadores import RepositorioJogadores

class GerenciadorRanking:
    """
    Classe focada em manipular e ordenar o ranking dos jogadores.
    Garante o Princípio da Responsabilidade Única (SRP).
    """
    def __init__(self, repositorio: RepositorioJogadores):
        self.__repositorio = repositorio

    def registrar_resultado(self, jogador: Jogador, vitoria: bool) -> None:
        if vitoria:
            jogador.adicionar_vitoria()
            jogador.registrar_historico("Vitória")
        else:
            jogador.adicionar_derrota()
            jogador.registrar_historico("Derrota")
            
        self.__repositorio.salvar(jogador)

    def obter_top_jogadores(self, limite: int = 5) -> List[Jogador]:
        jogadores = self.__repositorio.listar_todos()
        # Ordena pela pontuação (do maior pro menor)
        jogadores_ordenados = sorted(jogadores, key=lambda j: j.get_pontuacao_total(), reverse=True)
        return jogadores_ordenados[:limite]
