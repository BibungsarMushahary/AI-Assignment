# -*- coding: utf-8 -*-
"""
Created on Fri Jun 12 20:58:06 2026

@author: Bibun
"""

import math
import random

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.current_winner = None
        self.ai_player = 'O'
        self.human_player = 'X'
    
    def print_board(self):
        """Print the current board"""
        print("\n")
        for i in range(0, 9, 3):
            print(f" {self.board[i]} | {self.board[i+1]} | {self.board[i+2]} ")
            if i < 6:
                print("---+---+---")
        print("\n")
    
    def print_board_with_numbers(self):
        
        print("\n")
        for i in range(0, 9, 3):
            print(f" {i} | {i+1} | {i+2} ")
            if i < 6:
                print("---+---+---")
        print("\n")
    
    def available_moves(self):
        
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def empty_squares(self):
        
        return ' ' in self.board
    
    def num_empty_squares(self):
        
        return self.board.count(' ')
    
    def make_move(self, position, player):
       
        if self.board[position] == ' ':
            self.board[position] = player
            if self.winner(position, player):
                self.current_winner = player
            return True
        return False
    
    def winner(self, position, player):
       
        row = position // 3
      
        if all(self.board[row*3 + i] == player for i in range(3)):
            return True
        
        col = position % 3
     
        if all(self.board[col + i*3] == player for i in range(3)):
            return True
        
        
        if position % 2 == 0:
            if all(self.board[i] == player for i in [0, 4, 8]):
                return True
            if all(self.board[i] == player for i in [2, 4, 6]):
                return True
        
        return False
    
    def minimax(self, state, depth, is_maximizing):
       
        
        if self.check_winner_ai(state, self.ai_player):
            return 10 - depth
        elif self.check_winner_ai(state, self.human_player):
            return -10 + depth
        elif self.is_board_full_ai(state):
            return 0
        
        if is_maximizing:
            
            best_score = -math.inf
            for position in self.get_empty_positions_ai(state):
                
                state[position] = self.ai_player
                
                score = self.minimax(state, depth + 1, False)
                
                state[position] = ' '
               
                best_score = max(score, best_score)
            return best_score
        else:
          
            best_score = math.inf
            for position in self.get_empty_positions_ai(state):
                
                state[position] = self.human_player
               
                score = self.minimax(state, depth + 1, True)
                
                state[position] = ' '
                
                best_score = min(score, best_score)
            return best_score
    
    def get_best_move(self):
        
        best_score = -math.inf
        best_move = None
        
        
        for position in self.available_moves():
            
            self.board[position] = self.ai_player
           
            score = self.minimax(self.board, 0, False)
            
            self.board[position] = ' '
            
            
            if score > best_score:
                best_score = score
                best_move = position
        
        return best_move
    
    def check_winner_ai(self, board, player):
        
       
        for i in range(0, 9, 3):
            if all(board[i + j] == player for j in range(3)):
                return True
        
       
        for i in range(3):
            if all(board[i + j * 3] == player for j in range(3)):
                return True
        
       
        if all(board[i] == player for i in [0, 4, 8]):
            return True
        if all(board[i] == player for i in [2, 4, 6]):
            return True
        
        return False
    
    def is_board_full_ai(self, board):
       
        return ' ' not in board
    
    def get_empty_positions_ai(self, board):
        
        return [i for i, spot in enumerate(board) if spot == ' ']


def play_game():
    
    print("=" * 50)
    print("     TIC-TAC-TOE WITH MINIMAX AI")
    print("=" * 50)
    print("\nAI uses Minimax algorithm - It's UNBEATABLE!")
    print("You play as X, AI plays as O")
    print("Enter positions 0-8 to make your move")
    
    game = TicTacToe()
    
   
    print("\nPosition numbers:")
    game.print_board_with_numbers()
    
   
    while True:
        choice = input("\nWho goes first? (1 for Human, 2 for AI): ").strip()
        if choice == '1':
            human_turn = True
            break
        elif choice == '2':
            human_turn = False
            break
        else:
            print("Invalid choice! Enter 1 or 2")
    
    print("\nGame Start!\n")
    
    while game.empty_squares():
        if human_turn:
            
            game.print_board()
            
            while True:
                try:
                    move = int(input(f"Your move (0-8): "))
                    if move < 0 or move > 8:
                        print("Please enter a number between 0 and 8")
                    elif move not in game.available_moves():
                        print("That spot is already taken!")
                    else:
                        break
                except ValueError:
                    print("Please enter a valid number!")
            
            game.make_move(move, game.human_player)
            
            if game.current_winner:
                game.print_board()
                print("\n YOU WIN! ")
                print("(This shouldn't happen with perfect AI... are you sure? )")
                break
            
            human_turn = False
        
        else:
           
            print("\nAI is thinking...")
            move = game.get_best_move()
            
            if move is not None:
                game.make_move(move, game.ai_player)
                print(f"AI plays at position {move}")
                
                if game.current_winner:
                    game.print_board()
                    print("\n AI WINS! ")
                    print("Better luck next time!")
                    break
            
            human_turn = True
        
        
        if not game.empty_squares() and not game.current_winner:
            game.print_board()
            print("\n IT'S A TIE! ")
            print("Well played!")
            break
    
    
    play_again = input("\n\nPlay again? (y/n): ").lower().strip()
    if play_again == 'y':
        play_game()
    else:
        print("\nThanks for playing!")


def demo_minimax():
    
    print("=" * 50)
    print("     MINIMAX ALGORITHM DEMONSTRATION")
    print("=" * 50)
    
    game = TicTacToe()
    
   
    print("\n\n1️⃣  EXAMPLE 1: AI can win in one move")
    print("-" * 40)
    test_board1 = ['X', 'O', 'X',
                   'O', ' ', ' ',
                   ' ', ' ', ' ']
    game.board = test_board1
    game.print_board()
    
    best_move = game.get_best_move()
    print(f"\nAI's best move: Position {best_move}")
    print("Reason: AI can win by placing O in this position")
    
    
    print("\n\n2️⃣  EXAMPLE 2: AI must block human from winning")
    print("-" * 40)
    test_board2 = ['X', 'X', ' ',
                   'O', 'O', ' ',
                   ' ', ' ', ' ']
    game.board = test_board2
    game.print_board()
    
    best_move = game.get_best_move()
    print(f"\nAI's best move: Position {best_move}")
    print("Reason: AI must block human's potential win")
    
   
    print("\n\n3️⃣  EXAMPLE 3: Strategic move selection")
    print("-" * 40)
    test_board3 = ['X', ' ', ' ',
                   ' ', 'O', ' ',
                   ' ', ' ', 'X']
    game.board = test_board3
    game.print_board()
    
    best_move = game.get_best_move()
    print(f"\nAI's best move: Position {best_move}")
    print("Reason: AI chooses the optimal strategic position")


def main():
    """Main menu"""
    while True:
        print("\n" + "=" * 50)
        print("         MAIN MENU")
        print("=" * 50)
        print("1. Play Tic-Tac-Toe against AI")
        print("2. See Minimax Algorithm Demo")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            play_game()
        elif choice == '2':
            demo_minimax()
            input("\nPress Enter to continue...")
        elif choice == '3':
            print("\nThanks for playing! Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter 1, 2, or 3")


if __name__ == "__main__":
    main()