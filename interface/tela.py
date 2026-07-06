import tkinter as tk
from abc import ABC, abstractmethod
from controle.controlador_jogo import ControladorJogo

class Tela(ABC):
    """
    Classe Abstrata para as telas da aplicação.
    Define o contrato para todas as telas (Polimorfismo).
    Cada tela possui uma referência para o Controlador, mas NÃO contém lógica de negócio.
    """
    def __init__(self, master: tk.Tk, controlador: ControladorJogo):
        self._master = master
        self._controlador = controlador
        self._frame = tk.Frame(self._master)
        
    @abstractmethod
    def exibir(self) -> None:
        """Exibe os widgets da tela no Frame principal."""
        pass

    def ocultar(self) -> None:
        """Limpa a tela atual destruindo os widgets filhos."""
        for widget in self._frame.winfo_children():
            widget.destroy()
        self._frame.pack_forget()

    def mostrar_frame(self) -> None:
        """Empacota o frame na janela principal."""
        self._frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
