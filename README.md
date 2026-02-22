# A-Maze-ing

*This project has been created as part of the 42 curriculum by abchtaib, nel-yaak.*

## Description

A-Maze-ing is a maze generation and visualization project that creates configurable mazes with customizable dimensions, entry/exit points, and generation algorithms. The project features an interactive terminal-based visualization using curses, allowing users to see the maze generation process in real-time and visualize the shortest path from entry to exit.

The generator creates mazes with a distinctive "42" pattern embedded within them (when dimensions allow), supports both perfect mazes (single solution path) and imperfect mazes (multiple solution paths), and exports maze data to text files in a hexadecimal format along with the optimal solution path.

### Key Features

- **Configurable maze dimensions** (2-42 width and height)
- **Perfect and imperfect maze generation**
- **Embedded "42" pattern** in the maze structure
- **Interactive terminal visualization** with color animation
- **Pathfinding algorithm** (BFS) to find the shortest route
- **Export to text file** with hexadecimal wall encoding
- **Real-time regeneration** and path visualization

## Instructions

### Prerequisites

- Python 3.10 or higher
- pip package manager
- Terminal with curses support

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd v7
```

2. Install dependencies:
```bash
make install
```

Or manually:
```bash
pip install -r requirement.txt
```

### Configuration

Create or modify the `config.txt` file at the root of the project with the following structure:

```
WIDTH = <integer>
HEIGHT = <integer>
ENTRY = <x>, <y>
EXIT = <x>, <y>
OUTPUT_FILE = <filename.txt>
PERFECT = <True|False>
```

#### Configuration File Structure

| Key | Type | Description | Constraints |
|-----|------|-------------|-------------|
| `WIDTH` | Integer | Width of the maze | 2 ≤ WIDTH ≤ 42 |
| `HEIGHT` | Integer | Height of the maze | 2 ≤ HEIGHT ≤ 42 |
| `ENTRY` | Coordinates | Entry point (x, y) | Must be within bounds and not in the "42" pattern |
| `EXIT` | Coordinates | Exit point (x, y) | Must be within bounds, different from ENTRY, and not in the "42" pattern |
| `OUTPUT_FILE` | String | Output filename | Must end with `.txt` |
| `PERFECT` | Boolean | Maze type | `True` for perfect maze, `False` for imperfect maze |

**Example configuration:**
```
WIDTH = 12
HEIGHT = 12
ENTRY = 0, 0
EXIT = 9, 9
OUTPUT_FILE = maze_output.txt
PERFECT = False
```

**Notes:**
- Lines starting with `#` are treated as comments
- Empty lines are ignored
- Coordinates are 0-indexed
- ENTRY and EXIT cannot be placed on cells that are part of the "42" pattern

### Running the Project

#### Standard execution:
```bash
make run
```

Or directly:
```bash
python3 a_maze_ing.py config.txt
```

#### Debug mode:
```bash
make debug
```

#### Interactive Controls

Once the maze is displayed, you can interact with it using the following options:

- **0**: Animate - Replay the maze generation animation
- **1**: Re-generate a new maze with the same configuration
- **2**: Show/Hide the shortest path from entry to exit
- **3**: Rotate maze colors
- **4**: Quit the program

### Output Format

The program generates a text file (specified in `OUTPUT_FILE`) with the following structure:

1. **Maze grid**: Each cell is represented by a hexadecimal digit encoding its walls:
   - Bit 0 (1): North wall
   - Bit 1 (2): East wall
   - Bit 2 (4): South wall
   - Bit 3 (8): West wall
   
   Example: `F` = 15 = all walls closed, `0` = no walls

2. **Entry coordinates**: `x,y` format
3. **Exit coordinates**: `x,y` format
4. **Solution path**: String of directions (N, S, E, W) representing the shortest path

### Linting and Code Quality

```bash
make lint
```

This runs flake8 and mypy for code quality checks.

### Cleaning

```bash
make clean
```

Removes cache files and build artifacts.

