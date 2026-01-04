import pickle

# Load the perfect policy from file
def load_perfect_policy():
    try:
        with open('perfectPolicy.p', 'rb') as f:
            # Load the policy from the pickle file
            policy = pickle.load(f)
        return policy
    except FileNotFoundError:
        print("perfectPolicy.p was not found!")
        return None


# Class for a perfect player using stored policy
class PerfectPlayer:
    def __init__(self, player_id=1):
        self.player_id = player_id
        self.policy = load_perfect_policy()
        
    # Get move based on perfect policy
    # training parameter is not used here, but required for compatibility
    def get_move(self, board, training=False):
        state = board.get_state()

        # If state not in policy
        if state not in self.policy:
            # Get empty positions
            empty = board.get_empty_positions()
            if empty:
                # Return first available move
                return empty[0]
            
            return None

        # Get move values from policy
        move_values = self.policy[state]
        # Get empty positions
        empty = board.get_empty_positions()

        # Keep track of best move
        best_move = 0
        # Set best value to first move's value
        best_value = move_values[0]

        # Loop through other moves
        for i in range(1, len(empty)):
            # Get current move value
            value = move_values[i]

            # If current value is higher than best value
            if value > best_value:
                # Update best value
                best_value = value
                # Update best move index
                best_move = i

        # Return the best move
        return empty[best_move]

    
    # Minimax algorithm to create the perfect policy
    # is_maximizing: 
    # True if it's the maximizing player's turn
    # False if it's the minimizing player's turn
    def minimax(self, board, depth, is_maximizing):
        # Check states
        winner = board.check_winner()

        # We prefer faster wins and slower losses
        # So we adjust the score based on depth
        if winner == self.player_id:
            # By subtracting depth from 10 (since we have at most 9 moves)
            # We get higher scores for faster wins
            return 10 - depth
        
        if winner == self.opponent_id:
            # By subtraction 10 from depth
            # We get lower scores for slower losses
            return depth - 10
        
        # Check if board is full
        if board.is_full():
            # This is a draw
            return 0 
        
        # Recursive case
        empty = board.get_empty_positions()
        
        # Is it maximizing player's turn?
        if is_maximizing:
            # Set max_value to -infinity for simplicity
            max_value = float('-inf')
            
            # Loop through all possible moves
            for move in empty:
                # Attempt to make move
                board.grid[move] = self.player_id
                # Get value from minimax recursively
                value = self.minimax(board, depth + 1, False)
                # Reset move
                board.grid[move] = 0
                # Update max_value
                max_value = max(max_value, value)
            
            return max_value
        else:
            # Set min_value to +infinity for simplicity
            min_value = float('inf')

            # Loop through all possible moves
            for move in empty:
                # Attempt to make move
                board.grid[move] = self.opponent_id
                # Get value from minimax recursively
                value = self.minimax(board, depth + 1, True)
                # Reset move
                board.grid[move] = 0
                # Update min_value
                min_value = min(min_value, value)
            
            return min_value
