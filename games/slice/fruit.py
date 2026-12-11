import random
import pygame


class Fruit:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.radius = random.randint(24, 36)
        self.x = random.randint(self.radius + 20, max(self.radius + 21, screen_width - self.radius - 20))
        self.y = -self.radius
        self.speed_y = random.uniform(3.5, 6.5)
        self.color = random.choice([
            (235, 64, 52),   # 빨강(사과)
            (255, 193, 7),   # 노랑(레몬)
            (76, 175, 80),   # 초록(청사과)
        ])
        self.sliced = False

    def update(self):
        self.y += self.speed_y

    def is_off_screen(self):
        return self.y - self.radius > self.screen_height

    def draw(self, surface):
        if self.sliced:
            # 잘린 뒤 반쪽처럼 살짝 벌어진 원 표시
            pygame.draw.circle(surface, self.color, (int(self.x - 8), int(self.y)), max(8, self.radius // 2), 2)
            pygame.draw.circle(surface, self.color, (int(self.x + 8), int(self.y)), max(8, self.radius // 2), 2)
        else:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)