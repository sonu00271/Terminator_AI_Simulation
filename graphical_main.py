
import tkinter as tk

# =====================================
# TERMINATOR AI SIMULATION
# GRAPHICAL VERSION - STAGE 13
# =====================================

GRID_SIZE = 20
CELL_SIZE = 30
DAMAGE_AMOUNT = 20
MAX_TURNS = 10

OBSTACLES = [
    (5, 5), (5, 6), (5, 7),
    (6, 5), (7, 5),
    (10, 10), (10, 11), (10, 12),
    (11, 10), (12, 10),
    (14, 4), (14, 5), (14, 6)
]


# =====================================
# BREADTH-FIRST SEARCH
# =====================================

def find_path_bfs(grid, start, target):

    queue = [[start]]
    visited = [start]

    directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    while queue:

        path = queue.pop(0)
        row, column = path[-1]

        if (row, column) == target:
            return path

        for dr, dc in directions:

            new_row = row + dr
            new_column = column + dc

            if not (0 < new_row < GRID_SIZE - 1
                    and 0 < new_column < GRID_SIZE - 1):
                continue

            position = (new_row, new_column)

            if grid[new_row][new_column] != ".":
                if position != target:
                    continue

            if position not in visited:

                visited.append(position)
                queue.append(path + [position])

    return None


# =====================================
# JOHN CONNOR
# =====================================

class JohnConnor:

    def __init__(self, row, column, health):

        self.row = row
        self.column = column
        self.health = health

    def autonomous_move(self, grid, enemy, guardian):

        enemy_distance = (
            abs(self.row - enemy.row)
            + abs(self.column - enemy.column)
        )

        if enemy_distance > 6:
            return

        queue = [[(self.row, self.column)]]
        visited = [(self.row, self.column)]

        directions = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]

        best_path = None
        best_score = (enemy_distance, 0)

        while queue:

            path = queue.pop(0)
            row, column = path[-1]

            distance_enemy = (
                abs(row - enemy.row)
                + abs(column - enemy.column)
            )

            distance_guardian = (
                abs(row - guardian.row)
                + abs(column - guardian.column)
            )

            score = (
                distance_enemy,
                -distance_guardian
            )

            if score > best_score:
                best_score = score
                best_path = path

            for dr, dc in directions:

                new_row = row + dr
                new_column = column + dc

                if not (0 < new_row < GRID_SIZE - 1
                        and 0 < new_column < GRID_SIZE - 1):
                    continue

                position = (new_row, new_column)

                if grid[new_row][new_column] != ".":
                    continue

                if position in visited:
                    continue

                visited.append(position)
                queue.append(path + [position])

        if best_path is not None and len(best_path) > 1:

            grid[self.row][self.column] = "."

            self.row, self.column = best_path[1]

            grid[self.row][self.column] = "J"

    def take_damage(self, amount):

        self.health -= amount


# =====================================
# T-800 GUARDIAN
# =====================================

class T800Guardian:

    def __init__(self, row, column):

        self.row = row
        self.column = column
        self.mode = "PROTECTION"

    def move(self, grid, john, enemy):

        distance = (
            abs(enemy.row - john.row)
            + abs(enemy.column - john.column)
        )

        if distance <= 6:

            self.mode = "INTERCEPTION"

            path = find_path_bfs(
                grid,
                (self.row, self.column),
                (enemy.row, enemy.column)
            )

        else:

            self.mode = "PROTECTION"

            guardian_distance = (
                abs(self.row - john.row)
                + abs(self.column - john.column)
            )

            if guardian_distance <= 2:
                return

            path = find_path_bfs(
                grid,
                (self.row, self.column),
                (john.row, john.column)
            )

        if path is not None and len(path) > 2:

            grid[self.row][self.column] = "."

            self.row, self.column = path[1]

            grid[self.row][self.column] = "G"


# =====================================
# T-1000 ENEMY
# =====================================

class T1000Enemy:

    def __init__(self, row, column):

        self.row = row
        self.column = column

    def move(self, grid, john):

        path = find_path_bfs(
            grid,
            (self.row, self.column),
            (john.row, john.column)
        )

        if path is not None and len(path) > 2:

            grid[self.row][self.column] = "."

            self.row, self.column = path[1]

            grid[self.row][self.column] = "E"


# =====================================
# GRAPHICAL SIMULATION
# =====================================

