import tkinter as tk
from tkinter import messagebox
from string import ascii_uppercase
from .tela import Tela
from controle.controlador_jogo import ControladorJogo
from utilidades.excecoes import EntradaInvalidaException

class TelaJogo(Tela):
    def __init__(self, master: tk.Tk, controlador: ControladorJogo, callback_resultado):
        super().__init__(master, controlador)
        self.callback_resultado = callback_resultado
        self.botoes_teclado = {} 
        self.jogo_ativo = False
        self._id_bind_teclado = None

    def exibir(self) -> None:
        self.mostrar_frame()
        self.botoes_teclado.clear()
        self.jogo_ativo = True
        
        # Binda o teclado físico na janela principal
        self._id_bind_teclado = self._master.bind("<Key>", self._evento_teclado_fisico)
        
        # Labels de HUD
        hud_frame = tk.Frame(self._frame)
        hud_frame.pack(fill=tk.X, pady=5)
        
        jogador = self._controlador.get_estado_atual().get_jogador()
        
        lbl_info = tk.Label(hud_frame, text=f"Jogador: {jogador.get_nome()} | Pontos: {jogador.get_pontuacao_total()}", font=("Helvetica", 10, "bold"))
        lbl_info.pack(side=tk.LEFT)
        
        self.lbl_tentativas = tk.Label(hud_frame, text="Tentativas", font=("Helvetica", 10, "bold"), fg="red")
        self.lbl_tentativas.pack(side=tk.RIGHT)
        
        # Tema e Dica
        tema = self._controlador.get_estado_atual().get_palavra().get_tema()
        dica = self._controlador.get_estado_atual().get_palavra().get_dica()
        
        lbl_tema = tk.Label(self._frame, text=f"Tema: {tema}", font=("Helvetica", 14, "italic"), fg="blue")
        lbl_tema.pack(pady=2)
        
        lbl_dica = tk.Label(self._frame, text=f"Dica: {dica}", font=("Helvetica", 12))
        lbl_dica.pack(pady=2)

        # Forca usando Canvas (Conforme forca.py)
        self.canvas_forca = tk.Canvas(self._frame, width=200, height=250, highlightthickness=0)
        self.canvas_forca.pack(pady=5)

        # Palavra Oculta
        self.lbl_palavra = tk.Label(self._frame, text="", font=("Courier", 24, "bold"))
        self.lbl_palavra.pack(pady=10)
        
        # Teclado Virtual (Estilo forca.py QWERTY ou A-Z)
        keyboard_frame = tk.Frame(self._frame)
        keyboard_frame.pack(pady=10)
        
        linhas_teclado = [
            "QWERTYUIOP",
            "ASDFGHJKL",
            "ZXCVBNM"
        ]
        
        for linha in linhas_teclado:
            frame_linha = tk.Frame(keyboard_frame)
            frame_linha.pack(pady=2)
            for letra in linha:
                btn = tk.Button(frame_linha, text=letra, font=("Helvetica", 12, "bold"), width=3, height=1,
                                bg="#FFFFFF", fg="#333333", relief="solid", bd=1,
                                command=lambda l=letra: self._tentar_letra_click(l))
                btn.pack(side="left", padx=2)
                self.botoes_teclado[letra] = btn

        self._atualizar_interface()

    def ocultar(self) -> None:
        """Sobrescreve ocultar para desvincular eventos de teclado."""
        self.jogo_ativo = False
        if self._id_bind_teclado:
            self._master.unbind("<Key>", self._id_bind_teclado)
        super().ocultar()

    def _evento_teclado_fisico(self, evento) -> None:
        if self.jogo_ativo:
            letra = evento.char.upper()
            if len(letra) == 1 and letra.isalpha() and letra.isascii():
                self._tentar_letra_click(letra)

    def _desenhar_forca(self, erros: int, max_tentativas: int) -> None:
        self.canvas_forca.delete("all")
        # Desenha a base
        self.canvas_forca.create_line(10, 240, 190, 240, width=10, fill="#A0522D")
        self.canvas_forca.create_line(50, 240, 50, 20, width=18, fill="#CD853F")
        self.canvas_forca.create_line(41, 20, 140, 20, width=18, fill="#CD853F")
        self.canvas_forca.create_line(50, 60, 90, 20, width=12, fill="#CD853F")
        self.canvas_forca.create_line(130, 25, 130, 55, width=4, fill="#F4A460")
        self.canvas_forca.create_oval(115, 55, 145, 85, width=4, outline="#F4A460")

        # Proporcionalidade: 6 estágios do corpo dividido pelos max_tentativas (5, 6, ou 7)
        estagio = int((erros / max_tentativas) * 6)
        if erros >= max_tentativas:
            estagio = 6

        if estagio >= 1: # Cabeça
            self.canvas_forca.create_oval(115, 55, 145, 85, width=0, fill="#FFCC99")
        if estagio >= 2: # Corpo
            self.canvas_forca.create_line(130, 85, 130, 150, width=7, fill="#FFCC99", capstyle=tk.ROUND)
        if estagio >= 3: # Braço Esquerdo
            self.canvas_forca.create_line(130, 100, 95, 130, width=6, fill="#FFCC99", capstyle=tk.ROUND)
        if estagio >= 4: # Braço Direito
            self.canvas_forca.create_line(130, 100, 165, 130, width=6, fill="#FFCC99", capstyle=tk.ROUND)
        if estagio >= 5: # Perna Esquerda
            self.canvas_forca.create_line(130, 145, 95, 190, width=7, fill="#FFCC99", capstyle=tk.ROUND)
        if estagio >= 6: # Perna Direita
            self.canvas_forca.create_line(130, 145, 165, 190, width=7, fill="#FFCC99", capstyle=tk.ROUND)

    def _tentar_letra_click(self, letra: str) -> None:
        # Ignora se o botão já foi clicado (desativado)
        if letra in self.botoes_teclado and self.botoes_teclado[letra]["state"] == "disabled":
            return

        try:
            jogo = self._controlador.get_estado_atual()
            tentou = self._controlador.processar_tentativa(letra)
            
            # Pinta o botão baseado em acertar ou errar
            if letra in self.botoes_teclado:
                if tentou: # Letra estava na palavra
                    self.botoes_teclado[letra].config(state="disabled", bg="#5CB85C", fg="white") # Verde
                else: # Letra errada
                    self.botoes_teclado[letra].config(state="disabled", bg="#D9534F", fg="white") # Vermelho
            
            self._atualizar_interface()
            
            # Verifica vitória/derrota
            jogo = self._controlador.get_estado_atual()
            if jogo.verificar_vitoria():
                self._controlador.finalizar_jogo(vitoria=True)
                self.ocultar()
                self.callback_resultado(True)
            elif jogo.verificar_derrota():
                self._controlador.finalizar_jogo(vitoria=False)
                self.ocultar()
                self.callback_resultado(False)
                
        except EntradaInvalidaException as e:
            pass # Ignora silenciosamente, já que o usuário pode apertar botões inválidos no teclado físico

    def _atualizar_interface(self) -> None:
        jogo = self._controlador.get_estado_atual()
        progresso = jogo.get_progresso()
        restantes = jogo.get_tentativas_restantes()
        max_tent = jogo.get_max_tentativas()
        erros = max_tent - restantes
        
        self.lbl_palavra.config(text=progresso)
        self.lbl_tentativas.config(text=f"Tentativas Restantes: {restantes}")
        
        # Atualiza arte da forca no Canvas
        self._desenhar_forca(erros, max_tent)
