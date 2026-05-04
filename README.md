# NexusTetris

A classic Tetris game built with Python and Pygame.

## Requirements

- Python 3.x
- Pygame

Install dependencies:
```bash
pip install pygame
```

## Running the Game

```bash
python3 tetris_gui.py
```

## Controls

| Key | Action |
|-----|--------|
| ← / → | Move left / right |
| ↑ | Soft drop |
| ↓ | Hard drop |
| Space | Rotate piece |
| P | Pause / Resume |
| R | Restart game |
| Enter | Start game |

## Features

- **7 standard Tetrominoes**: I, O, T, S, Z, J, L pieces
- **Ghost piece**: Shows where the piece will land
- **Scoring system**: Points based on lines cleared × level
- **Level progression**: Speed increases every 10 lines cleared
- **7-bag randomizer**: Ensures fair piece distribution
- **Wall kicks**: Basic rotation wall kick system

## Scoring

| Lines Cleared | Points |
|---------------|--------|
| 1 line | 100 × level |
| 2 lines | 300 × level |
| 3 lines | 500 × level |
| 4 lines | 800 × level |

## Speed

- Level 1: 1000ms drop interval
- Each level: -100ms (minimum 100ms)

## Architecture

Single-file implementation: `tetris_gui.py`

- **GameState** enum: START, PLAY, PAUSE, GAME_OVER
- **Piece** class: Tetromino with rotation and cells
- **Board** class: 10×20 grid, collision detection, line clearing
- **TetrisGame** class: Game state, scoring, level progression