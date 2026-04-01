import tkinter as tk
from game.logic import TicTacToe

class TicTacToeUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("500x650")
        self.root.configure(bg="#5b2a82")  # outer purple

        self.game = TicTacToe()
        self.cells = []

        self.score_x = 0
        self.score_o = 0
        self.draws = 0

        # Main container (dark card)
        self.container = tk.Frame(root, bg="#2a063d", width=420, height=600)
        self.container.place(relx=0.5, rely=0.5, anchor="center")

        self.create_scoreboard()
        self.create_board()
        self.create_result_banner()

    # 🧾 SCOREBOARD
    def create_scoreboard(self):
        frame = tk.Frame(self.container, bg="#2a063d")
        frame.pack(pady=20)

        self.x_card = self.create_card(frame, "PLAYER X", "#67c1e0")
        self.draw_card = self.create_card(frame, "DRAW", "#cbd5e1")
        self.o_card = self.create_card(frame, "PLAYER O", "#facc15")

        self.x_card.grid(row=0, column=0, padx=10)
        self.draw_card.grid(row=0, column=1, padx=10)
        self.o_card.grid(row=0, column=2, padx=10)

    def create_card(self, parent, title, color):
        frame = tk.Frame(parent, bg=color, width=110, height=80)
        frame.pack_propagate(False)

        tk.Label(frame, text=title, bg=color, fg="black",
                 font=("Arial", 10, "bold")).pack(pady=(10,0))

        value = tk.Label(frame, text="0", bg=color, fg="black",
                         font=("Arial", 20, "bold"))
        value.pack()

        return value

    # 🎮 BOARD (Canvas tiles → better control)
    def create_board(self):
        board = tk.Frame(self.container, bg="#2a063d")
        board.pack(pady=20)

        for i in range(9):
            canvas = tk.Canvas(
                board,
                width=90,
                height=90,
                bg="#3b1a4d",
                highlightthickness=0
            )

            canvas.grid(row=i//3, column=i%3, padx=10, pady=10)

            canvas.bind("<Button-1>", lambda e, i=i: self.on_click(i))
            canvas.bind("<Enter>", lambda e, c=canvas: c.config(bg="#4c2570"))
            canvas.bind("<Leave>", lambda e, c=canvas: c.config(bg="#3b1a4d"))

            self.cells.append(canvas)

    # 🏁 RESULT BANNER
    def create_result_banner(self):
        self.result_frame = tk.Frame(self.container, bg="#2a063d")
        self.result_frame.pack(pady=10)

        self.result_label = tk.Label(
            self.result_frame,
            text="",
            font=("Arial", 14, "bold"),
            bg="#2a063d",
            fg="white"
        )
        self.result_label.pack()

    # 🎯 CLICK
    def on_click(self, index):
        if self.game.make_move(index):
            player = self.game.current_player
            canvas = self.cells[index]

            # Draw X or O
            self.draw_symbol(canvas, player)

            winner, pattern = self.game.check_winner()

            if winner:
                if winner == "X":
                    self.score_x += 1
                elif winner == "O":
                    self.score_o += 1
                else:
                    self.draws += 1

                self.update_scores()

                if winner != "Draw":
                    self.highlight(pattern)

                self.show_result(
                    "It's a Draw!" if winner == "Draw"
                    else f"Game over. Player {winner} Wins!"
                )

                self.root.after(1500, self.reset_board)
            else:
                self.game.switch_player()

    # ✏️ DRAW SYMBOLS (Better visuals)
    def draw_symbol(self, canvas, player):
        if player == "X":
            canvas.create_line(20, 20, 70, 70, width=6, fill="#67c1e0")
            canvas.create_line(70, 20, 20, 70, width=6, fill="#67c1e0")
        else:
            canvas.create_oval(20, 20, 70, 70, width=6, outline="#facc15")

    # 🧮 UPDATE SCORES
    def update_scores(self):
        self.x_card.config(text=str(self.score_x))
        self.o_card.config(text=str(self.score_o))
        self.draw_card.config(text=str(self.draws))

    # ✨ HIGHLIGHT WIN
    def highlight(self, pattern):
        for i in pattern:
            self.cells[i].config(bg="#15803d")

    # 🏁 RESULT TEXT
    def show_result(self, text):
        self.result_label.config(
            text=text,
            bg="#15803d",
            fg="white",
            padx=20,
            pady=5
        )

    # 🔄 RESET BOARD
    def reset_board(self):
        self.game.reset()
        self.result_label.config(text="", bg="#2a063d")

        for cell in self.cells:
            cell.delete("all")
            cell.config(bg="#3b1a4d")