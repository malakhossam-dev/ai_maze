import heapq

def heuristic(cell, goal):
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

def greedy_maze(maze, start, goal):
    frontier = [(heuristic(start, goal), start, [start])]
    visited = set()

    while frontier:
        _, cell, path = heapq.heappop(frontier)

        if cell == goal:
            cost = len(path) - 1
            return path, cost

        if cell in visited:
            continue
        visited.add(cell)

        row, col = cell
        for r, c in [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]:
            inside = 0 <= r < len(maze) and 0 <= c < len(maze[0])

            if inside and maze[r][c] == 0 and (r, c) not in visited:
                heapq.heappush(
                    frontier,
                    (heuristic((r, c), goal), (r, c), path + [(r, c)]),
                )

    return None, None
    
