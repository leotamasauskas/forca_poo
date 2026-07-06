from .excecoes import EntradaInvalidaException

class ValidadorEntrada:
    """
    Classe utilitária para validação de dados.
    Todos os métodos são estáticos, pois não precisam de estado de instância.
    Atende ao critério: Validação de Dados.
    """
    
    @staticmethod
    def validar_letra(entrada: str) -> str:
        """
        Valida a letra inserida pelo usuário.
        - Não aceita vazio.
        - Não aceita mais de um caractere.
        - Não aceita números ou caracteres especiais.
        Levanta EntradaInvalidaException caso seja inválida.
        """
        if not entrada:
            raise EntradaInvalidaException("A entrada não pode ser vazia.")
            
        entrada = entrada.strip()
        
        if len(entrada) != 1:
            raise EntradaInvalidaException("Você deve digitar exatamente uma letra.")
            
        if not entrada.isalpha():
            raise EntradaInvalidaException("Caracteres especiais ou números não são permitidos.")
            
        return entrada.upper()