## Maze Generation Algorithms

### Chosen Algorithm: Randomized Prim's Algorithm (for imperfect mazes)

We implemented two maze generation algorithms:

#### 1. Recursive Backtracker (for perfect mazes)
- Creates mazes with a single solution path
- Uses depth-first search with backtracking
- Generates long, winding corridors
- Implemented in `corridors_back()` method

#### 2. Randomized Prim's Algorithm (for imperfect mazes)
- Creates mazes with multiple solution paths
- Maintains a list of frontier cells
- Randomly selects cells to add to the maze
- After generation, adds extra passages (10% of total cells) to create loops
- Implemented in `corridors_prime()` and `corridors_unperfect()` methods

### Why We Chose Randomized Prim's Algorithm

We selected Randomized Prim's Algorithm for imperfect maze generation because:

1. **Flexibility**: It naturally supports creating both perfect and imperfect mazes
2. **Balanced structure**: Creates more balanced mazes with fewer long corridors than recursive backtracker
3. **Visualization appeal**: The growth pattern from a central point creates visually interesting generation animations
4. **Extensibility**: Easy to modify the algorithm to add extra passages for creating loops and multiple solutions
5. **Predictability**: More consistent maze characteristics compared to purely random approaches

### Pathfinding Algorithm: Breadth-First Search (BFS)

For finding the shortest path from entry to exit, we use BFS because:
- Guarantees the shortest path in an unweighted graph
- Explores all cells at distance k before exploring cells at distance k+1
- Simple and efficient for maze pathfinding
- Implemented in the `path_finder()` method

## Reusable Components

### `mazegen` Module

The `mazegen` package is designed to be reusable as a standalone maze generation library.

**How to reuse:**

```python
from mazegen import MazeGenerator

# Create a maze instance
maze = MazeGenerator(
    width=20, 
    height=20, 
    entry=(0, 0), 
    exit=(19, 19), 
    perfect=False
)

# Generate the maze
maze.generate_maze(show_errors=False)

# Access the grid
grid = maze.grid

# Find the shortest path
path = maze.path_finder()

# Access individual cells
cell = grid[y][x]
print(f"North wall: {cell.north}")
print(f"Is part of 42 pattern: {cell.path_42}")
```

### `Cell` Class

The `Cell` class (`cell.py`) represents individual maze cells and can be reused in other grid-based projects:

```python
from cell import Cell

cell = Cell()
cell.north = False  # Open north wall
cell.visited = True  # Mark as visited
```

### `parsing` Module

The configuration parsing utilities in `parsing.py` can be adapted for other projects requiring configuration file validation:

```python
from parsing import parse_config

config = parse_config("config.txt")
if isinstance(config, str):
    print(f"Error: {config}")
else:
    width = config["WIDTH"]
    height = config["HEIGHT"]
```

## Team and Project Management

### Team Members and Roles

| Member | Login | Responsibilities |
|--------|-------|------------------|
| **nel-yaak** | nel-yaak | • Terminal rendering and visualization (curses)<br>• Configuration file parsing and validation<br>• User interface and controls<br>• Color schemes and animation timing |
| **Abdellah Chtaib** | abchtaib | • Maze generation algorithms<br>• Pathfinding algorithm (BFS)<br>• Cell structure and grid management<br>• "42" pattern implementation<br>• Output file generation |

### Project Planning

#### Initial Plan

1. **Week 1**: Project setup, requirements analysis, and algorithm research
   - Research maze generation algorithms
   - Define project structure and module organization
   - Create initial configuration file format

2. **Week 2**: Core implementation
   - Implement `Cell` class and grid structure
   - Develop maze generation algorithms
   - Create configuration parser

3. **Week 3**: Visualization and pathfinding
   - Implement curses-based renderer
   - Add pathfinding algorithm
   - Integrate all components

4. **Week 4**: Testing, refinement, and documentation
   - Bug fixes and edge case handling
   - Performance optimization
   - Documentation and README

