class Palavra:
    """
    Classe que representa a Palavra secreta do jogo.
    Possui a palavra em si, uma dica associada e o tema.
    """
    def __init__(self, texto: str, dica: str, tema: str):
        # Atributos encapsulados
        self.__texto: str = texto.upper()
        self.__dica: str = dica
        self.__tema: str = tema

    def get_texto(self) -> str:
        return self.__texto

    def get_dica(self) -> str:
        return self.__dica

    def get_tema(self) -> str:
        return self.__tema
