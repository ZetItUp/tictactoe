# BoardTic-Tac-Toe
# 0 = Empty
# 1 = X
# 2 = O
class Board:
    def __init__(self):
        self.grid = [0] * 9  
    
    def get_state(self):
        return tuple(self.grid)
    
    def is_valid(self, pos):
        return 0 <= pos < 9 and self.grid[pos] == 0
    
    def make_move(self, pos, player):
        if self.is_valid(pos):
            self.grid[pos] = player
            return True
        return False
    
    def get_empty_positions(self):
        # Return list of empty positions
        empty = []
        for i in range(9):
            if self.grid[i] == 0:
                empty.append(i)
        return empty
    
    def check_winner(self):
        # Check for a winner
        # All possible winning lines
        lines = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]
        
        for line in lines:
            l1 = self.grid[line[0]]
            l2 = self.grid[line[1]]
            l3 = self.grid[line[2]]
                
            # Check if all three are the same and not empty
            if l1 != 0 and l1 == l2 and l2 == l3:
                return l1  # Return winning player id
        
        return 0  # No winner
    
    def is_full(self):
        # Check if board is full
        for i in range(9):
            if self.grid[i] == 0:
                return False
        return True
    
    def reset(self):
        # Reset the board
        self.grid = [0] * 9
    
    def print_board(self):
        # Print the board
        symbols = {0: ' ', 1: 'X', 2: 'O'}
        print("\n")
        for i in range(3):
            print(f" {symbols[self.grid[i*3]]} | {symbols[self.grid[i*3+1]]} | {symbols[self.grid[i*3+2]]}")
            
            if i < 2:
                print("-----------")
        print("\n")


class Game:
    def __init__(self, player1, player2):
        self.board = Board()
        self.player1 = player1
        self.player2 = player2
        self.current_player = player1
    
    def switch_player(self):
        # Switch current player
        if self.current_player == self.player1:
            self.current_player = self.player2
        else:
            self.current_player = self.player1
    
    def play(self):
        # Start a game
        self.board.reset()
        self.current_player = self.player1
        
        while True:
            # Get move from current player
            move = self.current_player.get_move(self.board)
            if move is None:
                return 0  # Draw if no move available
            
            # Get player id
            if self.current_player == self.player1:
                player_id = 1
            else:
                player_id = 2
            
            # Make the move
            self.board.make_move(move, player_id)
            
            # Check for winner
            winner = self.board.check_winner()
            if winner != 0:
                return winner
            
            # Check for draw
            if self.board.is_full():
                # Draw
                return 0
            
            # Next player
            self.switch_player()
