
# =====================================
# TERMINATOR AI SIMULATION
# Stage 1: Creating the environment
# =====================================

# Create a map with 20 rows and 20 columns
grid_size = 20

# Fill the map with empty spaces
grid = []

for row in range(grid_size):
    grid.append(["." for column in range(grid_size)])

# Create walls around the map
for i in range(grid_size):
    grid[0][i] = "#"
    grid[19][i] = "#"
    grid[i][0] = "#"
    grid[i][19] = "#"

# Add obstacles inside the map
obstacles = [
    (5, 5), (5, 6), (5, 7),
    (6, 5), (7, 5),
    (10, 10), (10, 11), (10, 12),
    (11, 10), (12, 10),
    (14, 4), (14, 5), (14, 6)
]

for row, column in obstacles:
    grid[row][column] = "#"

# Place the three characters
grid[2][2] = "J"       # John Connor
grid[2][3] = "G"       # T-800 Guardian
grid[17][17] = "E"     # T-1000 Enemy


# =====================================
# STAGE 2: FOUR-DIRECTION MOVEMENT
# =====================================

# Store John's starting position
john_row = 2
john_column = 2

print("\nJOHN CONNOR MOVEMENT")
print("Starting position:", john_row, john_column)

# Ask the user which direction John should move
print("\nChoose a direction:")
print("W = Up")
print("S = Down")
print("A = Left")
print("D = Right")

direction = input("Enter your choice: ").lower()

# Work out John's new position
new_row = john_row
new_column = john_column

if direction == "w":
    new_row -= 1

elif direction == "s":
    new_row += 1

elif direction == "a":
    new_column -= 1

elif direction == "d":
    new_column += 1

else:
    print("Invalid direction!")

# Check whether the movement is valid
if direction in ["w", "s", "a", "d"]:

    # Check that John stays inside the boundary walls
    if 0 < new_row < grid_size - 1 and 0 < new_column < grid_size - 1:

        # Check that the destination is empty
        if grid[new_row][new_column] == ".":

            # Remove John from his old position
            grid[john_row][john_column] = "."

            # Move John to the new position
            grid[new_row][new_column] = "J"

            # Update John's coordinates
            john_row = new_row
            john_column = new_column

            print("John successfully moved!")

        else:
            print("Movement blocked! There is an obstacle or another character.")

    else:
        print("John cannot move outside the map.")

print("John's final position:", john_row, john_column)


# =====================================
# DISPLAY THE UPDATED SIMULATION MAP
# =====================================

print("\nUPDATED SIMULATION MAP")

for row in grid:
    print(" ".join(row))


# =====================================
# MAP INFORMATION
# =====================================

print("\nMAP INFORMATION")
print("Grid size:", grid_size, "x", grid_size)
print("Total cells:", grid_size * grid_size)
print("John Connor: J")
print("T-800 Guardian: G")
print("T-1000 Enemy: E")
print("Obstacles: #")
print("Empty spaces: .")

# =====================================
# STAGE 3: T-800 GUARDIAN AUTOMATIC MOVEMENT
# =====================================

print("\nT-800 GUARDIAN MOVEMENT")

# Store the Guardian's current position
guardian_row = 2
guardian_column = 3

# Calculate the distance between the Guardian and John
current_distance = (
    abs(guardian_row - john_row)
    + abs(guardian_column - john_column)
)

# Possible movements: Up, Down, Left, Right
guardian_moves = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

# Check possible movements
for row_change, column_change in guardian_moves:

    new_guardian_row = guardian_row + row_change
    new_guardian_column = guardian_column + column_change

    # Check that the new position is inside the map
    if (0 < new_guardian_row < grid_size - 1
            and 0 < new_guardian_column < grid_size - 1):

        # Check that the destination is empty
        if grid[new_guardian_row][new_guardian_column] == ".":

            # Calculate the new distance from John
            new_distance = (
                abs(new_guardian_row - john_row)
                + abs(new_guardian_column - john_column)
            )

            # Move only if the distance becomes smaller
            if new_distance < current_distance:

                grid[guardian_row][guardian_column] = "."

                guardian_row = new_guardian_row
                guardian_column = new_guardian_column

                grid[guardian_row][guardian_column] = "G"

                print("T-800 moved closer to John Connor!")
                break

else:
    print("T-800 could not find a suitable move.")

print("T-800 final position:", guardian_row, guardian_column)

# Display the map after both movements
print("\nFINAL SIMULATION MAP")

for row in grid:
    print(" ".join(row))

# =====================================
# STAGE 4: T-1000 ENEMY AUTOMATIC MOVEMENT
# =====================================

print("\nT-1000 ENEMY MOVEMENT")

# Store the T-1000's starting position
enemy_row = 17
enemy_column = 17

# Calculate the current distance between T-1000 and John
current_enemy_distance = (
    abs(enemy_row - john_row)
    + abs(enemy_column - john_column)
)

# Possible movements: Up, Down, Left, Right
enemy_moves = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

# Check possible movements
best_distance = current_enemy_distance
best_row = enemy_row
best_column = enemy_column

for row_change, column_change in enemy_moves:

    new_enemy_row = enemy_row + row_change
    new_enemy_column = enemy_column + column_change

    # Check that the new position is inside the map
    if (0 < new_enemy_row < grid_size - 1
            and 0 < new_enemy_column < grid_size - 1):

        # Check that the destination is empty
        if grid[new_enemy_row][new_enemy_column] == ".":

            # Calculate the new distance from John
            new_distance = (
                abs(new_enemy_row - john_row)
                + abs(new_enemy_column - john_column)
            )

            # Remember the best movement
            if new_distance < best_distance:
                best_distance = new_distance
                best_row = new_enemy_row
                best_column = new_enemy_column

# Move the T-1000 if a better position was found
if best_distance < current_enemy_distance:

    grid[enemy_row][enemy_column] = "."

    enemy_row = best_row
    enemy_column = best_column

    grid[enemy_row][enemy_column] = "E"

    print("T-1000 moved closer to John Connor!")

else:
    print("T-1000 could not find a suitable move.")

print("T-1000 final position:", enemy_row, enemy_column)

# Display the final map
print("\nSIMULATION MAP AFTER T-1000 MOVEMENT")

for row in grid:
    print(" ".join(row))
