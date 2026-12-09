import random
import tkinter as tk

TOTAL_RODADAS = 5

COR_FUNDO = "#121212"
COR_SUPERFICIE = "#1E1E1E"
COR_BOTAO = "#2C2C2C"
COR_TEXTO = "#F5F5F5"
COR_ALVO = "#FACC15"
COR_ALVO_TEXTO = "#121212"
COR_ACERTO = "#22C55E"
COR_ERRO = "#EF4444"
COR_REINICIAR = "#3B82F6"


class CacaAoAlvo:
    def __init__(self, janela: tk.Tk) -> None:
        self.janela = janela
        self.janela.title("Caça ao Alvo")
        self.janela.configure(bg=COR_FUNDO, padx=16, pady=16)

        self.rodada = 1
        self.pontos = 0
        self.posicao_alvo = 0
        self.botoes: list[tk.Button] = []

        self.label_placar = tk.Label(
            janela,
            font=("Segoe UI", 12, "bold"),
            bg=COR_FUNDO,
            fg=COR_TEXTO,
        )
        self.label_placar.pack(pady=(0, 6))

        self.label_mensagem = tk.Label(
            janela,
            text="Clique no alvo amarelo!",
            font=("Segoe UI", 11),
            bg=COR_FUNDO,
            fg=COR_TEXTO,
        )
        self.label_mensagem.pack(pady=(0, 10))

        grade = tk.Frame(janela, bg=COR_SUPERFICIE, padx=8, pady=8)
        grade.pack()

        for i in range(9):
            botao = tk.Button(
                grade,
                text="",
                width=10,
                height=3,
                font=("Segoe UI", 11, "bold"),
                bg=COR_BOTAO,
                fg=COR_TEXTO,
                disabledforeground=COR_TEXTO,
                relief="flat",
                command=lambda idx=i: self.clicar(idx),
            )
            botao.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.botoes.append(botao)

        tk.Button(
            janela,
            text="Jogar novamente",
            font=("Segoe UI", 10, "bold"),
            bg=COR_REINICIAR,
            fg=COR_TEXTO,
            relief="flat",
            padx=12,
            pady=6,
            command=self.reiniciar,
        ).pack(pady=(14, 0))

        self.atualizar_tela()
        self.sortear_alvo()

    def atualizar_tela(self) -> None:
        self.label_placar.config(
            text=f"Rodada {self.rodada}/{TOTAL_RODADAS}  |  Pontos: {self.pontos}"
        )

    def sortear_alvo(self) -> None:
        for botao in self.botoes:
            botao.config(text="", bg=COR_BOTAO, fg=COR_TEXTO)

        self.posicao_alvo = random.randrange(9)
        self.botoes[self.posicao_alvo].config(
            text="ALVO",
            bg=COR_ALVO,
            fg=COR_ALVO_TEXTO,
        )

    def clicar(self, indice: int) -> None:
        if indice == self.posicao_alvo:
            self.pontos += 1
            self.label_mensagem.config(text="Acertou!", fg=COR_ACERTO)
        else:
            self.label_mensagem.config(text="Errou!", fg=COR_ERRO)

        if self.rodada < TOTAL_RODADAS:
            self.rodada += 1
            self.atualizar_tela()
            self.sortear_alvo()
        else:
            for botao in self.botoes:
                botao.config(state="disabled", text="", bg=COR_BOTAO)
            self.atualizar_tela()
            self.label_mensagem.config(
                text=f"Fim! Você fez {self.pontos} de {TOTAL_RODADAS}.",
                fg=COR_TEXTO,
            )

    def reiniciar(self) -> None:
        self.rodada = 1
        self.pontos = 0
        self.label_mensagem.config(text="Clique no alvo amarelo!", fg=COR_TEXTO)
        for botao in self.botoes:
            botao.config(state="normal")
        self.atualizar_tela()
        self.sortear_alvo()


raiz = tk.Tk()
CacaAoAlvo(raiz)
raiz.mainloop()
