import pygame
from config import CELL_SIZE
class Snake:
    def __init__(self):
        # Начальная позиция змейки из 3-х сегментов (голова в точке 100, 100)
        self.body = [
            [100 - CELL_SIZE, 100],
            [100 - (2 * CELL_SIZE), 100],
        ]
        # Начальный вектор движения: направо (по оси X смещение на 1 ячейку, по Y - 0)
        self.direction = [CELL_SIZE, 0]
    def change_direction(self, new_dir):
        # Запрещаем разворот в противоположную сторону (в себя)
        if new_dir[0] * -1 != self.direction[0] or new_dir[1] * -1 != self.direction[1]:
            self.direction = new_dir
    def move(self, grow=False):
        # Вычисляем новые координаты головы
        new_head = [self.body[0][0] + self.direction[0], self.body[0][1] + self.direction[1]]
        # Добавляем новую голову вперед
        self.body.insert(0, new_head)
        # Если еду не съели, удаляем хвостовой сегмент
        if not grow:
            self.body.pop()
    def check_collision(self, width, height):
        head = self.body[0]
        # 1. Проверка столкновения с границами экрана
        if head[0] < 0 or head[0] >= width or head[1] < 0 or head[1] >= height:
            return True
        # 2. Проверка столкновения с собственным телом (начиная со 2-го сегмента)
        if head in self.body[1:]:
            return True
        return False
    def draw(self, screen):
        # Отрисовка каждого сегмента змейки зеленым цветом
        for segment in self.body:
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(segment[0], segment[1], CELL_SIZE,
CELL_SIZE))