#### How It Evolved

The actual development process differed from our initial plan:

- **Configuration validation** took longer than expected, requiring multiple iterations to handle all edge cases (coordinates validation, "42" pattern conflicts)
- **Curses visualization** was more complex than anticipated, especially handling terminal resizing and color management
- We added the **animation feature** mid-project after realizing it would greatly enhance user experience
- The **imperfect maze generation** was refined to add exactly 10% extra passages for better maze characteristics
- We implemented **parallel development** effectively, with clear module boundaries allowing independent work

### What Worked Well

✅ **Clear role separation**: Dividing rendering/parsing and algorithms/pathfinding allowed parallel development

✅ **Modular architecture**: The separation between `mazegen`, `cell`, `parsing`, and `renderer` modules made the code maintainable

✅ **Regular communication**: Frequent check-ins helped integrate components smoothly

✅ **Version control**: Git allowed us to work independently without conflicts

✅ **Iterative testing**: Testing each component independently before integration caught bugs early

### What Could Be Improved

❌ **Planning buffer**: We underestimated time for edge case handling and validation

❌ **Documentation timing**: Writing documentation concurrently would have been better than at the end

❌ **Code review process**: More formal code reviews could have caught issues earlier

❌ **Test coverage**: We could have implemented unit tests for better reliability

❌ **Performance profiling**: Earlier performance testing would have identified bottlenecks sooner

### Tools Used

- **Version Control**: Git and GitHub for source code management
- **Editor**: VS Code with Python extensions
- **Linting**: flake8 for PEP 8 compliance, mypy for type checking
- **Debugging**: Python pdb debugger
- **Terminal**: curses library for text-based UI
- **Package Management**: pip and pyproject.toml
- **Build System**: Make for task automation
- **Collaboration**: GitHub for code sharing and issue tracking

## Resources

### Classic References

#### Maze Generation Algorithms
- **"Mazes for Programmers" by Jamis Buck** - Comprehensive guide to maze generation algorithms
- [Wikipedia: Maze generation algorithm](https://en.wikipedia.org/wiki/Maze_generation_algorithm) - Overview of various algorithms
- [Buckblog: Maze Generation](http://weblog.jamisbuck.org/2011/2/7/maze-generation-algorithm-recap) - Comparison of different approaches
- [Think Labyrinth: Maze Algorithms](http://www.astrolog.org/labyrnth/algrithm.htm) - Detailed algorithm descriptions

#### Python and Curses
- [Python curses documentation](https://docs.python.org/3/library/curses.html) - Official curses library documentation
- [Curses Programming with Python](https://docs.python.org/3/howto/curses.html) - Python curses tutorial
- [Real Python: Terminal Applications](https://realpython.com/curses-python/) - Building terminal UIs in Python

#### Pathfinding
- [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search) - BFS algorithm explanation
- [Introduction to A* Pathfinding](https://www.redblobgames.com/pathfinding/a-star/introduction.html) - Interactive pathfinding guide

### AI Usage

AI tools were used to assist with the following tasks:

#### Code Generation (≈20% of project)
- **Initial boilerplate**: Configuration file parsing structure
- **Type hints**: Adding type annotations for better code quality
- **Docstrings**: Generating initial function documentation templates

#### Debugging and Problem-Solving (≈30% of project)
- **Error handling**: Identifying edge cases in coordinate validation
- **Curses issues**: Troubleshooting terminal resize handling and color pair initialization
- **Algorithm optimization**: Improving maze generation performance

#### Documentation (≈40% of project)
- **README structure**: Organizing sections and formatting
- **Code comments**: Clarifying complex algorithm sections
- **Configuration examples**: Creating clear usage examples

#### Learning and Research (≈10% of project)
- Understanding curses library best practices
- Exploring maze generation algorithm variations
- Python packaging and distribution guidance

## License

This project is created for educational purposes as part of the 42 curriculum.

---

**Created by abchtaib and nel-yaak | 42 School Project | 2026**
