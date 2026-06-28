import pygame

from constants import *
from astar import astar
from greedy import greedy

pygame.init()

font = pygame.font.SysFont("Arial", 24)
small_font = pygame.font.SysFont("Arial", 18)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Autonomous Maze Solver")

# Start and Goal
start = (1, 1)
goal = (18, 18)

# Maze Data
walls = set()
path = []

current_algorithm = "None"
path_length = 0

running = True

while running:

    for event in pygame.event.get():

        # Close Window
        if event.type == pygame.QUIT:
            running = False

        # Keyboard Controls
        if event.type == pygame.KEYDOWN:

            # A* Search
            if event.key == pygame.K_a:

                current_algorithm = "A*"

                path = astar(start, goal, walls)
                path_length = len(path)

                print("\nA* Search")

                if path_length > 0:
                    print("Path Found!")
                    print("Path Length:", path_length)
                else:
                    print("No Path Found!")

            # Greedy Search
            if event.key == pygame.K_g:

                current_algorithm = "Greedy"

                path = greedy(start, goal, walls)
                path_length = len(path)

                print("\nGreedy Search")

                if path_length > 0:
                    print("Path Found!")
                    print("Path Length:", path_length)
                else:
                    print("No Path Found!")

            # Clear Maze
            if event.key == pygame.K_c:

                walls.clear()
                path = []

                current_algorithm = "None"
                path_length = 0

                print("Maze Cleared")

        # Mouse Controls
        if event.type == pygame.MOUSEBUTTONDOWN:

            x, y = pygame.mouse.get_pos()

            col = x // CELL_SIZE
            row = y // CELL_SIZE

            if row < ROWS and col < COLS:

                # Left Click = Add Wall
                if event.button == 1:

                    if (row, col) != start and (row, col) != goal:
                        walls.add((row, col))

                # Right Click = Remove Wall
                elif event.button == 3:

                    walls.discard((row, col))

    # Background
    screen.fill(WHITE)

    # Draw Grid
    for row in range(ROWS):
        for col in range(COLS):

            rect = (
                col * CELL_SIZE,
                row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            if (row, col) == start:
                pygame.draw.rect(screen, GREEN, rect)

            elif (row, col) == goal:
                pygame.draw.rect(screen, RED, rect)

            elif (row, col) in walls:
                pygame.draw.rect(screen, BLACK, rect)

            elif (row, col) in path:
                pygame.draw.rect(screen, BLUE, rect)

            else:
                pygame.draw.rect(screen, WHITE, rect)

            pygame.draw.rect(screen, GRAY, rect, 1)

    # Right Panel
    pygame.draw.rect(screen, (230, 230, 230), (550, 0, 450, HEIGHT))

    # Title
    title = font.render("AUTONOMOUS MAZE SOLVER", True, BLACK)
    screen.blit(title, (570, 30))

    # Statistics
    algo_text = small_font.render(
        f"Algorithm: {current_algorithm}",
        True,
        BLACK
    )
    screen.blit(algo_text, (570, 100))

    path_text = small_font.render(
        f"Path Length: {path_length}",
        True,
        BLACK
    )
    screen.blit(path_text, (570, 140))

    wall_text = small_font.render(
        f"Walls: {len(walls)}",
        True,
        BLACK
    )
    screen.blit(wall_text, (570, 180))

    # Controls
    controls_title = small_font.render(
        "Controls",
        True,
        BLACK
    )
    screen.blit(controls_title, (570, 250))

    control1 = small_font.render(
        "A = A* Search",
        True,
        BLACK
    )

    control2 = small_font.render(
        "G = Greedy Search",
        True,
        BLACK
    )

    control3 = small_font.render(
        "C = Clear Maze",
        True,
        BLACK
    )

    screen.blit(control1, (570, 290))
    screen.blit(control2, (570, 330))
    screen.blit(control3, (570, 370))

    pygame.display.update()

pygame.quit()