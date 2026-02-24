#!/usr/bin/env python3
"""
tic_tac_toe.py

A command-line Tic-Tac-Toe game for two human players (hotseat),
with an optional AI opponent using the Minimax algorithm.

Features:
- Clean console UI
- Input validation (1–9 mapped to grid)
- Win/draw detection
- Optional AI opponent
- Move history tracking
- Replay functionality

Compatible with Python 3.8+
No external dependencies.

Run:
    python tic_tac_toe.py
"""

from typing import List, Optional, Tuple


class TicTacToe:
    """Core Tic-Tac-Toe game logic."""

    WIN_COMBINATIONS: Tuple[Tuple[int, int, int], ...] = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )

    def __init__(self) -> None:
        """Initialize an empty board and move history."""
        self.board: List[str] = [" "] * 9
        self.current_player: str = "X"
        self.move_history: List[int] = []

    def display_board(self) -> None:
        """Print the current board state."""
        board_display = [
            self.board[i] if self.board[i] != " " else str(i + 1)
            for i in range(9)
        ]
        print("\n")
        print(f" {board_display[0]} | {board_display[1]} | {board_display[2]} ")
        print("---+---+---")
        print(f" {board_display[3]} | {board_display[4]} | {board_display[5]} ")
        print("---+---+---")
        print(f" {board_display[6]} | {board_display[7]} | {board_display[8]} ")
        print("\n")

    def make_move(self, position: int) -> bool:
        """
        Attempt to place the current player's mark.

        :param position: Board index (0–8)
        :return: True if move successful, False otherwise
        """
        if self.board[position] == " ":
            self.board[position] = self.current_player
            self.move_history.append(position)
            return True
        return False

    def switch_player(self) -> None:
        """Switch active player."""
        self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self) -> Optional[str]:
        """
        Check for a winner.

        :return: 'X' or 'O' if winner exists, else None
        """
        for combo in self.WIN_COMBINATIONS:
            a, b, c = combo
            if (
                self.board[a] == self.board[b] == self.board[c]
                and self.board[a] != " "
            ):
                return self.board[a]
        return None

    def is_draw(self) -> bool:
        """Return True if the board is full and no winner."""
        return " " not in self.board and self.check_winner() is None

    def reset(self) -> None:
        """Reset board and state."""
        self.board = [" "] * 9
        self.current_player = "X"
        self.move_history.clear()


class MinimaxAI:
    """AI opponent using the Minimax algorithm."""

    def __init__(self, ai_player: str) -> None:
        self.ai_player = ai_player
        self.human_player = "O" if ai_player == "X" else "X"

    def best_move(self, game: TicTacToe) -> int:
        """Return best move index for AI."""
        best_score = float("-inf")
        move = -1

        for i in range(9):
            if game.board[i] == " ":
                game.board[i] = self.ai_player
                score = self._minimax(game, False)
                game.board[i] = " "
                if score > best_score:
                    best_score = score
                    move = i
        return move

    def _minimax(self, game: TicTacToe, is_maximizing: bool) -> int:
        winner = game.check_winner()
        if winner == self.ai_player:
            return 1
        if winner == self.human_player:
            return -1
        if game.is_draw():
            return 0

        if is_maximizing:
            best_score = float("-inf")
            for i in range(9):
                if game.board[i] == " ":
                    game.board[i] = self.ai_player
                    score = self._minimax(game, False)
                    game.board[i] = " "
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float("inf")
            for i in range(9):
                if game.board[i] == " ":
                    game.board[i] = self.human_player
                    score = self._minimax(game, True)
                    game.board[i] = " "
                    best_score = min(score, best_score)
            return best_score


def get_valid_input() -> int:
    """Prompt user for valid move (1–9)."""
    while True:
        move = input("Choose a position (1-9): ").strip()
        if move.isdigit():
            num = int(move)
            if 1 <= num <= 9:
                return num - 1
        print("Invalid input. Please enter a number from 1 to 9.")


def main() -> None:
    """Main game loop."""
    game = TicTacToe()

    print("Welcome to Tic-Tac-Toe!")
    mode = input("Play against AI? (y/n): ").strip().lower()
    ai = None
    if mode == "y":
        ai = MinimaxAI("O")

    while True:
        game.display_board()

        if ai and game.current_player == ai.ai_player:
            print("AI is thinking...")
            move = ai.best_move(game)
        else:
            print(f"Player {game.current_player}'s turn.")
            move = get_valid_input()

        if not game.make_move(move):
            print("Cell already taken. Try again.")
            continue

        winner = game.check_winner()
        if winner:
            game.display_board()
            print(f"🎉 Player {winner} wins!")
            print("Move history:", [m + 1 for m in game.move_history])
        elif game.is_draw():
            game.display_board()
            print("It's a draw!")
            print("Move history:", [m + 1 for m in game.move_history])
        else:
            game.switch_player()
            continue

        replay = input("Play again? (y/n): ").strip().lower()
        if replay == "y":
            game.reset()
            continue
        print("Thanks for playing!")
        break


if __name__ == "__main__":
    main()