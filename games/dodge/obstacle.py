import random
import pygame


class Obstacle:
    """위에서 떨어지는 장애물 (좌우 이동으로 피하기)"""

    def __init__(self, screen_w, speed):
        self.size = random.randint(20, 50)
        self.x = random.randint(0, screen_w - self.size)
        self.y = -self.size
        self.speed = speed

    def update(self):
        self.y += self.speed

    def is_off_screen(self, screen_h):
        return self.y > screen_h

    @property
    def rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 90, 90), self.rect)


class GroundObstacle:
    """바닥을 따라 오른쪽에서 왼쪽으로 굴러오는 장애물 (점프로 넘기)"""

    def __init__(self, screen_w, screen_h, speed):
        self.size = 30
        self.x = screen_w
        self.y = screen_h - 50 - self.size
        self.speed = speed

    def update(self):
        self.x -= self.speed

    def is_off_screen(self, screen_h=None):
        return self.x < -self.size

    @property
    def rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 170, 60), self.rect)


class ObstacleManager:
    """장애물 생성/이동/제거를 담당"""

    def __init__(self, screen_w, screen_h):
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.obstacles = []
        self.timer = 0
        self.ground_timer = 0

    def update(self, score):
        """화면 밖으로 나간(피한) 장애물 수를 반환"""
        speed = 3 + score / 200
        interval = max(15, 45 - score // 100)

        self.timer += 1
        if self.timer > interval:
            self.obstacles.append(Obstacle(self.screen_w, speed))
            self.timer = 0

        # 바닥 장애물은 더 드물게
        self.ground_timer += 1
        if self.ground_timer > interval * 4:
            self.obstacles.append(GroundObstacle(self.screen_w, self.screen_h, speed + 2))
            self.ground_timer = 0

        dodged = 0
        for ob in self.obstacles[:]:
            ob.update()
            if ob.is_off_screen(self.screen_h):
                self.obstacles.remove(ob)
                dodged += 1
        return dodged

    def collides_with(self, rect):
        return any(ob.rect.colliderect(rect) for ob in self.obstacles)

    def draw(self, screen):
        for ob in self.obstacles:
            ob.draw(screen)