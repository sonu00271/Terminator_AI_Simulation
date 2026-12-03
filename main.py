
# =====================================
# TERMINATOR AI SIMULATION
# STAGE 13: IMPROVED AUTONOMOUS JOHN AI
# =====================================


# =====================================
# JOHN CONNOR CLASS
# =====================================

class JohnConnor:

    def __init__(self, row, column, health):
        self.row = row
        self.column = column
        self.health = health

    def autonomous_move(self, grid, enemy_row, enemy_column,
                        guardian_row, guardian_column, grid_size):

        enemy_distance = (
            abs(self.row - enemy_row)
            + abs(self.column - enemy_column)
        )

        if enemy_distance > 6:
            print("John is safe. No nearby enemy detected.")
            return

        print("WARNING! John detected the T-1000!")
        print("John is searching for a safer escape route using BFS!")

        # Create a BFS queue
        queue = [[(self.row, self.column)]]

        visited = [(self.row, self.column)]

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        best_path = None
        best_score = (enemy_distance, 0)

        # Search all reachable empty positions
        while queue:

            path = queue.pop(0)

            current_row, current_column = path[-1]

            # Calculate distance from T-1000
            distance_from_enemy = (
                abs(current_row - enemy_row)
                + abs(current_column - enemy_column)
            )

            # Calculate distance from T-800
            distance_from_guardian = (
                abs(current_row - guardian_row)
                + abs(current_column - guardian_column)
            )

            # Prefer safety from T-1000
            # and closeness to T-800
            score = (
                distance_from_enemy,
                -distance_from_guardian
            )

            if score > best_score:
                best_score = score
                best_path = path

            # Explore neighbouring cells
            for row_change, column_change in directions:

                new_row = current_row + row_change
                new_column = current_column + column_change

                # Check grid boundaries
                if not (0 < new_row < grid_size - 1
                        and 0 < new_column < grid_size - 1):
                    continue

                # Avoid obstacles and occupied cells
                if grid[new_row][new_column] != ".":
                    continue

                # Avoid revisiting positions
                if (new_row, new_column) in visited:
                    continue

                visited.append((new_row, new_column))

                new_path = path + [(new_row, new_column)]

                queue.append(new_path)

        # Move one step along the safest path
        if best_path is not None and len(best_path) > 1:

            grid[self.row][self.column] = "."

            self.row, self.column = best_path[1]

            grid[self.row][self.column] = "J"

            print("John used BFS to find a safer escape route!")
            print("John moved away from the T-1000!")

        else:
            print("John could not find a safer escape route.")

    def take_damage(self, damage_amount):
        self.health -= damage_amount


# =====================================
# BREADTH-FIRST SEARCH (BFS)
# =====================================

def find_path_bfs(grid, start_row, start_column,
                  target_row, target_column, grid_size):

    queue = [[(start_row, start_column)]]

    visited = [(start_row, start_column)]

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:

        path = queue.pop(0)

        current_row, current_column = path[-1]

        if (current_row, current_column) == (target_row, target_column):
            return path

        for row_change, column_change in directions:

            new_row = current_row + row_change
            new_column = current_column + column_change

            if not (0 < new_row < grid_size - 1
                    and 0 < new_column < grid_size - 1):
                continue

            if grid[new_row][new_column] != ".":
                if (new_row, new_column) != (target_row, target_column):
                    continue

            if (new_row, new_column) not in visited:

                visited.append((new_row, new_column))

                new_path = path + [(new_row, new_column)]

                queue.append(new_path)

    return None


# =====================================
# T-800 GUARDIAN CLASS
# =====================================

class T800Guardian:

    def __init__(self, row, column):
        self.row = row
        self.column = column

    def move(self, grid, target_row, target_column,
             enemy_row, enemy_column, grid_size):

        enemy_distance = (
            abs(enemy_row - target_row)
            + abs(enemy_column - target_column)
        )

        # INTERCEPTION MODE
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

                grid[self.row][self.column] = "."

                self.row = new_row
                self.column = new_column

                grid[self.row][self.column] = "G"

                print("T-800 used BFS to intercept the T-1000!")

        # PROTECTION MODE
        else:

            print("T-800 is in PROTECTION MODE!")

            distance = (
                abs(self.row - target_row)
                + abs(self.column - target_column)
            )

            if distance <= 2:
                print("T-800 is protecting John!")

            else:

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

                    grid[self.row][self.column] = "."

                    self.row = new_row
                    self.column = new_column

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

        path = find_path_bfs(
            grid,
            self.row,
            self.column,
            target_row,
            target_column,
            grid_size
        )

        if path is None:
            print("T-1000 could not find a path to John!")

        elif len(path) == 2:
            print("T-1000 is next to John and is ready to attack!")

        elif len(path) > 2:

            new_row, new_column = path[1]

            grid[self.row][self.column] = "."

            self.row = new_row
            self.column = new_column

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


# Boundary walls

for i in range(grid_size):
    grid[0][i] = "#"
    grid[19][i] = "#"
    grid[i][0] = "#"
    grid[i][19] = "#"


# Internal obstacles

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
print("Stage 13: Improved Autonomous John Connor AI")
print("The simulation will run for 10 turns.")

completed_turns = 0

for turn in range(1, 11):

    print("\n========================")
    print("TURN", turn)
    print("========================")

    # JOHN CONNOR AUTONOMOUS MOVEMENT

    print("\nJOHN CONNOR AUTONOMOUS MOVEMENT")

    print("Current position:", john.row, john.column)

    john.autonomous_move(
        grid,
        enemy.row,
        enemy.column,
        guardian.row,
        guardian.column,
        grid_size
    )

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


# =====================================
# TESTING BFS OBSTACLE AVOIDANCE
# =====================================

print("\nTESTING BFS OBSTACLE AVOIDANCE")

test_grid = []

for row in range(grid_size):
    test_grid.append(["." for column in range(grid_size)])

# Boundary walls

for i in range(grid_size):
    test_grid[0][i] = "#"
    test_grid[19][i] = "#"
    test_grid[i][0] = "#"
    test_grid[i][19] = "#"

# Add obstacles

for row, column in obstacles:
    test_grid[row][column] = "#"

# Find path around obstacle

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
