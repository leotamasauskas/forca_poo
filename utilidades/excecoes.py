class ExcecaoJogo(Exception):
    """
    Classe base de exceção para o jogo.
    Demonstra herança da classe Exception nativa do Python.
    """
    def __init__(self, mensagem: str):
        super().__init__(mensagem)
        self.mensagem = mensagem

class EntradaInvalidaException(ExcecaoJogo):
    """
    Exceção específica para entradas inválidas (ex: números, vazios).
    Demonstra herança e polimorfismo.
    """
    def __init__(self, mensagem: str):
        super().__init__(mensagem)
