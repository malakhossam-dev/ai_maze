import heapq


class PriorityQueue:
    def __init__(self):
        self.items = []

    def push(self, x, priority):
        heapq.heappush(self.items, (priority, x))

    def pop(self):
        return heapq.heappop(self.items)  

    def is_empty(self):
        return len(self.items) == 0


def ucs(maze, start, goal):
    rows, cols = len(maze), len(maze[0])
    queue = PriorityQueue()
    queue.push(start, 0)
    parent = {start: None}
    cost = {start: 0}
    visited = set()

    while not queue.is_empty():
        current_cost, current = queue.pop()

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1], current_cost

        if current in visited:
            continue
        visited.add(current)

        r, c = current
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and maze[nr][nc] == 0
                    and (nr, nc) not in visited):
                new_cost = current_cost + 1  
                if (nr, nc) not in cost or new_cost < cost[(nr, nc)]:
                    cost[(nr, nc)] = new_cost
                    parent[(nr, nc)] = current
                    queue.push((nr, nc), new_cost)

    return None, float("inf")


if __name__ == "__main__":
    maze = [
        [0, 0, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 0, 0],
    ]
    path, total = ucs(maze, (0, 0), (2, 0))
    print("Path:", path)
    print("Cost:", total)
