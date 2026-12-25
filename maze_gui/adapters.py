

import time

from .algorithms import a_star, bfs, dfs, greedy, ucs


def run_bfs(walls, start, goal):
    return bfs.bfs(walls, start, goal), None


def run_dfs(walls, start, goal):
    return dfs.dfs(walls, start, goal), None


def run_ucs(walls, start, goal):
    path, cost = ucs.ucs(walls, start, goal)
    if path is None:
        return None, None
    return path, cost


def run_greedy(walls, start, goal):
    return greedy.greedy_maze(walls, start, goal)


def run_astar(walls, start, goal):
    return a_star.a_star_search(walls, start, goal), None


ALGORITHMS = [
    ("BFS", run_bfs),
    ("DFS", run_dfs),
    ("UCS", run_ucs),
    ("Greedy", run_greedy),
    ("A*", run_astar),
]


class Result:
    

    def __init__(self, name, path, cost, seconds):
        self.name = name
        self.path = path
        self.cost = cost
        self.seconds = seconds

    @property
    def steps(self):
        
        if self.path is None:
            return None
        return len(self.path) - 1


def run_algorithm(name, function, walls, start, goal):
    
    started = time.perf_counter()
    path, cost = function(walls, start, goal)
    seconds = time.perf_counter() - started
    return Result(name, path, cost, seconds)
