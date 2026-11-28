
#!/usr/bin/env python3
"""
Desafio das Capitais da Europa.

Jogo educativo de escolha múltipla com interface gráfica em Tkinter para
praticar e memorizar as capitais dos países europeus, incluindo sistema
de pontuação, vidas e bónus por respostas consecutivas.
"""

__author__ = "Bruno Hortelão"
__version__ = "1.0.0"
__license__ = "MIT"

import random
import tkinter as tk
from tkinter import messagebox

# Base de dados: País -> Capital (44 países europeus)
CAPITAIS_EUROPA = {
    "Portugal": "Lisboa",
    "Espanha": "Madrid",
    "França": "Paris",
    "Alemanha": "Berlim",
    "Itália": "Roma",
    "Reino Unido": "Londres",
    "Irlanda": "Dublin",
    "Países Baixos": "Amesterdão",
    "Bélgica": "Bruxelas",
    "Luxemburgo": "Luxemburgo",
    "Suíça": "Berna",
    "Áustria": "Viena",
    "Polónia": "Varsóvia",
    "Chéquia": "Praga",
    "Eslováquia": "Bratislava",
    "Hungria": "Budapeste",
    "Dinamarca": "Copenhaga",
    "Suécia": "Estocolmo",
    "Noruega": "Oslo",
    "Finlândia": "Helsínquia",
    "Islândia": "Reiquiavique",
    "Estónia": "Talim",
    "Letónia": "Riga",
    "Lituânia": "Vílnius",
    "Grécia": "Atenas",
    "Croácia": "Zagrebe",
    "Eslovénia": "Liubliana",
    "Sérvia": "Belgrado",
    "Bósnia e Herzegovina": "Saraievo",
    "Montenegro": "Podgorica",
    "Albânia": "Tirana",
    "Macedónia do Norte": "Escópia",
    "Bulgária": "Sófia",
    "Roménia": "Bucareste",
    "Moldávia": "Quixinau",
    "Ucrânia": "Kiev",
    "Bielorrússia": "Minsque",
    "Rússia": "Moscovo",
    "Malta": "Valeta",
    "Chipre": "Nicósia",
    "Andorra": "Andorra-a-Velha",
    "Mónaco": "Mónaco",
    "São Marinho": "São Marinho",
    "Liechtenstein": "Vaduz",
}


