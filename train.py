import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from tictactoe import Board, Game
from players import QLPlayer, RandomPlayer
from perfect_player import PerfectPlayer

# Train Q-Learning Player with default of 2500 games
def train_policy(num_games=2500):
    print(f"Starting to train {num_games} games!\n")
    
    # Create 2 QLPlayers
    p1 = QLPlayer(player_id=1, learning_rate=0.1, epsilon=0.2)
    p2 = QLPlayer(player_id=2, learning_rate=0.1, epsilon=0.2)
    # Create a game
    game = Game(p1, p2)
    
    p1_wins = 0
    p2_wins = 0
    draws = 0
    
    # Stats for plotting
    stats = []
    
    # Loop trough number of games to train
    for i in range(num_games):
        # Reset the board
        game.board.reset()
        # Start with player 1
        game.current_player = p1
        # Keep track of history for learning
        history = []
        
        # Game Loop for current game
        while True:
            # Get current state
            state = game.board.get_state()
            # Get current player
            player = game.current_player
            
            # Try to get a move
            move = player.get_move(game.board, training=True)
            
            # If no move is possible, it's most likely a draw, break out of the loop
            if move is None:
                break
            
            # Save state, move and player for learning
            history.append((state, move, player))
            
            # Get current player id
            if player == p1:
                player_id = 1
            else:
                player_id = 2

            # Make the move for the current player
            game.board.make_move(move, player_id)
            
            # Check if we have a winner
            winner = game.board.check_winner()

            # If we have a winner or a draw
            if winner != 0 or game.board.is_full():
                # Loop through the history
                for state, move, player in history:
                    # Get empty positions for next state
                    next_empty = game.board.get_empty_positions()
                    
                    # Check which player won
                    player_won = (winner == player.player_id)
                    
                    # Determine reward
                    if player_won:
                        reward = 1.0  # Player won, increase Q value
                    elif winner == 0:
                        reward = 0.0  # Draw, no change to Q value
                    else:
                        reward = -1.0 # Player lost, decrease Q value  
                    
                    # Let player learn
                    player.learn(state, move, reward, game.board.get_state(), next_empty, True)
                
                # Update stats over wins and draws
                if winner == 1:
                    p1_wins += 1
                elif winner == 2:
                    p2_wins += 1
                else:
                    draws += 1
                
                break
            
            # Switch player
            game.switch_player()
        
        # Update stats every 200 games to not flood the file
        if (i + 1) % 200 == 0:
            total = i + 1

            stats.append({
                'total_games': total,
                'p1_wins': p1_wins,
                'p2_wins': p2_wins,
                'draws': draws,
            })
    
    print("\nDone!\n")

    return p1, stats

# Test a trained policy against a given opponent
def test_policy(player, opponent, num_games=100):
    wins = 0
    losses = 0
    draws = 0
    
    # Create a game
    game = Game(player, opponent)
    
    # Loop through number of games
    for _ in range(num_games):
        # Get winner
        winner = game.play()

        # If player wins
        if winner == 1:
            wins += 1
        # If opponent wins
        elif winner == 2:
            losses += 1
        # Else it's a draw
        else:
            draws += 1
    
    return {
        'wins': wins,
        'losses': losses,
        'draws': draws,
        'win_rate': wins / num_games
    }


def plot_training(stats):
    # Arrays for plotting
    games = []
    
    p1_wins = []
    p1_rate = []
    
    p2_wins = []
    p2_rate = []

    draws = []
    draw_rate = []

    # Loop through stats and fill arrays
    for s in stats:
        games.append(s['total_games'])
        p1_wins.append(s['p1_wins'])
        p2_wins.append(s['p2_wins'])
        draws.append(s['draws'])

    # Loop through games to calculate rates
    for i in range(len(games)):
        game = games[i]

        # Add win and draw rates        
        p1_rate.append(p1_wins[i] / game * 100)
        p2_rate.append(p2_wins[i] / game * 100)
        draw_rate.append(draws[i] / game * 100)

    # Plot the data
    plt.figure(figsize=(10, 6))
    plt.plot(games, p1_rate, label='Player 1 Win Rate', marker='o')
    plt.plot(games, p2_rate, label='Player 2 Win Rate', marker='s')
    plt.plot(games, draw_rate, label='Draw Rate', marker='^')
    
    plt.xlabel('Total Games Played')
    plt.ylabel('Rate (%)')
    plt.title('Training Progress')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('training_progress.png', dpi=100)


if __name__ == "__main__":
    # Train the policy
    player, stats = train_policy(num_games=2500)
    
    # Test the trained policies
    print("Testing trained policies\n")
    
    perfect = PerfectPlayer(player_id=2)
    random_player = RandomPlayer()
    
    # Test against perfect for 100 games
    result_perfect = test_policy(player, perfect, num_games=100)
    # Test against random for 100 games
    result_random = test_policy(player, random_player, num_games=100)
    
    # Print results
    print(f"Results (Perfect Player):")
    print(f"Wins: {result_perfect['wins']}")
    print(f"Losses: {result_perfect['losses']}")
    print(f"Draws: {result_perfect['draws']}\n")
    
    print(f"Results (Random Player):")
    print(f"Wins: {result_random['wins']}")
    print(f"Losses: {result_random['losses']}")
    print(f"Draws: {result_random['draws']}\n")
    
    # Save the trained player
    import pickle
    with open('trained_player.pkl', 'wb') as f:
        pickle.dump(player.q_values, f)
        
    # Plot training data
    plot_training(stats)
