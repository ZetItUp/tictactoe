import pickle
from tictactoe import Board, Game
from players import QLPlayer, RandomPlayer
from perfect_player import PerfectPlayer

# Load trained QLPlayer from file
def load_trained_player():
    try:
        with open('trained_player.pkl', 'rb') as f:
            # Load the Q values from the pickle file
            q_values = pickle.load(f)
        
        # Create a QLPlayer and set its Q values
        player = QLPlayer(player_id=1)
        player.q_values = q_values

        return player
    except FileNotFoundError:
        print("No trained player found. Please train a player first.")
        return None

# Start a game against the AI player
# ai_is_player1: 
# If True player 1 (X) is the AI
# else player 2 (O) is the AI 
def play_game(ai_player, ai_is_player1=False):
    board = Board()
    
    # Inform the user who is who
    if ai_is_player1:
        print("\nYou are O (player 2), AI is X (player 1)\n")
        ai_player_number = 1
    else:
        print("\nYou are X (player 1), AI is O (player 2)\n")
        ai_player_number = 2
    
    # X always starts
    current_player = 1
    
    # Game loop
    while True:
        # Print the board
        board.print_board()
        
        # Check whose turn it is
        if current_player == ai_player_number:
            # AI's turn
            # Get move for AI, we are not training here
            move = ai_player.get_move(board, training=False)
            
            # If we can't find a move, it's a draw
            if move is None:
                print("Draw!")
                break

            # Make the move
            board.make_move(move, current_player)
            print(f"AI made the move {move}")
        else:
            # Players turn
            while True:
                try:
                    # Get players move 
                    pos = int(input("Your move (0-8): "))
                    
                    # Check if the move is valid
                    if board.is_valid(pos):
                        # Make the move
                        board.make_move(pos, current_player)
                        break
                    else:
                        # Notify that the position is invalid
                        print("Invalid position!")
                except ValueError:
                    # Invalide value
                    print("Enter a number between 0 and 8")
        
        # Check winner
        winner = board.check_winner()

        if winner != 0:
            board.print_board()
            if winner == ai_player_number:
                print("AI wins!")
            else:
                print("You win!")

            break
        
        # Check if board is full
        if board.is_full():
            # If it is, it's a draw
            board.print_board()
            print("Draw!")
            break
        
        # Next player
        if current_player == 1:
            current_player = 2
        else:
            current_player = 1


if __name__ == "__main__":
    # Print a menu 
    print("=" * 21)
    print("     TIC-TAC-TOE")
    print("=" * 21)
    print("\nGame Menu")
    print("Which type of AI do you want to play against?")
    print("1. Q-Learning Player (Trained AI)")
    print("2. Perfect Player (Minimax)")
    print("3. Random Player (Makes random moves)")

    choice = input("\nSelect (1-3): ")
    
    if choice == "1":
        # Try to load trained player
        player = load_trained_player()

        # If successful start game
        if player:
            play_game(player)

    elif choice == "2":
        # Start a game against a perfect player
        player = PerfectPlayer(player_id=2)
        play_game(player)

    elif choice == "3":
        # Start a game against a random player
        player = RandomPlayer()
        play_game(player)
