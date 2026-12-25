
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from maze_gui.adapters import ALGORITHMS, run_algorithm  
from maze_gui.maze import Maze  

problems = []


def check_path(path, walls, start, goal):
    
    found = []
    if path[0] != start:
        found.append("does not start at the start")
    if path[-1] != goal:
        found.append("does not end at the goal")
    for row, col in path:
        if walls[row][col] == 1:
            found.append("goes through a wall at %s" % ((row, col),))
            break
    for first, second in zip(path, path[1:]):
        if abs(first[0] - second[0]) + abs(first[1] - second[1]) != 1:
            found.append("jumps from %s to %s" % (first, second))
            break
    return found


def open_maze():
    return Maze(11, 11)


def walled_maze():
    
    maze = Maze(11, 11)
    for row in range(11):
        if row != 5:
            maze.walls[row][5] = 1
    return maze


def blocked_maze():
    
    maze = Maze(11, 11)
    for cell in ((0, 1), (2, 1), (1, 0), (1, 2)):
        maze.walls[cell[0]][cell[1]] = 1
    return maze


def main():
    for name, maze in (("open", open_maze()), ("walled", walled_maze()), ("blocked", blocked_maze())):
        print("\n%s maze %dx%d" % (name, maze.rows, maze.cols))
        for algorithm, function in ALGORITHMS:
            result = run_algorithm(algorithm, function, maze.walls, maze.start, maze.goal)
            if result.path is None:
                print("  %-7s no path      %6.2f ms" % (algorithm, result.seconds * 1000))
                continue
            print(
                "  %-7s %2d steps   cost %-4s %6.2f ms"
                % (
                    algorithm,
                    result.steps,
                    "-" if result.cost is None else "%g" % result.cost,
                    result.seconds * 1000,
                )
            )
            for problem in check_path(result.path, maze.walls, maze.start, maze.goal):
                problems.append("%s on the %s maze %s" % (algorithm, name, problem))

    print("")
    if problems:
        for problem in problems:
            print("FAIL: " + problem)
        return 1
    print("All paths are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
