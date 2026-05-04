#!/usr/bin/env python3
"""NexusTetris - GUI Tetris using Pygame"""
import pygame
import random
from enum import Enum

BOARD_WIDTH = 10
BOARD_HEIGHT = 20
BLOCK_SIZE = 30
SCREEN_WIDTH = BLOCK_SIZE * (BOARD_WIDTH + 8) + 40
SCREEN_HEIGHT = BLOCK_SIZE * BOARD_HEIGHT + 40

COLORS = {
    'I': (0, 255, 255),   # Cyan
    'O': (255, 255, 0),   # Yellow
    'T': (128, 0, 128),   # Purple
    'S': (0, 255, 0),     # Green
    'Z': (255, 0, 0),     # Red
    'J': (0, 0, 255),     # Blue
    'L': (255, 165, 0),   # Orange
    'grid': (40, 40, 40),
    'bg': (20, 20, 30),
    'text': (255, 255, 255),
}

SHAPES = {
    'I': [[1, 1, 1, 1]],
    'O': [[1, 1], [1, 1]],
    'T': [[0, 1, 0], [1, 1, 1]],
    'S': [[0, 1, 1], [1, 1, 0]],
    'Z': [[1, 1, 0], [0, 1, 1]],
    'J': [[1, 0, 0], [1, 1, 1]],
    'L': [[0, 0, 1], [1, 1, 1]],
}

class GameState(Enum):
    START = "start"
    PLAY = "play"
    PAUSE = "pause"
    GAME_OVER = "game_over"

class Piece:
    def __init__(self, piece_type):
        self.piece_type = piece_type
        self.shape = [row[:] for row in SHAPES[piece_type]]
        self.row = 0
        self.col = BOARD_WIDTH // 2 - len(self.shape[0]) // 2

    def rotate(self):
        rows = len(self.shape)
        cols = len(self.shape[0])
        self.shape = [[self.shape[rows - 1 - j][i] for j in range(rows)] for i in range(cols)]

    def cells(self):
        for r, row in enumerate(self.shape):
            for c, val in enumerate(row):
                if val:
                    yield self.row + r, self.col + c

