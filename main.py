
# =====================================
# TERMINATOR AI SIMULATION
# STAGE 9: IMPROVED AI BEHAVIOUR
# =====================================


# =====================================
# JOHN CONNOR CLASS
# =====================================

class JohnConnor:

    def __init__(self, row, column, health):
        self.row = row
        self.column = column
        self.health = health

    def move(self, grid, direction, grid_size):

        new_row = self.row
        new_column = self.column

        if direction == "w":
            new_row -= 1
        elif direction == "s":
            new_row += 1
        elif direction == "a":
            new_column -= 1
        elif direction == "d":
            new_column += 1
        else:
            print("Invalid direction! John stays in place.")
            return

        if (0 < new_row < grid_size - 1
                and 0 < new_column < grid_size - 1):

            if grid[new_row][new_column] == ".":

                grid[self.row][self.column] = "."

                self.row = new_row
                self.column = new_column

                grid[self.row][self.column] = "J"

                print("John successfully moved!")

            else:
                print("Movement blocked! John stays in place.")

        else:
            print("Boundary reached! John stays in place.")

    def take_damage(self, damage_amount):
        self.health -= damage_amount


# =====================================
# T-800 GUARDIAN CLASS
# =====================================

class T800Guardian:

    def __init__(self, row, column):
        self.row = row
        self.column = column

    def move(self, grid, target_row, target_column, grid_size):

        distance = (
            abs(self.row - target_row)
            + abs(self.column - target_column)
        )

        # Guardian stays close to John
        if distance <= 2:
            print("T-800 is protecting John!")
            return

        # Move towards John if too far away
        new_position = move_towards(
            grid,
            self.row,
            self.column,
            target_row,
            target_column,
            grid_size
        )

        if new_position != (self.row, self.column):

            # Remove old guardian position
            grid[self.row][self.column] = "."

            # Update guardian position
            self.row, self.column = new_position

            # Mark new guardian position
            grid[self.row][self.column] = "G"

            print("T-800 moved closer to protect John!")

        else:
            print("T-800 could not reach John!")


# =====================================
# T-1000 ENEMY CLASS
# =====================================

class T1000Enemy:

    def __init__(self, row, column):
        self.row = row
        self.column = column

    def move(self, grid, target_row, target_column, grid_size):

        new_position = move_towards(
            grid,
            self.row,
            self.column,
            target_row,
            target_column,
            grid_size
        )

        if new_position != (self.row, self.column):

            # Remove old enemy position
            grid[self.row][self.column] = "."

            # Update enemy position
            self.row, self.column = new_position

            # Mark new enemy position
            grid[self.row][self.column] = "E"

            print("T-1000 moved closer to John!")

        else:
            print("T-1000 could not move closer.")


# =====================================
# AI MOVEMENT FUNCTION
# =====================================

def move_towards(grid, start_row, start_column,
                 target_row, target_column, grid_size):

    current_distance = (
        abs(start_row - target_row)
        + abs(start_column - target_column)
    )

    best_distance = current_distance

    best_row = start_row
    best_column = start_column

    possible_moves = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for row_change, column_change in possible_moves:

        new_row = start_row + row_change
        new_column = start_column + column_change

        if (0 < new_row < grid_size - 1
                and 0 < new_column < grid_size - 1):

            # Only move into empty cells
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
# CREATE THE GRID
# =====================================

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


# =====================================
# CREATE CHARACTER OBJECTS
# =====================================

john = JohnConnor(2, 2, 100)

guardian = T800Guardian(2, 3)

enemy = T1000Enemy(17, 17)

damage_amount = 20


# Place characters on the grid

grid[john.row][john.column] = "J"
grid[guardian.row][guardian.column] = "G"
grid[enemy.row][enemy.column] = "E"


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

    # JOHN CONNOR MOVEMENT

    print("\nJOHN CONNOR MOVEMENT")
    print("Current position:", john.row, john.column)

    print("\nChoose a direction:")
    print("W = Up")
    print("S = Down")
    print("A = Left")
    print("D = Right")

    direction = input("Enter your choice: ").lower()

    john.move(grid, direction, grid_size)

    print("John's position:", john.row, john.column)


    # T-800 GUARDIAN MOVEMENT

    print("\nT-800 GUARDIAN MOVEMENT")

    guardian.move(
        grid,
        john.row,
        john.column,
        grid_size
    )

    print("T-800 position:", guardian.row, guardian.column)


    # T-1000 ENEMY MOVEMENT

    print("\nT-1000 ENEMY MOVEMENT")

    enemy.move(
        grid,
        john.row,
        john.column,
        grid_size
    )

    print("T-1000 position:", enemy.row, enemy.column)


    # T-1000 DAMAGE SYSTEM

    distance_to_john = (
        abs(enemy.row - john.row)
        + abs(enemy.column - john.column)
    )

    if distance_to_john == 1:

        john.take_damage(damage_amount)

        print("\nWARNING! T-1000 HAS ATTACKED JOHN!")
        print("John has lost", damage_amount, "health points.")

    print("John's remaining health:", john.health)


    # CHECK IF JOHN HAS BEEN DEFEATED

    if john.health <= 0:

        print("\nJOHN CONNOR HAS BEEN DEFEATED!")
        print("GAME OVER!")

        completed_turns = turn
        break

    completed_turns = turn


    # DISPLAY UPDATED MAP

    print("\nSIMULATION MAP AFTER TURN", turn)

    for row in grid:
        print(" ".join(row))


# =====================================
# SIMULATION RESULTS
# =====================================

print("\nSIMULATION FINISHED!")

print("Total turns completed:", completed_turns)

print("John's final health:", john.health)

print("John's final position:", john.row, john.column)

print("T-800 final position:", guardian.row, guardian.column)

print("T-1000 final position:", enemy.row, enemy.column)
