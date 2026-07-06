from abc import ABC, abstractmethod
from typing import List
from modelo.jogador import Jogador

class RepositorioJogadores(ABC):
    """
    Interface/Classe Abstrata para o Repositório de Jogadores.
    Garante o polimorfismo. Quem depende de armazenamento depende desta interface,
    não da implementação concreta (Princípio de Inversão de Dependência).
    """
    
    @abstractmethod
    def salvar(self, jogador: Jogador) -> None:
        pass
        
    @abstractmethod
    def carregar(self, nome: str) -> Jogador:
        pass
        
    @abstractmethod
    def listar_todos(self) -> List[Jogador]:
        pass
