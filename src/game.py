import random
import pygame
from config import *
from massages import *

class GuessNumberGame:
    def __init__(self):
        pygame.init()  
        self.secret_number = 0
        self.attempts = 0
        self.food_position = self.generate_random_food_position()
        print(f"Координаты заспавненной еды: {self.food_position}")
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        
        
        self.clock = pygame.time.Clock()
        self.running = False
        
        
        self.food_pos = self.generate_random_food_position()

    def generate_number(self):
        self.secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)

    def check_guess(self, guess):
        self.attempts += 1
        if guess < self.secret_number:
            return TOO_LOW
        elif guess > self.secret_number:
            return TOO_HIGH
        else:
            return WIN

    def start(self):
        self.generate_number()
        print(WELCOME)
        
        while self.attempts < MAX_ATTEMPTS:
            try:
                user_input = int(input(INPUT_PROMPT))
            except ValueError:
                print(INVALID_INPUT)
                continue
            
            result = self.check_guess(user_input)
            print(result)
            
            if result == WIN:
                return

    def generate_random_food_position(self):
        
        max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
        max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
        
        food_x = random.randint(0, max_cols) * CELL_SIZE
        food_y = random.randint(0, max_rows) * CELL_SIZE
        return (food_x, food_y)

    def run_pygame_loop(self):
        self.running = True
        
        while self.running:
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                # Для проверки: при нажатии пробела еда появится в новом месте
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.food_pos = self.generate_random_food_position()

            
            self.screen.fill(BLACK)

           
            food_rect = pygame.Rect(self.food_pos[0], self.food_pos[1], CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(self.screen, RED, food_rect)

            
            pygame.display.flip()

            
            self.clock.tick(SNAKE_SPEED)

        
        pygame.quit()