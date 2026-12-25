

import json
import random

OPEN = 0
WALL = 1


class Maze:
    

    def __init__(self, rows=17, cols=27):
        self.rows = rows
        self.cols = cols
        self.walls = [[OPEN] * cols for _ in range(rows)]
        self.start = (1, 1)
        self.goal = (rows - 2, cols - 2)

    def inside(self, cell):
        row, col = cell
        return 0 <= row < self.rows and 0 <= col < self.cols

    def is_wall(self, cell):
        row, col = cell
        return self.walls[row][col] == WALL

    def set_wall(self, cell, wall):
        
        if not self.inside(cell) or cell == self.start or cell == self.goal:
            return False
        row, col = cell
        self.walls[row][col] = WALL if wall else OPEN
        return True

    def set_start(self, cell):
        if not self.inside(cell) or cell == self.goal:
            return False
        self.start = cell
        self.walls[cell[0]][cell[1]] = OPEN
        return True

    def set_goal(self, cell):
        if not self.inside(cell) or cell == self.start:
            return False
        self.goal = cell
        self.walls[cell[0]][cell[1]] = OPEN
        return True

    def clear(self):
        
        self.walls = [[OPEN] * self.cols for _ in range(self.rows)]

    def random_maze(self):
        
        rows = self.rows if self.rows % 2 == 1 else self.rows - 1
        cols = self.cols if self.cols % 2 == 1 else self.cols - 1
        self.rows, self.cols = rows, cols
        self.walls = [[WALL] * cols for _ in range(rows)]

        self.walls[1][1] = OPEN
        stack = [(1, 1)]
        while stack:
            row, col = stack[-1]
            neighbours = []
            for drow, dcol in ((-2, 0), (2, 0), (0, -2), (0, 2)):
                next_row, next_col = row + drow, col + dcol
                if 0 < next_row < rows - 1 and 0 < next_col < cols - 1:
                    if self.walls[next_row][next_col] == WALL:
                        neighbours.append((next_row, next_col))
            if not neighbours:
                stack.pop()
                continue
            next_row, next_col = random.choice(neighbours)
            self.walls[(row + next_row) // 2][(col + next_col) // 2] = OPEN
            self.walls[next_row][next_col] = OPEN
            stack.append((next_row, next_col))

        inner = [
            (row, col)
            for row in range(1, rows - 1)
            for col in range(1, cols - 1)
            if self.walls[row][col] == WALL
        ]
        random.shuffle(inner)
        for row, col in inner[: len(inner) // 8]:
            self.walls[row][col] = OPEN

        self.start = (1, 1)
        self.goal = (rows - 2, cols - 2)
        self.walls[self.start[0]][self.start[1]] = OPEN
        self.walls[self.goal[0]][self.goal[1]] = OPEN

    def save(self, path):
        data = {
            "rows": self.rows,
            "cols": self.cols,
            "walls": self.walls,
            "start": list(self.start),
            "goal": list(self.goal),
        }
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)

    @staticmethod
    def load(path):
        
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
            maze = Maze(data["rows"], data["cols"])
            maze.walls = [list(row) for row in data["walls"]]
            maze.start = tuple(data["start"])
            maze.goal = tuple(data["goal"])
        except (OSError, ValueError, KeyError, TypeError) as error:
            raise ValueError("This file is not a maze: %s" % error)
        if len(maze.walls) != maze.rows or len(maze.walls[0]) != maze.cols:
            raise ValueError("The walls do not match the maze size.")
        return maze
