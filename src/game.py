
import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, SNAKE_SPEED, BLACK


class Game:

    def __init__(self):
        # Инициализация библиотеки Pygame
        pygame.init()

  
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.running = False

    def run(self):
        self.running = True

        while self.running:
            for event in pygame.event.get():
                # Закрытие окна по кнопке "X"
                if event.type == pygame.QUIT:
                    self.running = False

            # Очистка экрана чёрным цветом
            self.screen.fill(BLACK)

            # Обновление экрана
            pygame.display.flip()

            # Задержка до следующего кадра
            self.clock.tick(SNAKE_SPEED)

        # Завершение работы Pygame
        pygame.quit()
