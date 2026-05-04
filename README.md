# NexusTetris

A classic Tetris game with curses TUI, built with TDD using Nexus.

## Run

```bash
cd ~/dev/tetris
python -m tetris
```

## Controls

| Key | Action |
|-----|--------|
| ← → | Move left/right |
| ↑ | Rotate clockwise |
| ↓ | Soft drop (+1 point per row) |
| Space | Hard drop |
| P | Pause / Resume |
| R | Restart |
| Q | Quit |

## Features

- 7 tetrominoes (I, O, T, S, Z, J, L) with SRS rotation
- 7-bag randomizer (fair piece distribution)
- Ghost piece (shows where block lands)
- Next piece preview
- Score / Level / Lines display
- Level speed increases (1s → 0.05s at high levels)
- Color-coded blocks

## Tests

```bash
pytest -v
```
