import tkinter as tk
from .tela import Tela
from controle.controlador_jogo import ControladorJogo

class TelaResultado(Tela):
    def __init__(self, master: tk.Tk, controlador: ControladorJogo, callback_voltar_menu, vitoria: bool):
        super().__init__(master, controlador)
        self.callback_voltar_menu = callback_voltar_menu
        self.vitoria = vitoria

    def exibir(self) -> None:
        self.mostrar_frame()
        
        jogo = self._controlador.get_estado_atual()
        palavra = jogo.get_palavra().get_texto()
        jogador = jogo.get_jogador()
        
        # Cor baseada em vitória ou derrota
        cor_titulo = "green" if self.vitoria else "red"
        texto_titulo = "🏆 VOCÊ VENCEU! 🏆" if self.vitoria else "💀 VOCÊ PERDEU! 💀"
        
        lbl_titulo = tk.Label(self._frame, text=texto_titulo, font=("Helvetica", 24, "bold"), fg=cor_titulo)
        lbl_titulo.pack(pady=20)
        
        lbl_palavra = tk.Label(self._frame, text=f"A palavra era: {palavra}", font=("Helvetica", 16))
        lbl_palavra.pack(pady=10)
        
        lbl_stats = tk.Label(self._frame, text=f"Sua Pontuação Total: {jogador.get_pontuacao_total()}", font=("Helvetica", 14, "italic"))
        lbl_stats.pack(pady=10)
        
        btn_voltar = tk.Button(self._frame, text="Voltar ao Menu", font=("Helvetica", 14),
                             command=self._voltar_btn_click)
        btn_voltar.pack(pady=20)

    def _voltar_btn_click(self) -> None:
        self.ocultar()
        self.callback_voltar_menu()
