# Snake Simulation

An autonomous Snake simulation written in Python using `numpy` and `matplotlib`. The snake moves randomly across a grid with randomly placed bombs until it collides with a bomb or its own body.

## Features
- **Autonomous movement:** Chooses a random valid direction each step while preventing 180-degree reversals.
- **Wrap-around borders:** Moving past one edge wraps the snake to the opposite side of the board.
- **Collision detection:** Stops the animation upon hitting a bomb or self-collision, highlighting the collision cell in red.
- **Live visualization:** Animated grid using `matplotlib.animation.FuncAnimation` with a real-time step counter and color-coded tiles.

## Requirements
- Python 3.x
- `numpy`
- `matplotlib`

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the script:
   ```bash
   python Snake.py
   ```

## Configuration
Simulation settings can be adjusted via constants at the top of `Snake.py`:
- `SNAKE_LENGTH` - initial length of the snake
- `BOARD_SIZE` - grid dimensions (`N x N`)
- `NUM_BOMBS` - number of randomly generated bombs
- `INTERVAL_MS` - frame interval in milliseconds
