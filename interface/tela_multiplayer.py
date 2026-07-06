import tkinter as tk
from tkinter import messagebox
from interface.tela import Tela
from controle.controlador_jogo import ControladorJogo
from modelo.palavra import Palavra

class TelaMultiplayer(Tela):
    def __init__(self, master: tk.Tk, controlador: ControladorJogo, callback_iniciar):
        super().__init__(master, controlador)
        self.callback_iniciar = callback_iniciar

    def exibir(self) -> None:
        self.mostrar_frame()
        
        lbl_titulo = tk.Label(self._frame, text="MODO MULTIPLAYER (PvP)", font=("Helvetica", 20, "bold"), fg="blue")
        lbl_titulo.pack(pady=20)
        
        lbl_info = tk.Label(self._frame, text="Jogador 1, esconda a tela do Jogador 2 e preencha:", font=("Helvetica", 12))
        lbl_info.pack(pady=10)
        
        # Frame Formulario
        form_frame = tk.Frame(self._frame)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Nome do Jogador 2:", font=("Helvetica", 12)).grid(row=0, column=0, sticky="e", pady=5)
        self.entry_nome_j2 = tk.Entry(form_frame, font=("Helvetica", 12), width=25)
        self.entry_nome_j2.grid(row=0, column=1, pady=5)
        
        tk.Label(form_frame, text="Palavra Secreta:", font=("Helvetica", 12)).grid(row=1, column=0, sticky="e", pady=5)
        self.entry_palavra = tk.Entry(form_frame, font=("Helvetica", 12), width=25, show="*")
        self.entry_palavra.grid(row=1, column=1, pady=5)
        
        tk.Label(form_frame, text="Dica da Palavra:", font=("Helvetica", 12)).grid(row=2, column=0, sticky="e", pady=5)
        self.entry_dica = tk.Entry(form_frame, font=("Helvetica", 12), width=25)
        self.entry_dica.grid(row=2, column=1, pady=5)
        
        # Dificuldade
        tk.Label(form_frame, text="Dificuldade:", font=("Helvetica", 12)).grid(row=3, column=0, sticky="e", pady=5)
        
        self.dificuldade_var = tk.StringVar(value="Médio")
        frame_dif = tk.Frame(form_frame)
        frame_dif.grid(row=3, column=1, sticky="w", pady=5)
        tk.Radiobutton(frame_dif, text="Fácil (7)", variable=self.dificuldade_var, value="Fácil").pack(side=tk.LEFT)
        tk.Radiobutton(frame_dif, text="Médio (6)", variable=self.dificuldade_var, value="Médio").pack(side=tk.LEFT)
        tk.Radiobutton(frame_dif, text="Difícil (5)", variable=self.dificuldade_var, value="Difícil").pack(side=tk.LEFT)

        btn_iniciar = tk.Button(self._frame, text="Começar Partida", font=("Helvetica", 14), 
                              bg="#4CAF50", fg="white", command=self._iniciar_jogo_btn_click)
        btn_iniciar.pack(pady=20)

    def _iniciar_jogo_btn_click(self) -> None:
        nome_j2 = self.entry_nome_j2.get().strip()
        palavra_texto = self.entry_palavra.get().strip()
        dica = self.entry_dica.get().strip()
        dificuldade = self.dificuldade_var.get()
        
        if not nome_j2 or not palavra_texto or not dica:
            messagebox.showwarning("Aviso", "Por favor, preencha todos os campos!")
            return
            
        if not palavra_texto.isalpha():
            messagebox.showwarning("Aviso", "A palavra deve conter apenas letras!")
            return
            
        palavra = Palavra(palavra_texto, dica, "PvP (Desafio do Jogador 1)")
        self._controlador.iniciar_jogo_multiplayer("Jogador 1", nome_j2, palavra, dificuldade)
        
        self.ocultar()
        self.callback_iniciar()
