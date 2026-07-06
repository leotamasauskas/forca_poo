import tkinter as tk
from tkinter import messagebox
from .tela import Tela
from controle.controlador_jogo import ControladorJogo

class TelaInicial(Tela):
    def __init__(self, master: tk.Tk, controlador: ControladorJogo, callback_iniciar_single, callback_iniciar_multi):
        super().__init__(master, controlador)
        self.callback_iniciar_single = callback_iniciar_single
        self.callback_iniciar_multi = callback_iniciar_multi

    def exibir(self) -> None:
        self.mostrar_frame()
        
        lbl_titulo = tk.Label(self._frame, text="JOGO DA FORCA (POO)", font=("Helvetica", 24, "bold"))
        lbl_titulo.pack(pady=20)
        
        lbl_nome = tk.Label(self._frame, text="Digite seu nome (Modo 1 Jogador):", font=("Helvetica", 14))
        lbl_nome.pack(pady=5)
        
        self.entry_nome = tk.Entry(self._frame, font=("Helvetica", 14), width=30)
        self.entry_nome.pack(pady=5)
        self.entry_nome.bind("<Return>", lambda event: self._iniciar_jogo_btn_click())
        
        # Seleção de dificuldade para Single Player
        frame_dif = tk.Frame(self._frame)
        frame_dif.pack(pady=5)
        tk.Label(frame_dif, text="Dificuldade:", font=("Helvetica", 12)).pack(side=tk.LEFT)
        self.dificuldade_var = tk.StringVar(value="Médio")
        tk.Radiobutton(frame_dif, text="Fácil", variable=self.dificuldade_var, value="Fácil").pack(side=tk.LEFT)
        tk.Radiobutton(frame_dif, text="Médio", variable=self.dificuldade_var, value="Médio").pack(side=tk.LEFT)
        tk.Radiobutton(frame_dif, text="Difícil", variable=self.dificuldade_var, value="Difícil").pack(side=tk.LEFT)
        
        btn_iniciar = tk.Button(self._frame, text="1 Jogador (Aleatório)", font=("Helvetica", 12), 
                              bg="#2196F3", fg="white", command=self._iniciar_jogo_btn_click, width=25)
        btn_iniciar.pack(pady=10)
        
        btn_multi = tk.Button(self._frame, text="2 Jogadores (PvP)", font=("Helvetica", 12), 
                              bg="#FF9800", fg="white", command=self._multiplayer_btn_click, width=25)
        btn_multi.pack(pady=5)
        
        btn_ranking = tk.Button(self._frame, text="Ver Ranking", font=("Helvetica", 12), 
                              command=self._ver_ranking_btn_click, width=25)
        btn_ranking.pack(pady=15)

    def _iniciar_jogo_btn_click(self) -> None:
        nome = self.entry_nome.get().strip()
        if not nome:
            messagebox.showwarning("Aviso", "Por favor, insira um nome válido para 1 Jogador.")
            return
            
        dificuldade = self.dificuldade_var.get()
        self._controlador.iniciar_novo_jogo(nome, dificuldade)
        self.ocultar()
        self.callback_iniciar_single()

    def _multiplayer_btn_click(self) -> None:
        self.ocultar()
        self.callback_iniciar_multi()

    def _ver_ranking_btn_click(self) -> None:
        top_jogadores = self._controlador.obter_ranking()
        
        if not top_jogadores:
            messagebox.showinfo("Ranking", "Nenhum jogador registrado ainda.")
            return
            
        msg = "🏆 TOP JOGADORES 🏆\n\n"
        for i, j in enumerate(top_jogadores, 1):
            msg += f"{i}º - {j.get_nome()} (Pontos: {j.get_pontuacao_total()})\n"
            
        messagebox.showinfo("Ranking", msg)
