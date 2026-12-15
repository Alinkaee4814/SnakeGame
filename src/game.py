import pygame
import random
from config import *
from snake import Snake
import sys


class Game:

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.running = False
        self.snake = Snake()
        self.food_pos = self.generate_random_food_position()
        while list(self.food_pos) in self.snake.body:
            self.food_pos = self.generate_random_food_position()
        print("Координаты еды:", self.food_pos)
        self.score = 0
        self.font = pygame.font.SysFont("Arial", 24)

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
                elif event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_UP, pygame.K_w]:
                        self.snake.change_direction([0, -CELL_SIZE])
                    elif event.key in [pygame.K_DOWN, pygame.K_s]:
                        self.snake.change_direction([0, CELL_SIZE])
                    elif event.key in [pygame.K_LEFT, pygame.K_a]:
                        self.snake.change_direction([-CELL_SIZE, 0])
                    elif event.key in [pygame.K_RIGHT, pygame.K_d]:
                        self.snake.change_direction([CELL_SIZE, 0])

            next_head_x = self.snake.body[0][0] + self.snake.direction[0]
            next_head_y = self.snake.body[0][1] + self.snake.direction[1]
            grow_snake = False
            if [next_head_x, next_head_y] == list(self.food_pos):
                grow_snake = True
                self.score += 1
                self.food_pos = self.generate_random_food_position()
                while list(self.food_pos) in self.snake.body:
                    self.food_pos = self.generate_random_food_position()

            self.snake.move(grow=grow_snake)

            if self.snake.check_collision(SCREEN_WIDTH, SCREEN_HEIGHT):
                print(f"Игра окончена! Вы набрали {self.score} очков.")
                self.running = False

            self.screen.fill((0, 0, 0))
            pygame.draw.rect(
                self.screen,
                (255, 0, 0),
                pygame.Rect(self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE),
            )
            self.snake.draw(self.screen)
            score_surface = self.font.render(f"Очки: {self.score}", True, (255, 255, 255))
            self.screen.blit(score_surface, (10, 10))
            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
        sys.exit()