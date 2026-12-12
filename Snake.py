import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

SNAKE_LENGTH = 4
BOARD_SIZE = 15
NUM_BOMBS = 10
INTERVAL_MS = 100
ALLOWED_DIRECTIONS = {(-1, 0), (1, 0), (0, 1), (0, -1)}


def create_snake():
    center_x = BOARD_SIZE // 2
    center_y = BOARD_SIZE // 2
    snake = []
    for _ in range(SNAKE_LENGTH):
        snake.append((center_x, center_y))
        center_x -= 1
    return snake


def generate_bombs(snake):
    bombs = set()
    while len(bombs) < NUM_BOMBS:
        x = random.randint(0, BOARD_SIZE - 1)
        y = random.randint(0, BOARD_SIZE - 1)
        bomb = (x, y)
        if bomb not in snake and bomb not in bombs:
            bombs.add(bomb)
    return bombs


def build_board(snake, bombs):
    board = np.zeros((BOARD_SIZE, BOARD_SIZE), dtype=int)

    for row, col in bombs:
        board[row, col] = 1

    for row, col in snake:
        board[row, col] = 2

    head_x, head_y = snake[0]
    board[head_x, head_y] = 3

    return board


def choose_direction(last_direction):
    opposite = (-last_direction[0], -last_direction[1])
    possible_moves = ALLOWED_DIRECTIONS - {opposite}
    return random.choice(list(possible_moves))


def update(frame):
    global current_direction

    current_direction = choose_direction(current_direction)
    head_x, head_y = snake[0]
    new_head_x = (head_x + current_direction[0]) % BOARD_SIZE
    new_head_y = (head_y + current_direction[1]) % BOARD_SIZE
    new_head = (new_head_x, new_head_y)

    if new_head in bombs or new_head in snake[:-1]:
        print("GAME OVER")
        new_board = build_board(snake, bombs)
        new_board[new_head_x, new_head_y] = 4
        img.set_data(new_board)
        anim.event_source.stop()
        return [img]

    snake.insert(0, new_head)
    snake.pop()

    new_board = build_board(snake, bombs)
    img.set_data(new_board)
    ax.set_title(f"Step: {frame + 1}")
    return [img]


snake = create_snake()
bombs = generate_bombs(snake)
board = build_board(snake, bombs)
current_direction = (1, 0)

cmap = ListedColormap(["white", "black", "limegreen", "darkgreen", "red"])

fig, ax = plt.subplots()
img = ax.imshow(board, cmap=cmap, vmin=0, vmax=4)

ax.set_xticks(np.arange(-0.5, BOARD_SIZE, 1), minor=True)
ax.set_yticks(np.arange(-0.5, BOARD_SIZE, 1), minor=True)
ax.grid(which="minor", color="lightgrey", linewidth=1)
ax.tick_params(which="both", bottom=False, left=False, labelbottom=False, labelleft=False)
ax.set_title("Step: 0")

anim = FuncAnimation(fig, update, interval=INTERVAL_MS)
plt.show()