import heapq


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def greedy(start, goal, walls, rows, cols):

    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    visited = set()

    while open_set:

        current = heapq.heappop(open_set)[1]

        if current == goal:

            final_path = []

            while current != start:
                final_path.append(current)
                current = came_from[current]

            final_path.reverse()

            return final_path

        visited.add(current)

        row, col = current

        neighbors = [
            (row - 1, col),
            (row + 1, col),
            (row, col - 1),
            (row, col + 1)
        ]

        for neighbor in neighbors:

            r, c = neighbor

            if r < 0 or r >= rows or c < 0 or c >= cols:
                continue

            if neighbor in walls:
                continue

            if neighbor in visited:
                continue

            h = heuristic(neighbor, goal)

            heapq.heappush(open_set, (h, neighbor))

            if neighbor not in came_from:
                came_from[neighbor] = current

    return []