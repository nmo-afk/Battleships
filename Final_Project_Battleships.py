#able to generate random numbers#
import random

#function to assign column numbers to letters like in actual battle ship. The Letters eventually double up like AA AB AC etc.#
def column_letter(column):
    letter = ""
    
    while column >= 0:
        letter = chr(65 + column % 26) + letter
        column = column // 26 - 1
        
    return letter

#function that displayes empty grid given the dimensions#
def display_grid(rows, columns, grid=0, guesses=0, horizontal_ships=0, vertical_ships=0, set_up=False, reveal=False):
    display_legend(set_up, reveal)
    cell_width = len(column_letter(columns - 1)) + 4
    row_width = len(str(rows))
    
    print(" " * (row_width +1), end="")
    

    for column in range(columns):
        print(format(column_letter(column),"^" + str(cell_width)), end="")
        
    print()

    for row in range(1, rows + 1):
        print(format(row, str(row_width)), end=" ")

        for column in range(columns):
            position = cell_position(row, column, columns)
            symbol = cell_symbol(grid, guesses, horizontal_ships, vertical_ships, position, columns, set_up, reveal)
            print(format(symbol,"^" + str(cell_width)), end="")

        print()

#function that determines the minimum and maximum ships given dimensions and difficulty#
def ship_limits(rows, columns, difficulty):
    total_cells = rows * columns

    #I self determined the difficulty thresholds as 15% or less of the grid as hard then 30% as medium and 50% as easy.#
    #Divide by 200 instead of 100 because each ship occupies 2 spaces#
    max_hard = max(1,(total_cells * 15) // 200)
    max_medium = (total_cells * 30) // 200
    max_easy = (total_cells * 50) // 200

    if difficulty == "Hard":
        min_ships = 1
        max_ships = max_hard
        
    elif difficulty == "Medium":
        min_ships = max_hard + 1
        max_ships = max_medium

    elif difficulty == "Easy":
        min_ships = max_medium + 1
        max_ships = max_easy

    return min_ships, max_ships

#function to help validate any integer input be it columns, rows, ships given a range#
def validate_integer(prompt, minimum, maximum=None):
    valid = False

    while valid == False:
        try:
            number = int(input(prompt))

            if number < minimum:
                print("Minimum allowed value is", minimum)
            elif maximum != None and number > maximum:
                print("Maximum allowed value is", maximum)
            else:
                valid = True

        except ValueError:
            print("Please enter a valid whole number")

    return number

#function to validate text inputs#
def validate_choice(prompt, option1, option2, option3="", option4=""):
    choice = input(prompt).strip().capitalize()

    while choice == "" or (choice != option1 and choice != option2 and choice != option3 and choice != option4):
        print("Invalid input")
        choice = input(prompt).strip().capitalize()

    return choice

#function to assign a unique numerical index to every cell in the grid, regardless of dimensions#
def cell_position(row, column, columns):
    position = (row - 1) * columns + column

    return position

#function to determine whether a cell is empty (0) or occupied by a ship (1), an empty grid is grid = 0#
def cell_value(grid, position):
    value = (grid // (2 ** position)) % 2

    return value

#function to change the value of an empty cell from 0 to 1#
def set_cell(grid, position):
    if cell_value(grid, position) == 0:
        grid = grid + (2 ** position)

    return grid

#function to determine the coordinated of the second cell of a ship#
def ship_end(row, column, orientation, direction):
    if orientation == "Horizontal":
        if direction == "Left":
            return row, column - 1
        elif direction == "Right":
            return row, column + 1

    elif orientation == "Vertical":
        if direction == "Above":
            return row - 1, column
        elif direction == "Below":
            return row + 1, column
    return None, None

#function that validates ship placement within the grid to prevent overlapping ships#
def validate_placement(grid, rows, columns, row, column, orientation, direction):
    if row <1 or row > rows or column < 0 or column >= columns:
        return False

    row2, column2 = ship_end(row, column, orientation, direction)

    if row2 == None or column2 == None:
        return False

    if row2 < 1 or row2 > rows or column2 < 0 or column2 >= columns:
        return False

    position1 = cell_position(row, column, columns)
    position2 = cell_position(row2, column2, columns)

    if cell_value(grid, position1) == 1 or cell_value(grid, position2) == 1:
        return False

    return True

#function to place a ship horizontally or vertically after validating its placement#
def place_ship(grid, horizontal_ships, vertical_ships, rows, columns, row, column, orientation, direction):
    if validate_placement(grid, rows, columns, row, column, orientation, direction) == True:
        row2, column2 = ship_end(row, column, orientation, direction)

        position1 = cell_position(row, column, columns)
        position2 = cell_position(row2, column2, columns)

        grid = set_cell(grid, position1)
        grid = set_cell(grid, position2)

        ship_start = min(position1, position2)

        if orientation == "Horizontal":
            horizontal_ships = set_cell(horizontal_ships, ship_start)

        elif orientation == "Vertical":
            vertical_ships = set_cell(vertical_ships, ship_start)

    return grid, horizontal_ships, vertical_ships

#decided we should show a key above the grid for the different cell states so that's this function#
def display_legend(set_up=False, reveal=False):
    if set_up == True:
        print("[ ] = Empty  [S] = Ship")

    elif reveal == True:
        print("[ ] = Empty  [S] = Ship  [X] = Hit  [O] = Miss  [#] = Sunken Ship")

    else:
        print("[ ] = Unknown  [X] = Hit  [O] = Miss  [#] = Sunken Ship")

    print()

#function that converts alphabetical input for column back to a numberical index#
def column_number(letter):
    column = 0

    for character in letter:
        column = column * 26 + ord(character) - 64

    return column - 1

#function to validate combine alphabetical column and numerical row input#
def validate_coordinate(prompt, rows, columns):
    valid = False

    while valid == False:
        coordinate = input(prompt).strip().upper()

        letter = ""
        number = ""
        valid = True

        for character in coordinate:
            if character >= "A" and character <= "Z" and number == "":
                letter = letter + character

            elif character >= "0" and character <= "9":
                number = number + character

            else:
                valid = False
                break

        if valid == False or letter == "" or number == "":
            print("Invalid coordinate")
            valid = False

        else:
            try:
                row = int(number)
                column = column_number(letter)

                if row < 1 or row > rows:
                    print("Row must be between 1 and",rows)
                    valid = False
                    
                elif column >= columns:
                    print("Maximum column in the grid is",column_letter(columns - 1))
                    valid = False
                    
            except ValueError:
                print("Invalid row number")
                valid = False

    return row, column

#function to validate a guess and prevent the player from guessing the same cell twice#
def validate_guess(guesses, rows, columns):
    valid = False

    while valid == False:
        row, column = validate_coordinate("Enter your guess:", rows, columns)

        position = cell_position(row, column, columns)

        if cell_value(guesses, position) == 1:
            print("You have already guessed this cell")
        else:
            valid = True

    return position

#function to determine the available directions for ship placement#
def available_directions(grid, rows, columns, row, column):
    left = validate_placement(grid, rows, columns, row, column, "Horizontal", "Left")
    right = validate_placement(grid, rows, columns, row, column, "Horizontal", "Right")
    above = validate_placement(grid, rows, columns, row, column, "Vertical", "Above")
    below = validate_placement(grid, rows, columns, row, column, "Vertical", "Below")

    return left, right, above, below

#function to validate starting coordinate for manual ship placement#
def validate_ship_start(grid, rows, columns):
    valid = False

    while valid == False:
        row, column = validate_coordinate("Enter ship's starting coordinate:", rows, columns)

        position = cell_position(row, column, columns)

        if cell_value(grid, position) == 1:
            print("This cell is already occupied by a ship")

        else:
            left, right, above, below = available_directions(grid, rows, columns, row, column)

            if left or right or above or below:
                valid = True
            else:
                print("There is no available space next to this cell")

    return row, column, left, right, above, below

#function to display available directions and validate the selected ship direction#
def select_direction(rows, columns, row, column, left, right, above, below):
    option_left = "Left"
    option_right = "Right"
    option_above = "Above"
    option_below = "Below"

    if left == False:
        option_left = ""

        if column == 0:
            print("Left is outside the grid")
        else:
            print("Left is occupied by a ship")

    if right == False:
        option_right = ""

        if column == columns - 1:
            print("Right is outside the grid")
        else:
            print("Right is occupied by a ship")

    if above == False:
        option_above = ""

        if row == 1:
            print("Above is outside the grid")
        else:
            print("Above is occupied by a ship")

    if below == False:
        option_below = ""

        if row == rows:
            print("Below is outside the grid")
        else:
            print("Below is occupied by a ship")

    print("Available directions:",option_left,option_right,option_above,option_below)

    direction = validate_choice("Select direction:",option_left,option_right,option_above,option_below)

    if direction == "Left" or direction == "Right":
        orientation = "Horizontal"
    else:
        orientation = "Vertical"

    return orientation, direction

#function to randonmly generate and place the computer's ships#
def random_ship_placement(rows, columns, ships):
    grid = 0
    horizontal_ships = 0
    vertical_ships = 0
    placed = 0

    while placed < ships:
        row = random.randint(1, rows)
        column = random.randint(0, columns - 1)

        if random.randint(0, 1) == 0:
            orientation = "Horizontal"
            direction = "Right"
        else:
            orientation = "Vertical"
            direction = "Below"

        previous_grid = grid

        grid, horizontal_ships, vertical_ships = place_ship(grid, horizontal_ships, vertical_ships, rows, columns, row, column, orientation, direction)

        if grid != previous_grid:
            placed = placed + 1

    return grid, horizontal_ships, vertical_ships

#function to identify the other cell belonging to the same ship#
def ship_partner(horizontal_ships, vertical_ships, position, columns):
    if cell_value(horizontal_ships, position) == 1:
        return position + 1

    elif cell_value(vertical_ships, position) == 1:
        return position + columns

    elif position % columns > 0 and cell_value(horizontal_ships, position - 1) == 1:
        return position - 1

    elif position >= columns and cell_value(vertical_ships, position - columns) == 1:
        return position - columns

    return None

#function to determine whether both cells of a ship have been hit#
def check_sunk(guesses, horizontal_ships, vertical_ships, position, columns):
    partner = ship_partner(horizontal_ships, vertical_ships, position, columns)

    if partner == None:
        return False

    if cell_value(guesses, position) == 1 and cell_value(guesses, partner) == 1:
        return True

    return False

#function to determine the correct symbol to display for each cell#
def cell_symbol(grid, guesses, horizontal_ships, vertical_ships, position, columns, set_up=False, reveal=False):
    occupied = cell_value(grid, position)

    if set_up == True:
        if occupied == 1:
            return "[S]"
        else:
            return "[ ]"

    if cell_value(guesses, position) == 0:
        if reveal == True and occupied == 1:
            return "[S]"
        else:
            return "[ ]"

    if occupied == 0:
        return "[O]"

    if check_sunk(guesses, horizontal_ships, vertical_ships, position, columns) == True:
        return "[#]"

    return "[X]"

#function for manually placing ships#
def manual_ship_placement(rows, columns, ships):
    grid = 0
    horizontal_ships = 0
    vertical_ships = 0

    display_grid(rows, columns, grid, set_up=True)

    for ship in range(1, ships + 1):
        print("Placing ship", ship, "of", ships)

        row, column, left, right, above, below = validate_ship_start(grid, rows, columns)

        orientation, direction = select_direction(rows, columns, row, column, left, right, above, below)

        grid, horizontal_ships, vertical_ships = place_ship(grid, horizontal_ships, vertical_ships, rows, columns, row, column, orientation, direction)

        display_grid(rows, columns, grid, set_up=True)

    return grid, horizontal_ships, vertical_ships

#function to record a guess and determine if its a hit, miss, or sunken ship#
def check_hit(grid, guesses, horizontal_ships, vertical_ships, position, columns):
    guesses = set_cell(guesses, position)

    hit = cell_value(grid, position) == 1
    sunk = False

    if hit == True:
        sunk = check_sunk(guesses, horizontal_ships, vertical_ships, position, columns)

        if sunk == True:
            print("You sunk a ship!")
        else:
            print("Hit!")
    else:
        print("Miss!")

    return guesses, hit, sunk

#function to determine the max attempts based on grid size, ships, and difficulty only for single player and preset 4x4 is 5 to comply with assignment#
def attempt_limits(rows, columns, ships, difficulty):
    if rows == 4 and columns == 4 and ships == 1:
        return 5

    required_hits = ships * 2
    empty_cells = rows * columns - required_hits

    if difficulty == "Hard":
        attempts = required_hits + (empty_cells * 25) // 100

    elif difficulty == "Medium":
        attempts = required_hits + (empty_cells * 40) // 100

    elif difficulty == "Easy":
        attempts = required_hits + (empty_cells * 60) // 100

    return attempts

#function that determines whether all ships are sunk#
def check_win(hits, ships):
    if hits == ships * 2:
        return True

    return False

#function that validates player names just to prevent duplicate names or empty names#
def validate_name(prompt, other_name=""):
    valid = False

    while valid == False:
        name = input(prompt).strip()

        if name == "":
            print("Name cannot be empty")

        elif name.lower() == other_name.lower():
            print("Players must have different names")

        else:
            valid = True

    return name

#function to pass the game to the next player after they share a screen#
def player_handover(next_player):
    input("Press Enter when you are ready to hide your board.")
    print("\n" * 50)
    print("Pass the keyboard to", next_player)
    input(next_player + ", press Enter when you are ready.")

#function to process one valid guess and update the player's totals#
def player_turn(rows, columns, grid, guesses, horizontal_ships, vertical_ships,attempts_used, hits, ships_sunk):
    position = validate_guess(guesses, rows, columns)

    guesses, hit, sunk = check_hit(grid, guesses, horizontal_ships, vertical_ships, position, columns)

    attempts_used = attempts_used + 1

    if hit:
        hits = hits + 1

    if sunk:
        ships_sunk = ships_sunk + 1

    return guesses, attempts_used, hits, ships_sunk

#function to display game statistics#
def display_statistics(attempts_used, hits, ships_sunk, ships, attempt_limit=None):
    misses = attempts_used - hits
    accuracy = 0.0

    if attempts_used > 0:
        accuracy = (hits / attempts_used) * 100

    print()
    print("Attempts used:", attempts_used)

    if attempt_limit is not None:
        remaining = attempt_limit - attempts_used
        print("Attempts remaining:", str(remaining) + "/" + str(attempt_limit))

    print("Successful hits:", str(hits) + "/" + str(ships * 2))
    print("Misses:", misses)
    print("Accuracy:", format(accuracy, ".1f") + "%")
    print("Ships sunk:", str(ships_sunk) + "/" + str(ships))
    print()

#single player mode function#
def single_player(rows, columns):
    difficulty = validate_choice("What difficulty would you like? Easy, Medium, or Hard: ","Easy", "Medium", "Hard")

    min_ships, max_ships = ship_limits(rows, columns, difficulty)
    ships = random.randint(min_ships, max_ships)
    grid, horizontal_ships, vertical_ships = random_ship_placement(rows, columns, ships)

    attempt_limit = attempt_limits(rows, columns, ships, difficulty)
    attempts_used = 0
    guesses = 0
    hits = 0
    ships_sunk = 0

    if ships == 1:
        print("You have", attempt_limit, "attempts to find 1 ship")
    else:
        print("You have", attempt_limit, "attempts to find", ships, "ships")

    display_grid(rows, columns, grid, guesses, horizontal_ships, vertical_ships)

    game_over = False
    while not game_over:
        guesses, attempts_used, hits, ships_sunk = player_turn(rows, columns, grid, guesses, horizontal_ships, vertical_ships,attempts_used, hits, ships_sunk)

        if check_win(hits, ships):
            print("Congratulations! You sunk all the battleships!")
            game_over = True
        elif attempts_used >= attempt_limit:
            print("You have run out of attempts. The computer wins!")
            game_over = True

        display_statistics(attempts_used, hits, ships_sunk, ships, attempt_limit)

        if game_over:
            print("Final board:")

        display_grid(rows, columns, grid, guesses, horizontal_ships, vertical_ships,
                     reveal=game_over)

#2 player mode function#
def multiplayer(rows, columns):
    player1_name = validate_name("Player 1, enter your name: ")
    player2_name = validate_name("Player 2, enter your name: ", player1_name)

    _, max_ships = ship_limits(rows, columns, "Easy")
    ships = validate_integer("How many ships will each player place (1 to " + str(max_ships) + ")? ",1, max_ships)

    print(player2_name + ", look away while " + player1_name + " places their ships.")
    player1_grid, player1_horizontal, player1_vertical = manual_ship_placement(rows, columns, ships)

    player_handover(player2_name)
    print(player1_name + ", look away while " + player2_name + " places their ships.")
    player2_grid, player2_horizontal, player2_vertical = manual_ship_placement(rows, columns, ships)

    player1_guesses = 0
    player1_attempts_used = 0
    player1_hits = 0
    player1_ships_sunk = 0

    player2_guesses = 0
    player2_attempts_used = 0
    player2_hits = 0
    player2_ships_sunk = 0

    if random.randint(1, 2) == 1:
        current_player = player1_name
        player_handover(current_player)
    else:
        current_player = player2_name

    print(current_player, "goes first.")

    winner = ""
    while winner == "":
        print()
        print(current_player + "'s turn")
        print("Your fleet:")

        if current_player == player1_name:
            display_grid(rows, columns, player1_grid, player2_guesses,player1_horizontal, player1_vertical, reveal=True)
            opponent = player2_name
            target_grid = player2_grid
            target_horizontal, target_vertical = player2_horizontal, player2_vertical
            guesses, attempts_used = player1_guesses, player1_attempts_used
            hits, ships_sunk = player1_hits, player1_ships_sunk
        else:
            display_grid(rows, columns, player2_grid, player1_guesses,player2_horizontal, player2_vertical, reveal=True)
            opponent = player1_name
            target_grid = player1_grid
            target_horizontal, target_vertical = player1_horizontal, player1_vertical
            guesses, attempts_used = player2_guesses, player2_attempts_used
            hits, ships_sunk = player2_hits, player2_ships_sunk

        print("Your guesses against", opponent)
        display_grid(rows, columns, target_grid, guesses, target_horizontal, target_vertical)

        guesses, attempts_used, hits, ships_sunk = player_turn(rows, columns, target_grid, guesses, target_horizontal, target_vertical,attempts_used, hits, ships_sunk)

        if current_player == player1_name:
            player1_guesses, player1_attempts_used = guesses, attempts_used
            player1_hits, player1_ships_sunk = hits, ships_sunk
        else:
            player2_guesses, player2_attempts_used = guesses, attempts_used
            player2_hits, player2_ships_sunk = hits, ships_sunk

        print("Updated guesses against", opponent)
        display_grid(rows, columns, target_grid, guesses, target_horizontal, target_vertical)
        display_statistics(attempts_used, hits, ships_sunk, ships)

        if check_win(hits, ships):
            winner = current_player
        else:
            player_handover(opponent)
            current_player = opponent
        print()
    print(winner, "wins!")
    print()

    print("Final fleet for", player1_name)
    display_grid(rows, columns, player1_grid, player2_guesses,player1_horizontal, player1_vertical, reveal=True)

    print("Final fleet for", player2_name)
    display_grid(rows, columns, player2_grid, player1_guesses,player2_horizontal, player2_vertical, reveal=True)

    print("Shooting statistics for", player1_name)
    display_statistics(player1_attempts_used, player1_hits, player1_ships_sunk, ships)

    print("Shooting statistics for", player2_name)
    display_statistics(player2_attempts_used, player2_hits, player2_ships_sunk, ships)
#main function#
def main():
    rows = validate_integer("How many rows would you like to be in the grid? (minimum 4):",4)   
    columns = validate_integer("How many columns would you like to be in the grid? (minimum 4):",4)

    players = validate_choice("How many players? (1 or 2)", "1", "2")

    if players == "1":
        single_player(rows, columns)
    elif players == "2":
        multiplayer(rows, columns)        

#loop to make sure game is able to be replayed#
play_again = "Yes"

while play_again == "Yes":
    main()

    play_again = validate_choice("Would you like to play again? Yes or No:", "Yes", "No")

print("Thank you for playing Battleships!")
