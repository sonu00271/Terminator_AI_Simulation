
# =====================================
# TERMINATOR AI SIMULATION
# STAGE 11: SMARTER T-800 GUARDIAN AI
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
# BREADTH-FIRST SEARCH (BFS)
# =====================================

def find_path_bfs(grid, start_row, start_column,
                  target_row, target_column, grid_size):

    # Create a queue containing the starting position
    queue = [[(start_row, start_column)]]

    # Remember positions already explored
    visited = [(start_row, start_column)]

    # Possible movement directions
    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:

        # Get the next path
        path = queue.pop(0)

        # Get the current position
        current_row, current_column = path[-1]

        # Check whether the target has been reached
        if (current_row, current_column) == (target_row, target_column):
            return path

        # Explore neighbouring positions
        for row_change, column_change in directions:

            new_row = current_row + row_change
            new_column = current_column + column_change

            # Check grid boundaries
            if not (0 < new_row < grid_size - 1
                    and 0 < new_column < grid_size - 1):
                continue

            # Check whether the cell is available
            if grid[new_row][new_column] != ".":
                if (new_row, new_column) != (target_row, target_column):
                    continue

            # Check whether position was already visited
            if (new_row, new_column) not in visited:

                visited.append((new_row, new_column))

                # Create a new path
                new_path = path + [(new_row, new_column)]

                queue.append(new_path)

    return None


# =====================================
# T-800 GUARDIAN CLASS
# STAGE 11: PROTECTION AND INTERCEPTION
# =====================================

class T800Guardian:

    def __init__(self, row, column):
        self.row = row
        self.column = column

    def move(self, grid, target_row, target_column,
             enemy_row, enemy_column, grid_size):

        # Calculate distance between T-1000 and John
        enemy_distance = (
            abs(enemy_row - target_row)
            + abs(enemy_column - target_column)
        )

        # STAGE 11: INTERCEPTION MODE
        # If T-1000 is within 6 spaces of John,
        # T-800 tries to intercept the enemy.

        if enemy_distance <= 6:

            print("T-800 detected a nearby enemy!")
            print("T-800 is entering INTERCEPTION MODE!")

            path = find_path_bfs(
                grid,
                self.row,
                self.column,
                enemy_row,
                enemy_column,
                grid_size
            )

            if path is None:
                print("T-800 could not find a path to the enemy!")

            elif len(path) == 2:
                print("T-800 is next to the T-1000!")
                print("T-800 is blocking the enemy!")

            elif len(path) > 2:

                new_row, new_column = path[1]

                # Remove old guardian position
                grid[self.row][self.column] = "."

                # Update guardian position
                self.row = new_row
                self.column = new_column

                # Mark new guardian position
                grid[self.row][self.column] = "G"

                print("T-800 used BFS to intercept the T-1000!")

        else:

            # PROTECTION MODE
            print("T-800 is in PROTECTION MODE!")

            # Calculate distance between T-800 and John
            distance = (
                abs(self.row - target_row)
                + abs(self.column - target_column)
            )

            # Stay close to John
            if distance <= 2:
                print("T-800 is protecting John!")

            else:

                # Find a path back towards John
                path = find_path_bfs(
                    grid,
                    self.row,
                    self.column,
                    target_row,
                    target_column,
                    grid_size
                )

                if path is None:
                    print("T-800 could not find a path to John!")

                elif len(path) > 1:

                    new_row, new_column = path[1]

                    # Remove old guardian position
                    grid[self.row][self.column] = "."

                    # Update guardian position
                    self.row = new_row
                    self.column = new_column

                    # Mark new guardian position
                    grid[self.row][self.column] = "G"

                    print("T-800 moved closer to protect John!")


# =====================================
# T-1000 ENEMY CLASS
# =====================================

class T1000Enemy:

    def __init__(self, row, column):
        self.row = row
        self.column = column

    def move(self, grid, target_row, target_column, grid_size):

        # Use BFS to find the shortest path to John
        path = find_path_bfs(
            grid,
            self.row,
            self.column,
            target_row,
            target_column,
            grid_size
        )

        # Check whether a path was found
        if path is None:
            print("T-1000 could not find a path to John!")

        # If already next to John, do not move onto him
        elif len(path) == 2:
            print("T-1000 is next to John and is ready to attack!")

        # Move one step along the BFS path
        elif len(path) > 2:

            new_row, new_column = path[1]

            # Remove old enemy position
            grid[self.row][self.column] = "."

            # Update enemy position
            self.row = new_row
            self.column = new_column

            # Mark new enemy position
            grid[self.row][self.column] = "E"

            print("T-1000 used BFS to find a path!")
            print("T-1000 moved towards John!")

        else:
            print("T-1000 is already at John's position!")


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
print("Stage 11: Smarter T-800 Guardian AI")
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
        enemy.row,
        enemy.column,
        grid_size
    )

    print("T-800 position:", guardian.row, guardian.column)


    # T-1000 ENEMY MOVEMENT USING BFS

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


# =====================================
# TESTING BFS OBSTACLE AVOIDANCE
# =====================================

print("\nTESTING BFS OBSTACLE AVOIDANCE")

# Create a separate test grid
# This prevents the simulation characters from affecting the test.

test_grid = []

for row in range(grid_size):
    test_grid.append(["." for column in range(grid_size)])

# Add boundary walls to the test grid

for i in range(grid_size):
    test_grid[0][i] = "#"
    test_grid[19][i] = "#"
    test_grid[i][0] = "#"
    test_grid[i][19] = "#"

# Add the same obstacles

for row, column in obstacles:
    test_grid[row][column] = "#"

# Find a path around the obstacle at column 10

obstacle_test_path = find_path_bfs(
    test_grid,
    9, 10,
    13, 10,
    grid_size
)

if obstacle_test_path is not None:

    print("Obstacle avoidance test passed!")
    print("Path found:", obstacle_test_path)
    print("Number of steps:", len(obstacle_test_path) - 1)

else:

    print("No path found!")
