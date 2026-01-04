import random

# Random Player
# This player selects a move randomly, no "thinking"
class RandomPlayer:
    def get_move(self, board, training=False):
        # Get available positions
        empty = board.get_empty_positions()
        
        # If there are available positions, pick one randomly
        if empty:
            return random.choice(empty)
        else:
            return None

# Q-Learning Player
class QLPlayer:
    def __init__(self, player_id=1, learning_rate=0.1, epsilon=0.2):
        self.player_id = player_id
        self.learning_rate = learning_rate
        self.epsilon = epsilon
        self.q_values = {}
    
    # Get Q value
    def get_q(self, state, action):
        # Create a key for the state/action pair
        key = (state, action)

        # Return Q value, 0.0 if not found
        return self.q_values.get(key, 0.0)
    
    # Set Q value
    def set_q(self, state, action, value):
        # Create a key for the state/action pair
        key = (state, action)
        # Set the Q value
        self.q_values[key] = value
    
    def get_move(self, board, training=False):
        # Get current state and available actions
        state = board.get_state()
        empty = board.get_empty_positions()
        
        if not empty:
            return None
        
        # Greedy action selection
        if training and random.random() < self.epsilon:
            return random.choice(empty)
        
        # Pick action with highest Q-value
        best_action = empty[0]
        best_q = self.get_q(state, empty[0])
        
        # Loop through every other action
        for action in empty[1:]:
            # Get Q value
            q = self.get_q(state, action)

            # If q is better, update best
            if q > best_q:
                best_q = q
                best_action = action
        
        return best_action
    
    def learn(self, state, action, reward, next_state, next_actions, done):
        # Update Q values based on the Q-Learning formula
        current_q = self.get_q(state, action)
        
        # Get max Q value of next state
        if done or not next_actions:
            max_next_q = 0
        else:
            max_next_q = 0

            # Loop through next possible actions
            for a in next_actions:
                q = self.get_q(next_state, a)
            
                # If q is better, update max
                if q > max_next_q:
                    max_next_q = q
        
        # Q-Learning update:
        # Q(s,a) = Q(s,a) + α[r + γ*max(Q(s',a')) - Q(s,a)]
        new_q = current_q + self.learning_rate * (reward + 0.95 * max_next_q - current_q)
        self.set_q(state, action, new_q)
