"""
=========================================================
PARADIGMA ORIENTADO A OBJETOS - JOGO DA FORCA

Desenvolvido por:
- ARTHUR DA SILVA RODRIGUES
- LEONARDO DE OLIVEIRA TAMASAUSKAS
=========================================================
"""

import tkinter as tk
from interface.tela_inicial import TelaInicial
from interface.tela_multiplayer import TelaMultiplayer
from interface.tela_jogo import TelaJogo
from interface.tela_resultado import TelaResultado
from controle.controlador_jogo import ControladorJogo
from persistencia.arquivo_repositorio import ArquivoRepositorioJogadores

class AplicacaoForca:
    """
    Ponto de entrada da Aplicação e orquestrador das telas.
    Injeta as dependências necessárias no Controller.
    """
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Jogo da Forca (POO) - UFPA")
        self.root.geometry("600x700") # Aumentado para caber o teclado virtual
        self.root.resizable(False, False)
        
        # Injeção de Dependência e Instanciação
        repositorio = ArquivoRepositorioJogadores("dados/jogadores.json")
        self.controlador = ControladorJogo(repositorio)
        
        self.abrir_tela_inicial()

    def abrir_tela_inicial(self):
        tela = TelaInicial(self.root, self.controlador, self.abrir_tela_jogo, self.abrir_tela_multiplayer)
        tela.exibir()

    def abrir_tela_multiplayer(self):
        tela = TelaMultiplayer(self.root, self.controlador, self.abrir_tela_jogo)
        tela.exibir()

    def abrir_tela_jogo(self):
        tela = TelaJogo(self.root, self.controlador, self.abrir_tela_resultado)
        tela.exibir()

    def abrir_tela_resultado(self, vitoria: bool):
        tela = TelaResultado(self.root, self.controlador, self.abrir_tela_inicial, vitoria)
        tela.exibir()

if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacaoForca(root)
    root.mainloop()
