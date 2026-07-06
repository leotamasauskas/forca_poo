import json
from typing import List
from modelo.jogador import Jogador
from .repositorio_jogadores import RepositorioJogadores
from .arquivo import Arquivo

class ArquivoRepositorioJogadores(RepositorioJogadores):
    """
    Implementação concreta do Repositório.
    Persiste os dados dos jogadores utilizando formato JSON através da classe Arquivo.
    """
    def __init__(self, caminho_arquivo: str = "dados/jogadores.json"):
        self.__gerenciador_arquivo = Arquivo(caminho_arquivo)

    def __desserializar(self, dados_str: str) -> dict:
        try:
            if not dados_str:
                return {}
            return json.loads(dados_str)
        except json.JSONDecodeError:
            return {}

    def __serializar(self, dados: dict) -> str:
        return json.dumps(dados, ensure_ascii=False, indent=4)

    def salvar(self, jogador: Jogador) -> None:
        """
        Salva ou atualiza um jogador no arquivo JSON.
        """
        conteudo = "".join(self.__gerenciador_arquivo.ler_linhas())
        dados_jogadores = self.__desserializar(conteudo)
        
        # Converte o objeto Jogador para dicionário
        dict_jogador = {
            "nome": jogador.get_nome(),
            "vitorias": jogador.get_vitorias(),
            "derrotas": jogador.get_derrotas(),
            "pontuacao_total": jogador.get_pontuacao_total(),
            "historico": jogador.get_historico()
        }
        
        dados_jogadores[jogador.get_nome().lower()] = dict_jogador
        
        novo_conteudo = self.__serializar(dados_jogadores)
        self.__gerenciador_arquivo.sobrescrever_arquivo(novo_conteudo.splitlines())

    def carregar(self, nome: str) -> Jogador:
        """
        Carrega um jogador pelo nome. Se não existir, retorna None.
        """
        conteudo = "".join(self.__gerenciador_arquivo.ler_linhas())
        dados_jogadores = self.__desserializar(conteudo)
        nome_key = nome.lower()
        
        if nome_key in dados_jogadores:
            dados = dados_jogadores[nome_key]
            jogador = Jogador(dados["nome"])
            
            # Recria o estado do objeto
            for _ in range(dados["vitorias"]):
                jogador.adicionar_vitoria()
            for _ in range(dados["derrotas"]):
                jogador.adicionar_derrota()
                
            for registro in dados.get("historico", []):
                jogador.registrar_historico(registro)
                
            return jogador
        return None

    def listar_todos(self) -> List[Jogador]:
        conteudo = "".join(self.__gerenciador_arquivo.ler_linhas())
        dados_jogadores = self.__desserializar(conteudo)
        
        jogadores = []
        for nome_key, dados in dados_jogadores.items():
            jogador = Jogador(dados["nome"])
            for _ in range(dados["vitorias"]):
                jogador.adicionar_vitoria()
            for _ in range(dados["derrotas"]):
                jogador.adicionar_derrota()
            jogadores.append(jogador)
            
        return jogadores
