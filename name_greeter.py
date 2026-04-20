import random, sys

# These variables keep track of the number of wins, losses, and ties.
print('ROCK, PAPER, SCISSORS')
wins = 0
losses = 0
ties = 0

while True:  # The main game loop
    print('%s Wins, %s Losses, %s Ties' % (wins, losses, ties))

    while True:  # The player input loop
        print('Enter your move: (r)ock (p)aper (s)cissors or q(quit)')
        player_move = input('> ')
        if player_move == 'q':
            sys.exit()  # quit the game
        if player_move in ('r', 'p', 's'):
            break  # break out of the player input loop.
        print('Type one of r, p, s, or q.')

    # Display what the player chose:
    if player_move == 'r':
        print('Rock versus...')
    elif player_move == 'p':
        print('Paper versus...')
    elif player_move == 's':
        print('Scissors versus...')

    # Display what the computer chose:
    move_number = random.randint(1, 3)
    if move_number == 1:
        computer_move = 'r'
        print('ROCK')
    elif move_number == 2:
        computer_move = 'p'
        print('PAPER')
    elif move_number == 3:
        computer_move = 's'
        print('SCISSORS')

    # Display and record the win/loss/tie:
    if player_move == computer_move:
        print('It is a tie!')
        ties += 1
    elif player_move == 'r' and computer_move == 's':
        print('YOU WIN!')
        wins += 1
    elif player_move == 'p' and computer_move == 'r':
        print('YOU WIN!')
        wins += 1
    elif player_move == 's' and computer_move == 'p':
        print('YOU WIN!')
        wins += 1
    elif player_move == 'r' and computer_move == 'p':
        print('YOU LOSE!')
        losses += 1
    elif player_move == 'p' and computer_move == 's':
        print('YOU LOSE!')
        losses += 1
    elif player_move == 's' and computer_move == 'r':
        print('YOU LOSE!')
        losses += 1
