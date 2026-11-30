# Terminal Minesweeper

A Minesweeper game you play in the terminal, written in Python.
Built for my CS 193 final project.
## Demo
[Video Walkthrough]([link](https://youtu.be/UCuCeCeye_I))

## The Problem

I enjoy playing Minesweeper, but I want to play offline and understand the math behind how the game works. I also think building this project will make me better at Minesweeper.

## How It Works

The game runs in a loop: it prints the board, reads your move, checks that the move is valid, and updates the game. The loop ends when you win or lose.

 - Places 10 random mines on a 9x9 board after your first reveal, so the first cell and its neighbors are never mines
 - Takes a `mode row col` input;
   - `mode` is either `f` (flag) or `r` (reveal)
   - Rejects invalid moves with an error message
 - Shows how many of the 8 surrounding cells are mines for every revealed cell
 - Opens the surrounding area when you reveal a cell with 0 adjacent mines (flood fill)
 - Ends the game when you reveal a mine (loss) or every safe cell (win)
 - Gives option to play again without re-executing the file




![System diagram](design-docs/system-diagram.png)

## Tech Stack

- **Language:** Python 3.10 +
- **Libraries:** Python standard library only to play
  - `random`: for mine placement
  - `functools.reduce`: for recursion in flood fill
  - `typing.NamedTuple`: defines the `Game` and `Move` classes
- **Data storage:** none; the game state is kept in memory as an immutable `NamedTuple` and is lost when the game closes
- **External tools:** pytest (testing), Lucidchart (system diagram)

## Setup

You need Python 3.10 or newer and Git. There are no packages to install to play.

1. Check Python version:
  ```bash
  python3 --version
  ```

If it is older than 3.10, install a newer version from [python.org](https://www.python.org/downloads/), then open a new terminal.


2. Clone the repo:

  ```bash
  git clone https://github.com/RaphaelSailer/terminal-minesweeper.git
  cd terminal-minesweeper
  ```

3. Start the game:

  ```bash
  python3 minesweeper.py
  ```

### How to Play

Rows and columns are numbered 1 to 9. On each turn, type a move and press Enter:

- `r 3 4` reveals the cell at row 3, column 4
- `f 3 4` flags or unflags the cell at row 3, column 4

Press Ctrl+C to quit.

### Example Game

Mines are placed randomly.

Input:

```text
r 3 4
```

Output (the cell had 0 adjacent mines, so the area around it opened):

```text
     1  2  3  4  5  6  7  8  9
   ┌───────────────────────────┐
 1 | ■  ■  ■  ■  ■  ■  ■  ■  ■ |
 2 | ■  ■  1  1  1  1  ■  ■  ■ |
 3 | ■  2  1        1  ■  ■  ■ |
 4 | ■  1     1  1  2  ■  ■  ■ |
 5 | ■  1  1  2  ■  ■  ■  ■  ■ |
 6 | ■  ■  ■  ■  ■  ■  ■  ■  ■ |
 7 | ■  ■  ■  ■  ■  ■  ■  ■  ■ |
 8 | ■  ■  ■  ■  ■  ■  ■  ■  ■ |
 9 | ■  ■  ■  ■  ■  ■  ■  ■  ■ |
   └───────────────────────────┘
```

Invalid input:

```text
x 1 1
```

Output:

```text
Unknown mode 'x'. Use 'r' to reveal or 'f' to flag.
```

### Run the Tests (Optional)

```bash
python3 -m pip install pytest
python3 -m pytest
```

## Roadmap

Completed:

- [x] Create a build plan and function stubs
- [x] Define cells, the game state, and moves
- [x] Count the mines next to a cell
- [x] Print the board with mine counts, flags, and colors
- [x] Place mines randomly
- [x] Read and validate player moves
- [x] Reveal and flag cells
- [x] Detect wins and losses
- [x] Open empty areas with flood fill
- [x] Write tests for the game logic
- [x] First reveal is never a mine
- [x] Play-again prompt

Coming next:

- [ ] Difficulty levels (board size and mine count)
- [ ] Mines-left counter

## Author

Raphael Sailer · [GitHub](https://github.com/RaphaelSailer)
