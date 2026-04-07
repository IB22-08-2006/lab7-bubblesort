# Bubble Sort Visualizer (EPITA Lab 7)

This project implements bubble sort step-by-step and visualizes it in two ways:

- Terminal animation (text mode)
- Pygame bar animation (graphical mode)

The code is refactored by responsibility:

- main.py: entrypoint and mode selection
- sorting.py: sorting logic and data helpers
- visualization.py: terminal and pygame rendering
- tests/test_main.py: pytest test suite

## Features

- Bubble sort with pass counting and early stop
- Safe parsing of CLI input values
- Terminal animation with compared/sorted highlighting
- Pygame visualization with controls:
	- SPACE: pause/resume
	- ESC or Q: quit
	- + / -: increase/decrease delay
- 11 automated pytest tests

## Installation

Create and activate your virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pygame pytest
```

## Usage

### 1) CLI mode (manual numbers)

```bash
python main.py --mode cli
```

You will be prompted to enter values such as:

```text
7 3 9 1
```

### 2) Plain mode (before/after demo)

```bash
python main.py --mode plain --size 20
```

### 3) Terminal animation

```bash
python main.py --mode terminal --size 20 --delay 0.2
```

### 4) Pygame visualization

```bash
python main.py --mode pygame --size 50 --delay-ms 100
```

## Run Tests

```bash
python -m pytest -q
```

## Project Structure

```text
lab7-bubblesort/
├── main.py
├── sorting.py
├── visualization.py
├── tests/
│   └── test_main.py
├── README.md
├── REPORT.md
└── JOURNAL.md
```

## Notes for Evaluation

- Development progressed incrementally from skeleton TODOs.
- Sorting logic is separated from visualization logic.
- Visual UX includes comparison/sorted highlights and runtime controls.
- Automated tests confirm core behavior and reduce regressions.
