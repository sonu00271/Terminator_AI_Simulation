
# =====================================
# TERMINATOR AI SIMULATION
# STAGE 6: HEALTH AND DAMAGE SYSTEM
# =====================================

# Create a 20 x 20 grid
grid_size = 20
grid = []

for row in range(grid_size):
    grid.append(["." for column in range(grid_size)])

# Create boundary walls
for i in range(grid_size):
    grid[0][i] = "#"
    grid[19][i] = "#"
    grid[i][0] = "#"
    grid[i][19] = "#"

# Add internal obstacles
obstacles = [
    (5, 5), (5, 6), (5, 7),
    (6, 5), (7, 5),
    (10, 10), (10, 11), (10, 12),
    (11, 10), (12, 10),
    (14, 4), (14, 5), (14, 6)
]

for row, column in obstacles:
    grid[row][column] = "#"

# Starting positions
john_row = 2
john_column = 2

guardian_row = 2
guardian_column = 3

enemy_row = 17
enemy_column = 17

# John's health settings
john_health = 100
damage_amount = 20

# Place characters on the map
grid[john_row][john_column] = "J"
grid[guardian_row][guardian_column] = "G"
grid[enemy_row][enemy_column] = "E"


# =====================================
# AI MOVEMENT FUNCTION
# =====================================

def move_towards(grid, start_row, start_column,
                 target_row, target_column):

    current_distance = (
        abs(start_row - target_row)
        + abs(start_column - target_column)
    )

    best_distance = current_distance
    best_row = start_row
    best_column = start_column

    possible_moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for row_change, column_change in possible_moves:

        new_row = start_row + row_change
        new_column = start_column + column_change

        if (0 < new_row < grid_size - 1
                and 0 < new_column < grid_size - 1):

            if grid[new_row][new_column] == ".":

                new_distance = (
                    abs(new_row - target_row)
                    + abs(new_column - target_column)
                )

                if new_distance < best_distance:
                    best_distance = new_distance
                    best_row = new_row
                    best_column = new_column

    return best_row, best_column


# =====================================
# RUN 10 SIMULATION TURNS
# =====================================

print("\nTERMINATOR AI SIMULATION")
print("========================")
print("The simulation will run for 10 turns.")

completed_turns = 0

for turn in range(1, 11):

    print("\n========================")
    print("TURN", turn)
    print("========================")

    # ---------------------------------
    # JOHN CONNOR MOVEMENT
    # ---------------------------------

    print("\nJOHN CONNOR MOVEMENT")
    print("Current position:", john_row, john_column)

    print("\nChoose a direction:")
    print("W = Up")
    print("S = Down")
    print("A = Left")
    print("D = Right")

    direction = input("Enter your choice: ").lower()

    new_john_row = john_row
    new_john_column = john_column

    if direction == "w":
        new_john_row -= 1
    elif direction == "s":
        new_john_row += 1
    elif direction == "a":
        new_john_column -= 1
    elif direction == "d":
        new_john_column += 1
    else:
        print("Invalid direction! John stays in place.")

    # Check John's movement
    if direction in ["w", "s", "a", "d"]:

        if (0 < new_john_row < grid_size - 1
                and 0 < new_john_column < grid_size - 1):

            if grid[new_john_row][new_john_column] == ".":

                grid[john_row][john_column] = "."

                john_row = new_john_row
                john_column = new_john_column

                grid[john_row][john_column] = "J"

                print("John successfully moved!")

            else:
                print("Movement blocked! John stays in place.")

        else:
            print("Boundary reached! John stays in place.")

    print("John's position:", john_row, john_column)

    # ---------------------------------
    # T-800 GUARDIAN MOVEMENT
    # ---------------------------------

    print("\nT-800 GUARDIAN MOVEMENT")

    new_guardian_row, new_guardian_column = move_towards(
        grid,
        guardian_row,
        guardian_column,
        john_row,
        john_column
    )

    if (new_guardian_row, new_guardian_column) != (
            guardian_row, guardian_column):

        grid[guardian_row][guardian_column] = "."

        guardian_row = new_guardian_row
        guardian_column = new_guardian_column

        grid[guardian_row][guardian_column] = "G"

        print("T-800 moved closer to John!")

    else:
        print("T-800 could not move closer.")

    print("T-800 position:", guardian_row, guardian_column)

    # ---------------------------------
    # T-1000 ENEMY MOVEMENT
    # ---------------------------------

    print("\nT-1000 ENEMY MOVEMENT")

    new_enemy_row, new_enemy_column = move_towards(
        grid,
        enemy_row,
        enemy_column,
        john_row,
        john_column
    )

    if (new_enemy_row, new_enemy_column) != (
            enemy_row, enemy_column):

        grid[enemy_row][enemy_column] = "."

        enemy_row = new_enemy_row
        enemy_column = new_enemy_column

        grid[enemy_row][enemy_column] = "E"

        print("T-1000 moved closer to John!")

    else:
        print("T-1000 could not move closer.")

    print("T-1000 position:", enemy_row, enemy_column)

    # ---------------------------------
    # T-1000 DAMAGE SYSTEM
    # ---------------------------------

    distance_to_john = (
        abs(enemy_row - john_row)
        + abs(enemy_column - john_column)
    )

    if distance_to_john == 1:

        john_health -= damage_amount

        print("\nWARNING! T-1000 HAS ATTACKED JOHN!")
        print("John has lost", damage_amount, "health points.")

    print("John's remaining health:", john_health)

    # Check if John has been defeated
    if john_health <= 0:

        print("\nJOHN CONNOR HAS BEEN DEFEATED!")
        print("GAME OVER!")

        completed_turns = turn
        break

    completed_turns = turn

    # ---------------------------------
    # DISPLAY UPDATED MAP
    # ---------------------------------

    print("\nSIMULATION MAP AFTER TURN", turn)

    for row in grid:
        print(" ".join(row))


# =====================================
# SIMULATION RESULTS
# =====================================

print("\nSIMULATION FINISHED!")
print("Total turns completed:", completed_turns)
print("John's final health:", john_health)
print("John's final position:", john_row, john_column)
print("T-800 final position:", guardian_row, guardian_column)
print("T-1000 final position:", enemy_row, enemy_column)
