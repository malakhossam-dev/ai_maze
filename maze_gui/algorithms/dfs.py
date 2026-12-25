class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0

def dfs(maze, start, goal):
    rows, cols = len(maze), len(maze[0])
    stack = Stack()
    stack.push(start)
    parent = {start: None}
    visited = set()

    while not stack.is_empty():
        current = stack.pop()

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1]

        if current in visited:
            continue
        visited.add(current)

        r, c = current
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and maze[nr][nc] == 0
                    and (nr, nc) not in visited):
                parent[(nr, nc)] = current
                stack.push((nr, nc))

    return None

