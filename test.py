import tkinter as tk
import customtkinter as ctk
import random
import time

from astar import astar
from greedy import greedy

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Autonomous Maze Solver")
app.geometry("1400x850")

# =========================
# TITLE
# =========================

title = ctk.CTkLabel(
    app,
    text="AUTONOMOUS MAZE SOLVER",
    font=("Segoe UI", 34, "bold")
)
title.pack(pady=15)

# =========================
# MAIN LAYOUT
# =========================

main_frame = ctk.CTkFrame(app)
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

# =========================
# LEFT SIDE - MAZE AREA
# =========================

maze_frame = ctk.CTkFrame(main_frame)
maze_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

canvas = tk.Canvas(
    maze_frame,
    width=600,
    height=600,
    bg="white",
    highlightthickness=0
)
canvas.pack(padx=30, pady=30)

# =========================
# MAZE DATA
# =========================

ROWS = 20
COLS = 20
CELL_SIZE = 30

start = (1, 1)
goal = (15, 15)

walls = set()
path = []

WALL_COLOR = "#5C4033"

# =========================
# GRID FUNCTIONS
# =========================

def draw_grid():

    canvas.delete("all")

    for row in range(ROWS):
        for col in range(COLS):

            x1 = col * CELL_SIZE
            y1 = row * CELL_SIZE

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            color = "white"

            if (row, col) == start:
                color = "#00C853"

            elif (row, col) == goal:
                color = "#FF1744"

            elif (row, col) in walls:
                color = WALL_COLOR

            elif (row, col) in path:
                color = "#2196F3"

            canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill=color,
                outline="#B0B0B0"
            )


def left_click(event):

    col = event.x // CELL_SIZE
    row = event.y // CELL_SIZE

    if row < ROWS and col < COLS:

        if (row, col) != start and (row, col) != goal:
            walls.add((row, col))

    draw_grid()


def right_click(event):

    col = event.x // CELL_SIZE
    row = event.y // CELL_SIZE

    if (row, col) in walls:
        walls.remove((row, col))

    draw_grid()


def clear_maze():

    walls.clear()
    path.clear()

    path_label.configure(
        text="Path Length: 0"
    )

    time_label.configure(
        text="Time: 0 ms"
    )

    status_label.configure(
        text="Maze Cleared",
        text_color="orange"
    )

    draw_grid()


def solve_maze():

    global path

    selected_algorithm = algorithm_menu.get()

    start_time = time.perf_counter()

    if selected_algorithm == "A*":

        path = astar(
            start,
            goal,
            walls,
            ROWS,
            COLS
        )

    else:

        path = greedy(
            start,
            goal,
            walls,
            ROWS,
            COLS
        )

    end_time = time.perf_counter()

    execution_time = (end_time - start_time) * 1000

    path_label.configure(
        text=f"Path Length: {len(path)}"
    )

    time_label.configure(
        text=f"Time: {execution_time:.3f} ms"
    )

    if len(path) > 0:

        status_label.configure(
            text="Path Found",
            text_color="lightgreen"
        )

    else:

        status_label.configure(
            text="No Path Found",
            text_color="red"
        )

    draw_grid()


def generate_maze():

    walls.clear()
    path.clear()

    for row in range(ROWS):
        for col in range(COLS):

            if (row, col) == start:
                continue

            if (row, col) == goal:
                continue

            if random.random() < 0.25:
                walls.add((row, col))

    path_label.configure(
        text="Path Length: 0"
    )

    time_label.configure(
        text="Time: 0 ms"
    )

    status_label.configure(
        text="Maze Generated",
        text_color="cyan"
    )

    draw_grid()


canvas.bind("<Button-1>", left_click)
canvas.bind("<Button-3>", right_click)

draw_grid()

# =========================
# RIGHT SIDE - CONTROL PANEL
# =========================

control_frame = ctk.CTkFrame(main_frame, width=320)
control_frame.pack(side="right", fill="y", padx=10, pady=10)

# Algorithm

algorithm_label = ctk.CTkLabel(
    control_frame,
    text="Algorithm",
    font=("Segoe UI", 18, "bold")
)
algorithm_label.pack(pady=(20, 5))

algorithm_menu = ctk.CTkOptionMenu(
    control_frame,
    values=["A*", "Greedy"]
)
algorithm_menu.pack(pady=5)

# Buttons

solve_button = ctk.CTkButton(
    control_frame,
    text="Solve",
    command=solve_maze
)
solve_button.pack(pady=10)

generate_button = ctk.CTkButton(
    control_frame,
    text="Generate Maze",
    command=generate_maze
)
generate_button.pack(pady=10)

clear_button = ctk.CTkButton(
    control_frame,
    text="Clear Maze",
    command=clear_maze
)
clear_button.pack(pady=10)

# Statistics

stats_title = ctk.CTkLabel(
    control_frame,
    text="Statistics",
    font=("Segoe UI", 18, "bold")
)
stats_title.pack(pady=(35, 10))

path_label = ctk.CTkLabel(
    control_frame,
    text="Path Length: 0"
)
path_label.pack(pady=5)

time_label = ctk.CTkLabel(
    control_frame,
    text="Time: 0 ms"
)
time_label.pack(pady=5)

# Status

status_title = ctk.CTkLabel(
    control_frame,
    text="Status",
    font=("Segoe UI", 18, "bold")
)
status_title.pack(pady=(30, 10))

status_label = ctk.CTkLabel(
    control_frame,
    text="Ready",
    text_color="lightgreen"
)
status_label.pack()
app.mainloop()