

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .adapters import ALGORITHMS, run_algorithm
from .maze import Maze

CELL = 24                 
STEP_DELAY = 40           

WALL_COLOUR = "#33373d"
OPEN_COLOUR = "#ffffff"
GRID_COLOUR = "#e6e9ed"
PATH_COLOUR = "#e8710a"
START_COLOUR = "#2e9e5b"
GOAL_COLOUR = "#c8324b"

MODES = (
    ("wall", "Draw walls"),
    ("erase", "Erase"),
    ("start", "Set start"),
    ("goal", "Set goal"),
)


class MazeApp(tk.Tk):
    

    def __init__(self, maze):
        super().__init__()
        self.title("Maze Solver - AI search algorithms")
        self.maze = maze
        self.mode = "wall"
        self.dragging = False
        self.timer = None        
        self.path = []           
        self.selected = 0        

        self.build_toolbar()
        self.build_maze_area()
        self.build_side_panel()
        self.build_compare_panel()
        self.build_status_bar()
        self.draw_maze()

    def build_toolbar(self):
        bar = ttk.Frame(self, padding=(8, 6, 8, 4))
        bar.pack(side="top", fill="x")

        ttk.Label(bar, text="Mouse:").pack(side="left", padx=(0, 6))
        self.mode_var = tk.StringVar(value=self.mode)
        for value, label in MODES:
            ttk.Radiobutton(
                bar, text=label, value=value, variable=self.mode_var,
                command=self.change_mode, style="Toolbutton",
            ).pack(side="left", padx=1)

        ttk.Separator(bar, orient="vertical").pack(side="left", fill="y", padx=8)
        ttk.Button(bar, text="Clear", command=self.clear_maze).pack(side="left", padx=2)
        ttk.Button(bar, text="Random maze", command=self.random_maze).pack(side="left", padx=2)
        ttk.Button(bar, text="Load...", command=self.load_maze).pack(side="left", padx=2)
        ttk.Button(bar, text="Save...", command=self.save_maze).pack(side="left", padx=2)

    def build_maze_area(self):
        self.body = ttk.Frame(self, padding=(8, 0, 8, 0))
        self.body.pack(side="top", fill="both", expand=True)

        self.canvas = tk.Canvas(
            self.body,
            width=self.maze.cols * CELL,
            height=self.maze.rows * CELL,
            background=OPEN_COLOUR,
            highlightthickness=1,
            highlightbackground="#b9bec6",
            cursor="pencil",
        )
        self.canvas.pack(side="left")
        self.canvas.bind("<Button-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Button-3>", self.on_right_press)
        self.canvas.bind("<B3-Motion>", self.on_right_drag)

    def build_side_panel(self):
        panel = ttk.Frame(self.body, padding=(10, 0, 0, 0))
        panel.pack(side="left", anchor="n")

        ttk.Label(panel, text="Algorithm", font=("TkDefaultFont", 10, "bold")).pack(anchor="w")
        self.algo_list = tk.Listbox(panel, height=len(ALGORITHMS), exportselection=False, width=18)
        for name, _function in ALGORITHMS:
            self.algo_list.insert("end", name)
        self.algo_list.selection_set(0)
        self.algo_list.pack(fill="x", pady=(4, 8))

        ttk.Button(panel, text="Run", command=self.run_selected).pack(fill="x")
        ttk.Button(panel, text="Reset", command=self.reset).pack(fill="x", pady=(6, 0))

    def build_compare_panel(self):
        box = ttk.LabelFrame(self, text="Compare all five on this maze", padding=(8, 4))
        box.pack(side="top", fill="x", padx=8, pady=(4, 4))

        ttk.Button(box, text="Compare all", command=self.compare_all).pack(side="left", anchor="n")
        self.table = ttk.Treeview(
            box,
            columns=("found", "steps", "cost", "time"),
            show="tree headings",
            height=len(ALGORITHMS),
            selectmode="none",
        )
        self.table.heading("#0", text="Algorithm")
        self.table.column("#0", width=110, anchor="w")
        for column, title, width in (
            ("found", "Path found", 90),
            ("steps", "Path length", 90),
            ("cost", "Cost", 60),
            ("time", "Time (ms)", 80),
        ):
            self.table.heading(column, text=title)
            self.table.column(column, width=width, anchor="center")
        for name, _function in ALGORITHMS:
            self.table.insert("", "end", iid=name, text=name, values=("-", "-", "-", "-"))
        self.table.pack(side="left", fill="x", expand=True, padx=(10, 0))

    def build_status_bar(self):
        bottom = ttk.Frame(self, padding=(10, 2, 10, 4))
        bottom.pack(side="bottom", fill="x")

        self.stats = tk.StringVar(value="Path length: -    Time: -")
        ttk.Label(
            bottom, textvariable=self.stats, font=("TkDefaultFont", 10, "bold")
        ).pack(anchor="w")
        self.status = tk.StringVar(value="Pick an algorithm and press Run.")
        ttk.Label(bottom, textvariable=self.status, foreground="#444b53").pack(anchor="w")

    def change_mode(self):
        self.mode = self.mode_var.get()
        self.canvas.configure(cursor="pencil" if self.mode == "wall" else "crosshair")

    def cell_at(self, event):
        col = int(self.canvas.canvasx(event.x) // CELL)
        row = int(self.canvas.canvasy(event.y) // CELL)
        if 0 <= row < self.maze.rows and 0 <= col < self.maze.cols:
            return (row, col)
        return None

    def on_press(self, event):
        cell = self.cell_at(event)
        if cell is None:
            return
        if self.mode == "start":
            self.maze.set_start(cell)
            self.maze_changed()
        elif self.mode == "goal":
            self.maze.set_goal(cell)
            self.maze_changed()
        else:
            self.dragging = True
            self.paint(cell, self.mode == "wall")

    def on_drag(self, event):
        if not self.dragging:
            return
        cell = self.cell_at(event)
        if cell is not None:
            self.paint(cell, self.mode == "wall")

    def on_release(self, _event):
        self.dragging = False

    def on_right_press(self, event):
        self.dragging = True
        cell = self.cell_at(event)
        if cell is not None:
            self.paint(cell, False)

    def on_right_drag(self, event):
        if not self.dragging:
            return
        cell = self.cell_at(event)
        if cell is not None:
            self.paint(cell, False)

    def paint(self, cell, wall):
        if self.maze.set_wall(cell, wall):
            self.maze_changed()

    def maze_changed(self):
        
        self.stop_animation()
        self.draw_maze()
        self.clear_stats()

    def clear_maze(self):
        self.maze.clear()
        self.maze_changed()
        self.status.set("Cleared all walls.")

    def random_maze(self):
        self.maze.random_maze()
        self.canvas.configure(width=self.maze.cols * CELL, height=self.maze.rows * CELL)
        self.maze_changed()
        self.status.set("Generated a random maze.")

    def load_maze(self):
        path = filedialog.askopenfilename(
            title="Open maze", filetypes=(("Maze files", "*.json"), ("All files", "*.*"))
        )
        if not path:
            return
        try:
            maze = Maze.load(path)
        except ValueError as error:
            messagebox.showerror("Cannot open maze", str(error))
            return
        self.maze = maze
        self.canvas.configure(width=maze.cols * CELL, height=maze.rows * CELL)
        self.maze_changed()
        self.status.set("Opened the maze.")

    def save_maze(self):
        path = filedialog.asksaveasfilename(
            title="Save maze", defaultextension=".json",
            filetypes=(("Maze files", "*.json"), ("All files", "*.*")),
        )
        if not path:
            return
        try:
            self.maze.save(path)
        except OSError as error:
            messagebox.showerror("Cannot save maze", str(error))
            return
        self.status.set("Saved the maze.")

    def draw_maze(self):
        
        self.canvas.delete("all")
        for row in range(self.maze.rows):
            for col in range(self.maze.cols):
                x1, y1 = col * CELL, row * CELL
                colour = WALL_COLOUR if self.maze.walls[row][col] else OPEN_COLOUR
                outline = WALL_COLOUR if self.maze.walls[row][col] else GRID_COLOUR
                self.canvas.create_rectangle(
                    x1, y1, x1 + CELL, y1 + CELL, fill=colour, outline=outline
                )
        self.draw_marker(self.maze.start, START_COLOUR, "S")
        self.draw_marker(self.maze.goal, GOAL_COLOUR, "G")

    def draw_marker(self, cell, colour, letter):
        row, col = cell
        centre_x = col * CELL + CELL / 2
        centre_y = row * CELL + CELL / 2
        radius = CELL * 0.34
        self.canvas.create_oval(
            centre_x - radius, centre_y - radius, centre_x + radius, centre_y + radius,
            fill=colour, outline="", tags="marker",
        )
        self.canvas.create_text(
            centre_x, centre_y, text=letter, fill="white",
            font=("TkDefaultFont", 9, "bold"), tags="marker",
        )

    def draw_path(self, count):
        
        self.canvas.delete("path")
        points = []
        for row, col in self.path[:count]:
            points.append(col * CELL + CELL / 2)
            points.append(row * CELL + CELL / 2)
        if len(points) >= 4:
            self.canvas.create_line(
                *points, fill=PATH_COLOUR, width=4,
                capstyle=tk.ROUND, joinstyle=tk.ROUND, tags="path",
            )
        elif len(points) == 2:
            x, y = points
            self.canvas.create_oval(
                x - 4, y - 4, x + 4, y + 4, fill=PATH_COLOUR, outline="", tags="path"
            )
        self.canvas.tag_raise("marker")

    def run_selected(self):
        
        self.stop_animation()
        self.canvas.delete("path")
        name, function = ALGORITHMS[self.algo_list.curselection()[0] if self.algo_list.curselection() else 0]
        result = run_algorithm(name, function, self.maze.walls, self.maze.start, self.maze.goal)
        self.show_stats(result)
        if result.path is None:
            self.status.set("%s found no path." % name)
            return
        self.path = result.path
        self.status.set("%s found a path: %d steps." % (name, result.steps))
        self.animate(1)

    def animate(self, count):
        
        self.draw_path(count)
        if count < len(self.path):
            self.timer = self.after(STEP_DELAY, self.animate, count + 1)
        else:
            self.timer = None

    def stop_animation(self):
        if self.timer is not None:
            self.after_cancel(self.timer)
            self.timer = None

    def reset(self):
        self.stop_animation()
        self.path = []
        self.canvas.delete("path")
        self.clear_stats()
        self.status.set("Reset.")

    def show_stats(self, result):
        
        text = "Path length: %s    Time: %.2f ms" % (
            "-" if result.steps is None else result.steps,
            result.seconds * 1000,
        )
        if result.cost is not None:
            text += "    Cost: %g" % result.cost
        self.stats.set(text)

    def clear_stats(self):
        self.stats.set("Path length: -    Time: -")
        for name, _function in ALGORITHMS:
            self.table.item(name, values=("-", "-", "-", "-"))

    def compare_all(self):
        
        self.stop_animation()
        self.canvas.delete("path")
        for name, function in ALGORITHMS:
            result = run_algorithm(name, function, self.maze.walls, self.maze.start, self.maze.goal)
            self.table.item(
                name,
                values=(
                    "no" if result.path is None else "yes",
                    "-" if result.steps is None else result.steps,
                    "-" if result.cost is None else "%g" % result.cost,
                    "%.2f" % (result.seconds * 1000),
                ),
            )
        self.status.set("Ran all five algorithms on this maze.")


def main(argv=None):
    import argparse

    parser = argparse.ArgumentParser(description="Maze solver with five search algorithms.")
    parser.add_argument("--maze", help="maze file to open at start")
    parser.add_argument("--rows", type=int, default=17)
    parser.add_argument("--cols", type=int, default=27)
    parser.add_argument("--random", action="store_true", help="start with a random maze")
    args = parser.parse_args(argv)

    if args.maze:
        try:
            maze = Maze.load(args.maze)
        except ValueError as error:
            parser.error(str(error))
    else:
        maze = Maze(args.rows, args.cols)
        if args.random:
            maze.random_maze()

    MazeApp(maze).mainloop()
    return 0
