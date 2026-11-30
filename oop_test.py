
# =====================================
# OOP PRACTICE - TERMINATOR AI SIMULATION
# =====================================

# JOHN CONNOR CLASS
class JohnConnor:
    def __init__(self, row, column, health):
        self.row = row
        self.column = column
        self.health = health

    def show_status(self):
        print("John Connor:", self.row, self.column, "Health:", self.health)


# T-800 GUARDIAN CLASS
class T800Guardian:
    def __init__(self, row, column):
        self.row = row
        self.column = column

    def show_status(self):
        print("T-800 Guardian:", self.row, self.column)

    def move_right(self):
        self.column += 1
        print("T-800 moved right!")


# T-1000 ENEMY CLASS
class T1000Enemy:
    def __init__(self, row, column):
        self.row = row
        self.column = column

    def show_status(self):
        print("T-1000 Enemy:", self.row, self.column)

    def move_left(self):
        self.column -= 1
        print("T-1000 moved left!")


# CREATE THREE OBJECTS
john = JohnConnor(5, 7, 80)
guardian = T800Guardian(2, 3)
enemy = T1000Enemy(17, 17)


# DISPLAY INITIAL STATUS
print("TERMINATOR AI SIMULATION")
print("========================")

john.show_status()
guardian.show_status()
enemy.show_status()

print()

# TEST MOVEMENT
guardian.move_right()
enemy.move_left()

# DISPLAY UPDATED POSITIONS
print()
print("UPDATED POSITIONS")
print("=================")

print("John Connor:", john.row, john.column)
print("T-800 Guardian:", guardian.row, guardian.column)
print("T-1000 Enemy:", enemy.row, enemy.column)
