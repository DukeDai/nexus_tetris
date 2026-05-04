# Tetris Game Specification

## 1. Project Overview

**Project Name**: NexusTetris  
**Type**: Terminal-based arcade game (TUI)  
**Core Functionality**: A complete, playable Tetris clone with colored blocks, scoring, levels, and multiple game states  
**Target Users**: Desktop users who want a retro Tetris experience in the terminal  

## 2. Technical Stack

- **Language**: Python 3.10+
- **TUI Framework**: `curses` (standard library, cross-platform)
- **Test Framework**: `pytest`
- **Entry Point**: `python -m tetris`
- **Architecture**: MVC — Model (game logic), View (TUI renderer), Controller (input handling)

## 3. Game Board

- **Width**: 10 columns
- **Height**: 20 rows
- **Coordinate System**: (row, col) where row 0 is top, col 0 is left
- **Rendering area**: Board on left, info panel on right

## 4. Tetrominoes

All 7 standard tetrominoes with SRS-style rotations:

| Piece | Symbol | Color       | Color Name |
|-------|--------|-------------|------------|
| I     | I      | Cyan        | cyan       |
| O     | O      | Yellow      | yellow     |
| T     | T      | Magenta     | magenta    |
| S     | S      | Green       | green      |
| Z     | Z      | Red         | red        |
| J     | J      | Blue        | blue       |
| L     | L      | White       | white      |

Each piece has 4 rotation states (0, 1, 2, 3 = 0°, 90°, 180°, 270° clockwise).

## 5. Controls

| Key    | Action                        |
|--------|-------------------------------|
| ←      | Move piece left               |
| →      | Move piece right              |
| ↑      | Rotate piece clockwise        |
| ↓      | Soft drop (move down 1 row)   |
| Space  | Hard drop (instant drop)      |
| P      | Pause/Resume                  |
| Q      | Quit                          |
| R      | Restart (during game over)    |

## 6. Game States

```
START → PLAY → PAUSE
            ↘ GAME_OVER → START (via R)
```

- **START**: Title screen with "Press ENTER to start"
- **PLAY**: Active gameplay
- **PAUSE**: Game frozen, "PAUSED" overlay
- **GAME_OVER**: "GAME OVER" overlay with final score, press R to restart

## 7. Features

### 7.1 Ghost Piece
- A translucent preview showing where the piece will land
- Rendered with `/` characters or dashed border
- Same shape as current piece, vertically aligned to bottom

### 7.2 Next Piece Preview
- Shows the upcoming piece in the info panel
- Rendered in a 4x4 mini-grid

### 7.3 Scoring System

| Action                   | Points              |
|--------------------------|---------------------|
| Single line (1)          | 100 × level         |
| Double line (2)          | 300 × level         |
| Triple line (3)          | 500 × level         |
| Tetris (4 lines)         | 800 × level         |
| Soft drop (per row)      | 1 × level           |
| Hard drop (per row)      | 2 × level           |

### 7.4 Leveling
- Start at Level 1
- Level increases every 10 lines cleared
- Max level: 15
- Speed formula: `max(100, 1000 - (level - 1) * 100)` ms per drop

### 7.5 Line Clearing
- Completed rows (filled from col 0 to col 9) are cleared
- Rows above drop down to fill gaps
- Visual feedback: cleared rows flash before removal

### 7.6 Piece Locking
- Piece locks 500ms after touching the bottom or a landed piece
- If the piece can still move, lock timer resets
- Wall kicks: attempt offset adjustments if rotation would collide

## 8. UI Layout

```
┌──────────────────────────────┐
│  NEXUS TETRIS                │
│ ┌────────────────┐  ┌─────┐ │
│ │                │  │NEXT │ │
│ │   GAME BOARD   │  │     │ │
│ │   (20x10)      │  │  T  │ │
│ │                │  └─────┘ │
│ │                │  SCORE   │
│ │                │  000000  │
│ │                │  LEVEL   │
│ │                │  01      │
│ │                │  LINES   │
│ │                │  000     │
│ └────────────────┘           │
│                              │
│  ←→ Move  ↑ Rotate  ↓ Drop   │
│  SPACE HardDrop  P Pause     │
└─────────────────────────────┘
```

## 9. File Structure

```
tetris/
├── __init__.py
├── __main__.py      # Entry point
├── game.py          # Core game logic (Piece, Board, Game classes)
├── tui.py          # Curses-based terminal UI
└── constants.py    # Constants (colors, shapes, speeds)
tests/
├── __init__.py
├── test_piece.py
├── test_board.py
└── test_game.py
SPEC.md
README.md
requirements.txt (optional, only for pytest)
```

## 10. Acceptance Criteria

- [ ] Game renders a 10x20 board with colored tetromino blocks
- [ ] All 7 tetrominoes appear and can be rotated
- [ ] Left/Right moves pieces horizontally
- [ ] Down moves pieces down
- [ ] Up rotates pieces clockwise with wall kicks
- [ ] Space performs hard drop
- [ ] Ghost piece shows landing position
- [ ] Next piece preview updates correctly
- [ ] Lines clear and rows above drop
- [ ] Score increments based on line clears
- [ ] Level increments every 10 lines
- [ ] Speed increases with level
- [ ] P pauses and resumes
- [ ] Q quits cleanly
- [ ] R restarts from game over
- [ ] Game over when new piece can't spawn
- [ ] All tests pass
- [ ] Runs via `python -m tetris`