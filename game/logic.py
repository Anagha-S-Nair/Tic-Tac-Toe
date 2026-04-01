class TicTacToe:
    def __init__(self):
        self.board = [""] * 9
        self.current_player = "X"

    # 🎯 Make a move
    def make_move(self, index):
        if self.board[index] == "":
            self.board[index] = self.current_player
            return True
        return False

    # 🔄 Switch player
    def switch_player(self):
        self.current_player = "O" if self.current_player == "X" else "X"

    # 🏆 Check winner + pattern
    def check_winner(self):
        win_patterns = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]

        for pattern in win_patterns:
            a, b, c = pattern
            if self.board[a] == self.board[b] == self.board[c] != "":
                return self.board[a], pattern

        if "" not in self.board:
            return "Draw", None

        return None, None

    # 🔁 Reset
    def reset(self):
        self.board = [""] * 9
        self.current_player = "X"