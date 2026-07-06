import os
from typing import List

class Arquivo:
    """
    Classe utilitária para leitura e escrita em arquivos.
    Abstrai a manipulação de I/O em disco, promovendo o reuso (Coesão).
    """
    def __init__(self, caminho: str):
        self.__caminho = caminho
        # Cria o arquivo vazio se não existir
        if not os.path.exists(self.__caminho):
            # Garante que o diretório exista
            diretorio = os.path.dirname(self.__caminho)
            if diretorio:
                os.makedirs(diretorio, exist_ok=True)
            with open(self.__caminho, 'w', encoding='utf-8') as f:
                pass

    def ler_linhas(self) -> List[str]:
        try:
            with open(self.__caminho, 'r', encoding='utf-8') as f:
                return f.read().splitlines()
        except FileNotFoundError:
            return []

    def sobrescrever_arquivo(self, linhas: List[str]) -> None:
        with open(self.__caminho, 'w', encoding='utf-8') as f:
            for linha in linhas:
                f.write(f"{linha}\n")
