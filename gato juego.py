import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Juego de Gato")

        # Color scheme
        self.bg_color = "#f0f8ff"
        self.button_color = "#87cefa"
        self.button_text_color = "#00008b"
        self.difficulty = "easy"

        # Initialize interface
        self.create_main_menu()

    def create_main_menu(self):
        self.main_frame = tk.Frame(self.root, bg=self.bg_color)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(self.main_frame, text="Seleccione el modo de juego", font=("Arial", 16), bg=self.bg_color, fg=self.button_text_color).pack(pady=10)

        self.two_players_button = tk.Button(self.main_frame, text="2 Jugadores", font=("Arial", 14), bg=self.button_color, fg=self.button_text_color, command=self.start_two_players_game)
        self.two_players_button.pack(pady=5)

        self.one_player_button = tk.Button(self.main_frame, text="1 Jugador vs IA", font=("Arial", 14), bg=self.button_color, fg=self.button_text_color, command=self.show_difficulty_menu)
        self.one_player_button.pack(pady=5)

        self.exit_button = tk.Button(self.main_frame, text="Salir", font=("Arial", 14), bg="#ff6347", fg="#ffffff", command=self.root.quit)
        self.exit_button.pack(pady=10)

    def show_difficulty_menu(self):
        self.main_frame.pack_forget()
        
        self.difficulty_frame = tk.Frame(self.root, bg=self.bg_color)
        self.difficulty_frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(self.difficulty_frame, text="Seleccione la dificultad de la IA", font=("Arial", 16), bg=self.bg_color, fg=self.button_text_color).pack(pady=10)

        self.easy_button = tk.Button(self.difficulty_frame, text="Fácil", font=("Arial", 14), bg=self.button_color, fg=self.button_text_color, command=lambda: self.start_one_player_game("easy"))
        self.easy_button.pack(pady=5)

        self.medium_button = tk.Button(self.difficulty_frame, text="Medio", font=("Arial", 14), bg=self.button_color, fg=self.button_text_color, command=lambda: self.start_one_player_game("medium"))
        self.medium_button.pack(pady=5)

        self.hard_button = tk.Button(self.difficulty_frame, text="Difícil", font=("Arial", 14), bg=self.button_color, fg=self.button_text_color, command=lambda: self.start_one_player_game("hard"))
        self.hard_button.pack(pady=5)

        self.back_button = tk.Button(self.difficulty_frame, text="Regresar al menú de inicio", font=("Arial", 14), bg="#ff6347", fg="#ffffff", command=self.return_to_main_menu)
        self.back_button.pack(pady=10)

    def start_two_players_game(self):
        self.main_frame.pack_forget()
        self.create_game_board(is_single_player=False)

    def start_one_player_game(self, difficulty):
        self.difficulty = difficulty
        self.difficulty_frame.pack_forget()
        self.create_game_board(is_single_player=True)

    def create_game_board(self, is_single_player):
        self.is_single_player = is_single_player
        self.board = [[None, None, None] for _ in range(3)]
        self.current_player = "X"
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self.game_frame = tk.Frame(self.root, bg=self.bg_color)
        self.game_frame.pack(pady=10)

        # Turn indicator
        self.turn_label = tk.Label(self.game_frame, text=f"Turno del jugador {self.current_player}", font=("Arial", 16), bg=self.bg_color, fg=self.button_text_color)
        self.turn_label.grid(row=0, column=0, columnspan=3, pady=10)

        for r in range(3):
            for c in range(3):
                button = tk.Button(self.game_frame, text="", font=('Arial', 40), width=5, height=2,
                                   bg="#ffffff", fg="#000000", command=lambda r=r, c=c: self.make_move(r, c))
                button.grid(row=r+1, column=c, padx=5, pady=5)
                self.buttons[r][c] = button

        self.restart_button = tk.Button(self.game_frame, text="Reiniciar", font=("Arial", 14), bg="#ff6347", fg="#ffffff", command=self.reset_game)
        self.restart_button.grid(row=4, column=0, columnspan=3, pady=10)

        self.back_button = tk.Button(self.game_frame, text="Regresar al menú de inicio", font=("Arial", 14), bg="#ff6347", fg="#ffffff", command=self.return_to_main_menu)
        self.back_button.grid(row=5, column=0, columnspan=3, pady=10)

    def make_move(self, r, c):
        if self.board[r][c] is None and not self.check_winner():
            self.board[r][c] = self.current_player
            self.buttons[r][c].config(text=self.current_player)
            
            if self.check_winner():
                messagebox.showinfo("Fin del Juego", f"¡Jugador {self.current_player} gana!")
                self.root.after(1000, self.reset_game)
            elif all(self.board[r][c] is not None for r in range(3) for c in range(3)):
                messagebox.showinfo("Fin del Juego", "¡Es un empate!")
                self.root.after(1000, self.reset_game)
            else:
                if self.is_single_player:
                    if self.current_player == "X":
                        self.current_player = "O"
                        self.turn_label.config(text=f"Turno del jugador {self.current_player}")
                        self.ai_move()
                    else:
                        self.current_player = "X"
                        self.turn_label.config(text=f"Turno del jugador {self.current_player}")
                else:
                    # Cambia el turno entre jugadores en modo de 2 jugadores
                    self.current_player = "O" if self.current_player == "X" else "X"
                    self.turn_label.config(text=f"Turno del jugador {self.current_player}")

    def ai_move(self):
        if self.difficulty == "easy":
            r, c = self.random_ai_move()
        elif self.difficulty == "medium":
            r, c = self.medium_ai_move()
        else:  # hard
            r, c = self.hard_ai_move()
        self.board[r][c] = "O"
        self.buttons[r][c].config(text="O")
        if self.check_winner():
            messagebox.showinfo("Fin del Juego", "¡La IA gana!")
            self.root.after(1000, self.reset_game)
        elif all(self.board[r][c] is not None for r in range(3) for c in range(3)):
            messagebox.showinfo("Fin del Juego", "¡Es un empate!")
            self.root.after(1000, self.reset_game)
        else:
            self.current_player = "X"
            self.turn_label.config(text=f"Turno del jugador {self.current_player}")

    def random_ai_move(self):
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] is None]
        return random.choice(empty_cells)

    def medium_ai_move(self):
        # Estrategia simple de bloqueo y ataque para la IA media
        for r in range(3):
            for c in range(3):
                if self.board[r][c] is None:
                    self.board[r][c] = "O"
                    if self.check_winner():
                        self.board[r][c] = None
                        return (r, c)
                    self.board[r][c] = None

        for r in range(3):
            for c in range(3):
                if self.board[r][c] is None:
                    self.board[r][c] = "X"
                    if self.check_winner():
                        self.board[r][c] = None
                        return (r, c)
                    self.board[r][c] = None

        return self.random_ai_move()

    def hard_ai_move(self):
        best_score = -float('inf')
        best_move = None

        # Primero intentar ganar o bloquear
        for r in range(3):
            for c in range(3):
                if self.board[r][c] is None:
                    self.board[r][c] = "O"
                    if self.check_winner():
                        self.board[r][c] = None
                        return (r, c)
                    self.board[r][c] = None

        for r in range(3):
            for c in range(3):
                if self.board[r][c] is None:
                    self.board[r][c] = "X"
                    if self.check_winner():
                        self.board[r][c] = None
                        return (r, c)
                    self.board[r][c] = None

        # Elegir una esquina o el centro si está disponible
        for (r, c) in [(0, 0), (0, 2), (2, 0), (2, 2), (1, 1)]:
            if self.board[r][c] is None:
                return (r, c)

        return self.random_ai_move()

    def check_winner(self):
        for row in self.board:
            if row[0] == row[1] == row[2] and row[0] is not None:
                return True
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] and self.board[0][col] is not None:
                return True
        if self.board[0][0] == self.board[1][1] == self.board[2][2] and self.board[0][0] is not None:
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] and self.board[0][2] is not None:
            return True
        return False

    def reset_game(self):
        self.game_frame.pack_forget()
        if self.is_single_player:
            self.show_difficulty_menu()
        else:
            self.create_main_menu()

    def return_to_main_menu(self):
        self.game_frame.pack_forget()
        if hasattr(self, 'difficulty_frame'):
            self.difficulty_frame.pack_forget()
        self.create_main_menu()

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
