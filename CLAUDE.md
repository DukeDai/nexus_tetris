# CLAUDE.md

## Project Overview

NexusTetris - A classic Tetris game built with Python and Pygame.

## Running the Game

```bash
python3 tetris_gui.py
```

Or with full path:
```bash
/opt/ anaconda3/ bin/python ~/Dev/ tetris/ tetris_ gui. py
```

## Architecture

Single-file implementation: `tetris_ gui. py`

- **GameState** enum: START, PLAY, PAUSE, GAME_ OVER
- **Piece** class: Tetromino with rotation and cells
- **Board** class: 10x20 grid, collision, line clearing
- **TetrisGame** class: Game state, scoring, level progression

## Controls

| Key | Action |
|-----|--------|
| ← → | Move left/right |
| ↑ | Soft drop |
| ↓ | Hard drop |
| Space | Rotate |
| P | Pause |
| R | Restart |
| Enter | Start |

## Key Constants

- `BOARD_ WIDTH = 10`, `BOARD_ HEIGHT = 20`
- `BLOCK_ SIZE = 30` pixels
- Scoring: [0, 100, 300, 500, 800] × level
- Speed: 1s - (level-1)×100ms, min 100ms
