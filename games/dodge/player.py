import pygame

PLAYER_W, PLAYER_H = 40, 50
SPEED = 8        # 프레임당 이동 픽셀
GRAVITY = 1.0
JUMP_V = -17     # 점프 높이 약 150px


class Player:
    def __init__(self, screen_w, screen_h):
        self.screen_w = screen_w
        self.ground_y = screen_h - 50 - PLAYER_H
        self.x = screen_w / 2
        self.y = self.ground_y
        self.vy = 0

    @property
    def on_ground(self):
        return self.y >= self.ground_y

    def update(self, move, jump):
        """move: -1/0/1, jump: True면 점프 시작 (공중에서는 무시)"""
        self.x += move * SPEED
        half = PLAYER_W / 2
        self.x = max(half, min(self.screen_w - half, self.x))

        if jump and self.on_ground:
            self.vy = JUMP_V
        self.vy += GRAVITY
        self.y += self.vy
        if self.y >= self.ground_y:
            self.y = self.ground_y
            self.vy = 0

    @property
    def rect(self):
        return pygame.Rect(self.x - PLAYER_W / 2, self.y, PLAYER_W, PLAYER_H)

    def draw(self, screen):
        pygame.draw.rect(screen, (80, 160, 255), self.rect)