class TerminatorSimulation:

    def __init__(self, root):

        self.root = root

        self.root.title("Terminator AI Simulation - Stage 13")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=GRID_SIZE * CELL_SIZE,
            height=GRID_SIZE * CELL_SIZE,
            bg="white"
        )

        self.canvas.grid(
            row=0,
            column=0,
            rowspan=10,
            padx=15,
            pady=15
        )

        self.info = tk.Frame(root, padx=15, pady=15)
        self.info.grid(row=0, column=1, sticky="n")

        tk.Label(
            self.info,
            text="TERMINATOR AI",
            font=("Arial", 17, "bold")
        ).pack(pady=10)

        self.turn_label = tk.Label(
            self.info,
            text="Turn: 0 / 10",
            font=("Arial", 12)
        )
        self.turn_label.pack(pady=5)

        self.health_label = tk.Label(
            self.info,
            text="John's Health: 100",
            font=("Arial", 12, "bold"),
            fg="green"
        )
        self.health_label.pack(pady=5)

        self.mode_label = tk.Label(
            self.info,
            text="T-800 Mode: PROTECTION",
            font=("Arial", 10)
        )
        self.mode_label.pack(pady=5)

        self.status_label = tk.Label(
            self.info,
            text="Simulation ready",
            font=("Arial", 10),
            wraplength=190
        )
        self.status_label.pack(pady=15)

        tk.Button(
            self.info,
            text="NEXT TURN",
            width=18,
            command=self.next_turn
        ).pack(pady=6)

        tk.Button(
            self.info,
            text="AUTO RUN",
            width=18,
            command=self.auto_run
        ).pack(pady=6)

        tk.Button(
            self.info,
            text="RESET",
            width=18,
            command=self.reset
        ).pack(pady=6)

        # Legend

        tk.Label(
            self.info,
            text="CHARACTER LEGEND",
            font=("Arial", 11, "bold")
        ).pack(pady=(20, 5))

        legend = [
            ("J - John Connor", "#3498db"),
            ("G - T-800 Guardian", "#2ecc71"),
            ("E - T-1000 Enemy", "#e74c3c"),
            ("# - Obstacle / Wall", "#555555")
        ]

        for name, colour in legend:

            tk.Label(
                self.info,
                text=name,
                fg=colour,
                font=("Arial", 10)
            ).pack(anchor="w", pady=2)

        self.reset()

    # =================================
    # CREATE GRID
    # =================================

    def reset(self):

        self.grid = [
            ["." for _ in range(GRID_SIZE)]
            for _ in range(GRID_SIZE)
        ]

        for i in range(GRID_SIZE):

            self.grid[0][i] = "#"
            self.grid[19][i] = "#"
            self.grid[i][0] = "#"
            self.grid[i][19] = "#"

        for row, column in OBSTACLES:
            self.grid[row][column] = "#"

        self.john = JohnConnor(2, 2, 100)
        self.guardian = T800Guardian(2, 3)
        self.enemy = T1000Enemy(17, 17)

        self.grid[2][2] = "J"
        self.grid[2][3] = "G"
        self.grid[17][17] = "E"

        self.turn = 0
        self.finished = False
        self.running = False

        self.status_label.config(text="Simulation ready")

        self.draw_grid()
        self.update_information()

    # =================================
    # DRAW GRID
    # =================================

    def draw_grid(self):

        self.canvas.delete("all")

        colours = {
            ".": "white",
            "#": "#555555",
            "J": "#3498db",
            "G": "#2ecc71",
            "E": "#e74c3c"
        }

        for row in range(GRID_SIZE):

            for column in range(GRID_SIZE):

                x1 = column * CELL_SIZE
                y1 = row * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                symbol = self.grid[row][column]

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=colours[symbol],
                    outline="#bbbbbb"
                )

                if symbol in ["J", "G", "E"]:

                    self.canvas.create_text(
                        x1 + CELL_SIZE / 2,
                        y1 + CELL_SIZE / 2,
                        text=symbol,
                        fill="white",
                        font=("Arial", 13, "bold")
                    )

    # =================================
    # UPDATE INFORMATION
    # =================================

    def update_information(self):

        self.turn_label.config(
            text=f"Turn: {self.turn} / {MAX_TURNS}"
        )

        self.health_label.config(
            text=f"John's Health: {self.john.health}",
            fg="green" if self.john.health > 40 else "red"
        )

        self.mode_label.config(
            text=f"T-800 Mode: {self.guardian.mode}"
        )

    # =================================
    # NEXT SIMULATION TURN
    # =================================

    def next_turn(self):

        if self.finished:
            return

        if self.turn >= MAX_TURNS:
            self.finish_simulation()
            return

        self.turn += 1

        # John moves first

        self.john.autonomous_move(
            self.grid,
            self.enemy,
            self.guardian
        )

        # T-800 moves second

        self.guardian.move(
            self.grid,
            self.john,
            self.enemy
        )

        # T-1000 moves third

        self.enemy.move(
            self.grid,
            self.john
        )

        # Check damage

        distance = (
            abs(self.enemy.row - self.john.row)
            + abs(self.enemy.column - self.john.column)
        )

        message = "Agents updated their positions."

        if distance == 1:

            self.john.take_damage(DAMAGE_AMOUNT)

            message = "WARNING! T-1000 attacked John!"

        self.draw_grid()
        self.update_information()

        self.status_label.config(text=message)

        if self.john.health <= 0:

            self.finish_simulation()

        elif self.turn >= MAX_TURNS:

            self.finish_simulation()

    # =================================
    # AUTOMATIC RUN
    # =================================

    def auto_run(self):

        if self.finished or self.running:
            return

        self.running = True
        self.run_automatically()

    def run_automatically(self):

        if self.finished:

            self.running = False
            return

        self.next_turn()

        if not self.finished:

            self.root.after(600, self.run_automatically)

        else:

            self.running = False

    # =================================
    # END SIMULATION
    # =================================

    def finish_simulation(self):

        self.finished = True
        self.running = False

        if self.john.health <= 0:

            result = "John Connor has been defeated!"

        else:

            result = "Simulation completed successfully!"

        self.status_label.config(
            text=(
                result
                + f"\nFinal health: {self.john.health}"
                + f"\nTurns: {self.turn}"
            )
        )


# =====================================
# START GRAPHICAL PROGRAM
# =====================================

root = tk.Tk()

simulation = TerminatorSimulation(root)

root.mainloop()
