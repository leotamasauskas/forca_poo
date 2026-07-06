from typing import List
from .jogador import Jogador
from .palavra import Palavra

class JogoForca:
    """
    Classe central do Modelo (Model).
    Demonstra Composição/Agregação, pois contém objetos Jogador e Palavra.
    Controla totalmente as regras do jogo e o estado atual.
    """
    def __init__(self, jogador: Jogador, palavra: Palavra, dificuldade: str = "Médio"):
        self.__jogador_atual: Jogador = jogador
        self.__palavra_atual: Palavra = palavra
        self.__dificuldade: str = dificuldade
        
        if dificuldade == "Fácil":
            self.__max_tentativas = 7
        elif dificuldade == "Difícil":
            self.__max_tentativas = 5
        else: # Médio
            self.__max_tentativas = 6
            
        self.__tentativas_restantes: int = self.__max_tentativas
        self.__letras_tentadas: List[str] = []
        
        # Inicializa o progresso com '_' para cada letra
        tamanho_palavra = len(self.__palavra_atual.get_texto())
        self.__progresso: List[str] = ['_' if c.isalpha() else c for c in self.__palavra_atual.get_texto()]

    def get_jogador(self) -> Jogador:
        return self.__jogador_atual

    def get_palavra(self) -> Palavra:
        return self.__palavra_atual

    def get_tentativas_restantes(self) -> int:
        return self.__tentativas_restantes

    def get_max_tentativas(self) -> int:
        return self.__max_tentativas

    def get_letras_tentadas(self) -> List[str]:
        return self.__letras_tentadas.copy()

    def get_progresso(self) -> str:
        # Retorna o progresso atual com espaços (ex: "_ _ A _")
        return ' '.join(self.__progresso)

    def tentar_letra(self, letra: str) -> bool:
        """
        Lógica central do jogo. Retorna True se a letra existe na palavra, False caso contrário.
        """
        letra = letra.upper()
        
        if letra in self.__letras_tentadas:
            return False # Letra já foi tentada

        self.__letras_tentadas.append(letra)

        acertou = False
        palavra_texto = self.__palavra_atual.get_texto()
        
        # Estrutura de repetição para encontrar as letras
        for i in range(len(palavra_texto)):
            if palavra_texto[i] == letra:
                self.__progresso[i] = letra
                acertou = True

        if not acertou:
            self.__tentativas_restantes -= 1
            
        return acertou

    def verificar_vitoria(self) -> bool:
        """Estrutura de decisão para verificar se ainda existem espaços vazios."""
        return '_' not in self.__progresso

    def verificar_derrota(self) -> bool:
        return self.__tentativas_restantes <= 0
