import random
from modelo.jogador import Jogador
from modelo.palavra import Palavra
from modelo.jogo_forca import JogoForca
from persistencia.repositorio_jogadores import RepositorioJogadores
from controle.gerenciador_ranking import GerenciadorRanking
from utilidades.validador_entrada import ValidadorEntrada

class ControladorJogo:
    """
    O Controller. Medeia a relação entre a Interface (Views) e as Regras de Negócio (Modelos).
    Responsável por instanciar os objetos de domínio e conduzir as partidas.
    """
    def __init__(self, repositorio: RepositorioJogadores):
        self.__repositorio = repositorio
        self.__gerenciador_ranking = GerenciadorRanking(repositorio)
        self.__jogo_atual: JogoForca = None
        self.__banco_palavras = [
            # Frutas
            Palavra("BANANA", "Amarela e rica em potássio", "Frutas"),
            Palavra("MACA", "Pode ser vermelha ou verde", "Frutas"),
            Palavra("UVA", "Fruta usada para fazer vinho", "Frutas"),
            Palavra("MORANGO", "Pequena, vermelha e com sementes", "Frutas"),
            Palavra("ABACAXI", "Tem coroa e é ácida", "Frutas"),
            Palavra("LARANJA", "Fruta cítrica muito famosa", "Frutas"),
            Palavra("MELANCIA", "Verde por fora, vermelha por dentro", "Frutas"),
            
            # Animais
            Palavra("CACHORRO", "O melhor amigo do homem", "Animais"),
            Palavra("GATO", "Felino doméstico", "Animais"),
            Palavra("PAPAGAIO", "Pássaro que repete o que você diz", "Animais"),
            Palavra("TARTARUGA", "Tem casco e anda bem devagar", "Animais"),
            Palavra("LEAO", "O rei da selva", "Animais"),
            Palavra("TIGRE", "Felino selvagem com listras", "Animais"),
            Palavra("GIRAFA", "Tem um pescoço enorme", "Animais"),
            
            # Países
            Palavra("BRASIL", "País do carnaval e futebol", "Países"),
            Palavra("ARGENTINA", "Nossos vizinhos e rivais no futebol", "Países"),
            Palavra("CANADA", "País do xarope de bordo (Maple)", "Países"),
            Palavra("JAPAO", "A terra do sol nascente", "Países"),
            Palavra("AUSTRALIA", "País dos cangurus", "Países"),
            Palavra("ALEMANHA", "Famosa pelas salsichas e cerveja", "Países"),
            Palavra("EGITO", "País das pirâmides", "Países"),
            
            # Dia dos Namorados
            Palavra("AMOR", "Sentimento muito forte", "Dia dos Namorados"),
            Palavra("CUPIDO", "Anjo que atira flechas", "Dia dos Namorados"),
            Palavra("ROMANCE", "Relacionamento amoroso", "Dia dos Namorados"),
            Palavra("PAIXAO", "Sentimento intenso e arrebatador", "Dia dos Namorados"),
            Palavra("CORACAO", "Símbolo universal do amor", "Dia dos Namorados"),
            Palavra("NAMORO", "Fase antes do casamento", "Dia dos Namorados")
        ]

    def iniciar_novo_jogo(self, nome_jogador: str, dificuldade: str) -> None:
        jogador = self.__repositorio.carregar(nome_jogador)
        if not jogador:
            jogador = Jogador(nome_jogador)
            self.__repositorio.salvar(jogador)

        palavra_sorteada = random.choice(self.__banco_palavras)
        self.__jogo_atual = JogoForca(jogador, palavra_sorteada, dificuldade)
        
    def iniciar_jogo_multiplayer(self, nome_j1: str, nome_j2: str, palavra: Palavra, dificuldade: str) -> None:
        """
        Inicia uma partida PvP onde J1 propôs a palavra para J2.
        """
        jogador2 = self.__repositorio.carregar(nome_j2)
        if not jogador2:
            jogador2 = Jogador(nome_j2)
            self.__repositorio.salvar(jogador2)
            
        self.__jogo_atual = JogoForca(jogador2, palavra, dificuldade)

    def get_estado_atual(self) -> JogoForca:
        return self.__jogo_atual

    def processar_tentativa(self, entrada_letra: str) -> bool:
        """
        Delega a validação e depois passa a letra para o modelo.
        """
        # Utiliza o Validador estático
        letra_valida = ValidadorEntrada.validar_letra(entrada_letra)
        return self.__jogo_atual.tentar_letra(letra_valida)

    def finalizar_jogo(self, vitoria: bool) -> None:
        jogador = self.__jogo_atual.get_jogador()
        self.__gerenciador_ranking.registrar_resultado(jogador, vitoria)

    def obter_ranking(self) -> list:
        return self.__gerenciador_ranking.obter_top_jogadores(10)
