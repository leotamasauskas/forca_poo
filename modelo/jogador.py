from typing import List

class Jogador:
    """
    Classe responsável por manter o estado e estatísticas de um jogador.
    Demonstra o conceito de Encapsulamento (atributos privados).
    """
    def __init__(self, nome: str):
        # Atributos privados encapsulados
        self.__nome: str = nome
        self.__vitorias: int = 0
        self.__derrotas: int = 0
        self.__pontuacao_total: int = 0
        self.__historico_partidas: List[str] = []

    # Getters para acesso aos atributos privados
    def get_nome(self) -> str:
        return self.__nome

    def get_vitorias(self) -> int:
        return self.__vitorias

    def get_derrotas(self) -> int:
        return self.__derrotas

    def get_pontuacao_total(self) -> int:
        return self.__pontuacao_total
        
    def get_historico(self) -> List[str]:
        return self.__historico_partidas.copy() # Retorna cópia para manter integridade

    # Setters encapsulados com lógica de negócio
    def adicionar_vitoria(self) -> None:
        self.__vitorias += 1
        self.__pontuacao_total += 100 # Regra de pontuação
        
    def adicionar_derrota(self) -> None:
        self.__derrotas += 1
        
    def registrar_historico(self, registro: str) -> None:
        self.__historico_partidas.append(registro)
        
    def get_estatisticas(self) -> str:
        return f"Vitórias: {self.__vitorias} | Derrotas: {self.__derrotas} | Pontos: {self.__pontuacao_total}"
        
    # Método mágico para converter objeto para string, utilitário para debug
    def __str__(self) -> str:
        return f"{self.__nome} - {self.get_estatisticas()}"
