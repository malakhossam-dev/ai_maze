

import sys

try:
    from maze_gui.gui import main
except ImportError as error:
    if "tkinter" not in str(error):
        raise
    sys.exit("This program needs tkinter. Install Python from python.org, which includes it.")

if __name__ == "__main__":
    sys.exit(main())
