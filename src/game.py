import pygame
import random
from config import *


class Game:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.running = False
        self.food_pos = self.generate_random_food_position()
        print("Координаты еды:", self.food_pos)

    def generate_random_food_position(self):
        max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
        max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
        food_x = random.randint(0, max_cols) * CELL_SIZE
        food_y = random.randint(0, max_rows) * CELL_SIZE
        return (food_x, food_y)

    def run(self):
        self.running = True

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.screen.fill(BLACK)
            pygame.draw.rect(
                self.screen,
                RED,
                (self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE),
            )
            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()