class JogoCapitais:

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Desafio das Capitais da Europa 🌍")
        self.root.geometry("540x480")
        self.root.resizable(False, False)
        self.root.configure(bg="#1E1E2E")

        # Estado do jogo
        self.pontos = 0
        self.streak = 0
        self.vidas = 3
        self.paises_restantes = []
        self.pais_atual = ""
        self.capital_correta = ""
        self.botoes_opcoes = []

        self._construir_interface()
        self.iniciar_novo_jogo()

    def _construir_interface(self):
        # Barra superior (Vidas, Pontos, Streak)
        frame_topo = tk.Frame(self.root, bg="#181825", pady=12, padx=20)
        frame_topo.pack(fill="x")

        self.lbl_vidas = tk.Label(
            frame_topo,
            text="❤️❤️❤️",
            font=("Segoe UI", 14),
            bg="#181825",
            fg="#F38BA8",
        )
        self.lbl_vidas.pack(side="left")

        self.lbl_streak = tk.Label(
            frame_topo,
            text="🔥 0",
            font=("Segoe UI", 13, "bold"),
            bg="#181825",
            fg="#FAB387",
        )
        self.lbl_streak.pack(side="left", padx=25)

        self.lbl_pontos = tk.Label(
            frame_topo,
            text="Pontos: 0",
            font=("Segoe UI", 13, "bold"),
            bg="#181825",
            fg="#A6E3A1",
        )
        self.lbl_pontos.pack(side="right")

        # Área da pergunta
        frame_pergunta = tk.Frame(self.root, bg="#1E1E2E", pady=25)
        frame_pergunta.pack(fill="x")

        tk.Label(
            frame_pergunta,
            text="Qual é a capital de...",
            font=("Segoe UI", 13),
            bg="#1E1E2E",
            fg="#CDD6F4",
        ).pack()

        self.lbl_pais = tk.Label(
            frame_pergunta,
            text="Portugal",
            font=("Segoe UI", 26, "bold"),
            bg="#1E1E2E",
            fg="#89B4FA",
            pady=8,
        )
        self.lbl_pais.pack()

        # Área dos 4 botões de resposta
        frame_botoes = tk.Frame(self.root, bg="#1E1E2E", padx=40)
        frame_botoes.pack(fill="both", expand=True)

        for i in range(4):
            btn = tk.Button(
                frame_botoes,
                text="",
                font=("Segoe UI", 13, "bold"),
                bg="#313244",
                fg="#CDD6F4",
                activebackground="#45475A",
                activeforeground="#FFFFFF",
                relief="flat",
                cursor="hand2",
                pady=10,
                command=lambda idx=i: self.verificar_resposta(idx),
            )
            btn.pack(fill="x", pady=6)
            self.botoes_opcoes.append(btn)

        # Feedback visual no fundo
        self.lbl_feedback = tk.Label(
            self.root,
            text="",
            font=("Segoe UI", 12, "bold"),
            bg="#1E1E2E",
            pady=12,
        )
        self.lbl_feedback.pack()

    def iniciar_novo_jogo(self):
        self.pontos = 0
        self.streak = 0
        self.vidas = 3
        self.paises_restantes = list(CAPITAIS_EUROPA.keys())
        random.shuffle(self.paises_restantes)
        self._atualizar_hud()
        self.proxima_ronda()

    def _atualizar_hud(self):
        self.lbl_vidas.config(
            text="❤️" * self.vidas + "🖤" * (3 - self.vidas)
        )
        self.lbl_streak.config(text=f"🔥 {self.streak}")
        self.lbl_pontos.config(text=f"Pontos: {self.pontos}")

    def proxima_ronda(self):
        if not self.paises_restantes:
            messagebox.showinfo(
                "Vitória Épica! 🏆",
                f"Completaste toda a Europa!\nPontuação final: {self.pontos} pontos.",
            )
            self.iniciar_novo_jogo()
            return

        self.lbl_feedback.config(text="")
        self.pais_atual = self.paises_restantes.pop()
        self.capital_correta = CAPITAIS_EUROPA[self.pais_atual]
        self.lbl_pais.config(text=self.pais_atual)

        # Escolher 3 capitais erradas aleatórias
        outras_capitais = [
            c for c in CAPITAIS_EUROPA.values() if c != self.capital_correta
        ]
        opcoes = random.sample(outras_capitais, 3) + [self.capital_correta]
        random.shuffle(opcoes)

        for btn, texto in zip(self.botoes_opcoes, opcoes):
            btn.config(text=texto, bg="#313244", state="normal")

    def verificar_resposta(self, idx_escolhido: int):
        # Bloquear cliques repetidos durante a transição
        for btn in self.botoes_opcoes:
            btn.config(state="disabled")

        btn_clicado = self.botoes_opcoes[idx_escolhido]
        resposta = btn_clicado.cget("text")

        if resposta == self.capital_correta:
            self.streak += 1
            bonus = 5 if self.streak >= 3 else 0
            self.pontos += 10 + bonus
            btn_clicado.config(bg="#A6E3A1", fg="#11111B")
            msg = f"Certo! +{10 + bonus} pts" + (
                " (Bónus Streak!)" if bonus else ""
            )
            self.lbl_feedback.config(text=msg, fg="#A6E3A1")
        else:
            self.streak = 0
            self.vidas -= 1
            btn_clicado.config(bg="#F38BA8", fg="#11111B")
            self.lbl_feedback.config(
                text=f"Ups! Era {self.capital_correta}.", fg="#F38BA8"
            )
            # Destacar a resposta correta a verde
            for btn in self.botoes_opcoes:
                if btn.cget("text") == self.capital_correta:
                    btn.config(bg="#A6E3A1", fg="#11111B")

        self._atualizar_hud()

        if self.vidas <= 0:
            self.root.after(1200, self._game_over)
        else:
            self.root.after(1200, self.proxima_ronda)

    def _game_over(self):
        jogar_novamente = messagebox.askyesno(
            "Fim de Jogo 💀",
            f"Ficaste sem vidas!\nPontuação final: {self.pontos} pontos.\n\nQueres tentar outra vez?",
        )
        if jogar_novamente:
            self.iniciar_novo_jogo()
        else:
            self.root.destroy()


if __name__ == "__main__":
    janela = tk.Tk()
    app = JogoCapitais(janela)
    janela.mainloop()