class Board:
    def __init__(self):
        self.grid = [[None for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]

    def is_valid(self, piece):
        for r, c in piece.cells():
            if r < 0 or r >= BOARD_HEIGHT or c < 0 or c >= BOARD_WIDTH:
                return False
            if r >= 0 and self.grid[r][c]:
                return False
        return True

    def lock_piece(self, piece):
        for r, c in piece.cells():
            if r >= 0:
                self.grid[r][c] = piece.piece_type

    def clear_lines(self):
        lines = 0
        for r in range(BOARD_HEIGHT):
            if all(self.grid[r]):
                del self.grid[r]
                self.grid.insert(0, [None] * BOARD_WIDTH)
                lines += 1
        return lines

class TetrisGame:
    def __init__(self):
        self.board = Board()
        self.state = GameState.START
        self.score = 0
        self.level = 1
        self.lines = 0
        self.current_piece = None
        self.bag = []
        self._fill_bag()
        self.spawn_piece()
        self.last_drop = pygame.time.get_ticks()
        self.drop_speed = 1000

    def _fill_bag(self):
        pieces = ['I', 'O', 'T', 'S', 'Z', 'J', 'L']
        random.shuffle(pieces)
        self.bag.extend(pieces)

    def spawn_piece(self):
        if not self.bag:
            self._fill_bag()
        self.current_piece = Piece(self.bag.pop())
        if not self.board.is_valid(self.current_piece):
            self.state = GameState.GAME_OVER

    def move(self, dr, dc):
        if self.state != GameState.PLAY or not self.current_piece:
            return False
        self.current_piece.row += dr
        self.current_piece.col += dc
        if not self.board.is_valid(self.current_piece):
            self.current_piece.row -= dr
            self.current_piece.col -= dc
            return False
        return True

    def rotate(self):
        if self.state != GameState.PLAY or not self.current_piece:
            return
        orig = [row[:] for row in self.current_piece.shape]
        self.current_piece.rotate()
        for kick in [0, -1, 1, -2, 2]:
            self.current_piece.col += kick
            if self.board.is_valid(self.current_piece):
                return
            self.current_piece.col -= kick
        self.current_piece.shape = orig

    def drop(self):
        if self.state != GameState.PLAY or not self.current_piece:
            return
        if not self.move(1, 0):
            self.board.lock_piece(self.current_piece)
            lines = self.board.clear_lines()
            if lines:
                self.score += [0, 100, 300, 500, 800][lines] * self.level
                self.lines += lines
                self.level = self.lines // 10 + 1
                self.drop_speed = max(100, 1000 - (self.level - 1) * 100)
            self.spawn_piece()

    def hard_drop(self):
        if self.state != GameState.PLAY or not self.current_piece:
            return
        while self.move(1, 0):
            self.score += 2
        self.drop()

    def start(self):
        self.board = Board()
        self.score = 0
        self.level = 1
        self.lines = 0
        self.state = GameState.PLAY
        self.drop_speed = 1000
        self._fill_bag()
        self.spawn_piece()
        self.last_drop = pygame.time.get_ticks()

    def tick(self):
        if self.state == GameState.PLAY:
            now = pygame.time.get_ticks()
            if now - self.last_drop >= self.drop_speed:
                self.last_drop = now
                self.drop()

def draw_game(screen, game):
    screen.fill(COLORS['bg'])

    pygame.draw.rect(screen, (80, 80, 100), (20, 20, BOARD_WIDTH * BLOCK_SIZE, BOARD_HEIGHT * BLOCK_SIZE), 2)

    for r in range(BOARD_HEIGHT):
        for c in range(BOARD_WIDTH):
            x = 20 + c * BLOCK_SIZE
            y = 20 + r * BLOCK_SIZE
            pygame.draw.rect(screen, COLORS['grid'], (x, y, BLOCK_SIZE, BLOCK_SIZE), 1)
            if game.board.grid[r][c]:
                color = COLORS[game.board.grid[r][c]]
                pygame.draw.rect(screen, color, (x + 2, y + 2, BLOCK_SIZE - 4, BLOCK_SIZE - 4), border_radius=4)

    if game.current_piece and game.state == GameState.PLAY:
        for r, c in game.current_piece.cells():
            if 0 <= r < BOARD_HEIGHT and 0 <= c < BOARD_WIDTH:
                x = 20 + c * BLOCK_SIZE
                y = 20 + r * BLOCK_SIZE
                color = COLORS[game.current_piece.piece_type]
                pygame.draw.rect(screen, color, (x + 2, y + 2, BLOCK_SIZE - 4, BLOCK_SIZE - 4), border_radius=4)

    if game.current_piece and game.state == GameState.PLAY:
        ghost = Piece(game.current_piece.piece_type)
        ghost.shape = [row[:] for row in game.current_piece.shape]
        ghost.row = game.current_piece.row
        ghost.col = game.current_piece.col
        while game.board.is_valid(ghost):
            ghost.row += 1
        ghost.row -= 1
        for r, c in ghost.cells():
            if 0 <= r < BOARD_HEIGHT and 0 <= c < BOARD_WIDTH:
                x = 20 + c * BLOCK_SIZE
                y = 20 + r * BLOCK_SIZE
                pygame.draw.rect(screen, (60, 60, 70), (x + 4, y + 4, BLOCK_SIZE - 8, BLOCK_SIZE - 8), 1, border_radius=4)

    side_x = 20 + BOARD_WIDTH * BLOCK_SIZE + 30

    font = pygame.font.Font(None, 36)
    title = font.render("NEXUS", True, COLORS['text'])
    screen.blit(title, (side_x, 30))
    title2 = font.render("TETRIS", True, (0, 255, 255))
    screen.blit(title2, (side_x, 60))

    font_small = pygame.font.Font(None, 24)
    screen.blit(font_small.render("Score", True, (150, 150, 150)), (side_x, 120))
    screen.blit(font.render(f"{game.score:,}", True, COLORS['text']), (side_x, 140))

    screen.blit(font_small.render("Level", True, (150, 150, 150)), (side_x, 190))
    screen.blit(font.render(f"{game.level}", True, COLORS['text']), (side_x, 210))

    screen.blit(font_small.render("Lines", True, (150, 150, 150)), (side_x, 260))
    screen.blit(font.render(f"{game.lines}", True, COLORS['text']), (side_x, 280))

    ctrl_y = 350
    screen.blit(font_small.render("CONTROLS", True, (150, 150, 150)), (side_x, ctrl_y))
    controls = ["<- -> Move", "v Rotate", "^ Hard", "SPACE Soft", "P Pause", "R Restart"]
    for i, ctrl in enumerate(controls):
        screen.blit(font_small.render(ctrl, True, (100, 100, 100)), (side_x, ctrl_y + 25 + i * 20))

    if game.state == GameState.START:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        font_big = pygame.font.Font(None, 48)
        text = font_big.render("PRESS ENTER", True, COLORS['text'])
        text2 = font_small.render("to start", True, (150, 150, 150))
        screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 - 30))
        screen.blit(text2, (SCREEN_WIDTH // 2 - text2.get_width() // 2, SCREEN_HEIGHT // 2 + 10))

    elif game.state == GameState.PAUSE:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))
        font_big = pygame.font.Font(None, 48)
        text = font_big.render("PAUSED", True, (255, 255, 0))
        screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2))

    elif game.state == GameState.GAME_OVER:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        font_big = pygame.font.Font(None, 48)
        text = font_big.render("GAME OVER", True, (255, 0, 0))
        text2 = font_small.render(f"Score: {game.score:,}", True, COLORS['text'])
        text3 = font_small.render("Press R to restart", True, (150, 150, 150))
        screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 - 40))
        screen.blit(text2, (SCREEN_WIDTH // 2 - text2.get_width() // 2, SCREEN_HEIGHT // 2 + 10))
        screen.blit(text3, (SCREEN_WIDTH // 2 - text3.get_width() // 2, SCREEN_HEIGHT // 2 + 40))

    pygame.display.flip()

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("NexusTetris")
    clock = pygame.time.Clock()
    game = TetrisGame()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if game.state == GameState.START:
                    if event.key == pygame.K_RETURN:
                        game.start()
                elif game.state == GameState.PLAY:
                    if event.key == pygame.K_LEFT:
                        game.move(0, -1)
                    elif event.key == pygame.K_RIGHT:
                        game.move(0, 1)
                    elif event.key == pygame.K_UP:
                        game.drop()
                        game.score += 1
                    elif event.key == pygame.K_DOWN:
                        game.hard_drop()
                    elif event.key == pygame.K_SPACE:
                        game.rotate()
                    elif event.key == pygame.K_p:
                        game.state = GameState.PAUSE
                    elif event.key == pygame.K_r:
                        game.start()
                elif game.state == GameState.PAUSE:
                    if event.key == pygame.K_p:
                        game.state = GameState.PLAY
                elif game.state == GameState.GAME_OVER:
                    if event.key == pygame.K_r:
                        game.start()

        game.tick()
        draw_game(screen, game)
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()