# Maze solver

A small tkinter program for the AI course project. You draw a maze, pick one
of five search algorithms, and it draws the path it found.

Everything is the Python standard library. There is nothing to install.

## Run it

```
python main.py
```

Options:

```
python main.py --random                 start with a random maze
python main.py --maze mazes/example.json  open a saved maze
python main.py --rows 21 --cols 31      a bigger grid
```

On Windows, use `python` or `py` from python.org; tkinter comes with it.

## What you can do

- Click and drag to draw walls. Right-click and drag erases.
- Switch the mouse to **Set start** or **Set goal** and click a cell.
- **Clear** removes every wall. **Random maze** builds a new random maze that
  always has a path from start to goal.
- **Load...** and **Save...** read and write a maze as a JSON file.
- Pick an algorithm, press **Run**. The path is drawn cell by cell. The line
  under the buttons shows path length and time taken, plus cost for the
  algorithms that return one.
- **Reset** removes the drawn path.
- **Compare all** runs all five on the current maze and fills the table.

## Files

| File | What it holds |
| --- | --- |
| `main.py` | starts the program |
| `maze_gui/maze.py` | the `Maze` class: walls, start, goal, clear, random maze, save, load |
| `maze_gui/adapters.py` | one small adapter per algorithm, plus the list the GUI shows |
| `maze_gui/gui.py` | the tkinter window: drawing, mouse input, run, animation, compare |
| `maze_gui/algorithms/` | the five algorithm files, exactly as the team wrote them |
| `tests/check_algorithms.py` | runs all five and checks the paths, no GUI needed |
| `screenshots/` | pictures of the window: opened maze, drawing, random maze, goal moved, path being drawn, solved, compare table |

## The algorithm files

The five files in `maze_gui/algorithms/` are the teammates' own work. They are
imported as they are, not edited. They return different things, so each one has
a small adapter in `adapters.py` that turns the result into `(path, cost)`:

| File | Function | Returns |
| --- | --- | --- |
| `bfs.py` | `bfs` | a path, or `None` |
| `dfs.py` | `dfs` | a path, or `None` |
| `ucs.py` | `ucs` | `(path, cost)`, or `(None, inf)` when there is no path |
| `greedy.py` | `greedy_maze` | `(path, cost)`, or `(None, None)` when there is no path |
| `a_star.py` | `a_star_search` | a path, or `None` |

A path is a list of `(row, col)` cells from the start to the goal. `cost` is
`None` when the algorithm does not report one.

## Adding another algorithm

1. Put the file in `maze_gui/algorithms/`.
2. Write one adapter in `adapters.py` that returns `(path, cost)`, for example:

   ```python
   def run_mine(walls, start, goal):
       return my_algorithm.my_search(walls, start, goal), None
   ```

3. Add one line to `ALGORITHMS` in the same file:

   ```python
   ("My algorithm", run_mine),
   ```

The list in the window and the compare table pick it up automatically.

## What the stats do and do not show

The stats line shows path length and time taken, and cost for the algorithms
that return a cost. It does not show "nodes visited": none of the five files
counts how many cells it opened, and adding that count would mean editing
their files or passing in a fake maze object, which would make the project
harder to explain than it needs to be.

The animation draws the **path**, not the search order. Showing the search
order would need the same change to their files.

## Maze file format

```json
{
  "rows": 11,
  "cols": 11,
  "walls": [[0, 0, 1], [0, 0, 0]],
  "start": [1, 1],
  "goal": [9, 9]
}
```

`0` is open ground, `1` is a wall.

## Checking it works

```
python tests/check_algorithms.py
```

It runs all five algorithms on an open maze, a maze with one route, and a maze
where the goal cannot be reached, then checks every path is a real walk from
start to goal.
