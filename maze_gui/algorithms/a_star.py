import heapq


def heuristic(a, b):
    
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def a_star_search(maze, start, goal):
    
    rows, cols = len(maze), len(maze[0])

    open_set = []
    heapq.heappush(open_set, (heuristic(start, goal), 0, start))

    came_from = {}
    g_score = {start: 0}
    visited = set()
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while open_set:
        _, current_g, current = heapq.heappop(open_set)

        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path

    
        for dr, dc in directions:
            neighbor = (current[0] + dr, current[1] + dc)
            r, c = neighbor

        
            if 0 <= r < rows and 0 <= c < cols and maze[r][c] == 0:
                tentative_g = current_g + 1

                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score = tentative_g + heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_score, tentative_g, neighbor))

    return None


def main():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print(f"Enter the maze ({rows} rows, {cols} numbers per row, 0 = path, 1 = wall):")
    maze = []
    for r in range(rows):
        raw_input = input(f"Row {r}: ").strip()
        if " " in raw_input:
            row = list(map(int, raw_input.split()))
        else:
            row = [int(ch) for ch in raw_input]
        if len(row) != cols:
            print(f"Error: Expected {cols} numbers in row {r}.")
            return
        maze.append(row)

    def parse_coords(prompt):
        raw = input(prompt).strip()
        if " " in raw:
            return tuple(map(int, raw.split()))
        return tuple(int(ch) for ch in raw)

    start = parse_coords("Enter start position (row col): ")
    goal = parse_coords("Enter goal position (row col): ")
    start_r, start_c = start
    goal_r, goal_c = goal

    if not (0 <= start_r < rows and 0 <= start_c < cols) or maze[start_r][start_c] == 1:
        print("Error: Invalid start position (out of bounds or on a wall).")
        return
    if not (0 <= goal_r < rows and 0 <= goal_c < cols) or maze[goal_r][goal_c] == 1:
        print("Error: Invalid goal position (out of bounds or on a wall).")
        return

    path = a_star_search(maze, start, goal)

    if path:
        print("Path found! Total steps:", len(path) - 1)
        print("Path:", path)

        print("\nMaze with path:")
        path_set = set(path)
        for r in range(len(maze)):
            row_str = ""
            for c in range(len(maze[0])):
                if (r, c) == start:
                    row_str += "S "
                elif (r, c) == goal:
                    row_str += "G "
                elif (r, c) in path_set:
                    row_str += "* "
                elif maze[r][c] == 1:
                    row_str += "# "
                else:
                    row_str += ". "
            print(row_str)
    else:
        print("No path found to the goal.")


if __name__ == "__main__":
    main()
