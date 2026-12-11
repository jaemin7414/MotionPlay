import pygame
from .collision import check_fruit_slice
from .fruit import Fruit


class SliceGame:
    def __init__(self, width=800, height=600, fps=60):
        self.width = width
        self.height = height
        self.fps = fps
        self.score = 0
        self.fruits = []
        self.spawn_timer = 0
        self.prev_index_pos = None
        self.game_over = False

    def reset(self):
        self.score = 0
        self.fruits = []
        self.spawn_timer = 0
        self.prev_index_pos = None
        self.game_over = False

    def update(self, index_tip):
        """
        화면 크기 기준 (x, y) 튜플 또는 손이 안 보일 때 None 리턴
        """
        if self.game_over:
            self.prev_index_pos = None
            return

        # 손이 안 보이면 이전 좌표 초기화 (화면 튐 방지)
        if index_tip is None:
            self.prev_index_pos = None
        else:
            curr_pos = (int(index_tip[0]), int(index_tip[1]))

            for fruit in self.fruits:
                if check_fruit_slice(fruit, self.prev_index_pos, curr_pos):
                    fruit.sliced = True
                    self.score += 1

            self.prev_index_pos = curr_pos

        # 과일 생성
        self.spawn_timer += 1
        if self.spawn_timer >= 45:
            self.spawn_timer = 0
            self.fruits.append(Fruit(self.width, self.height))

        # 과일 이동 및 화면 아래로 벗어난 과일 확인
        remaining_fruits = []
        for fruit in self.fruits:
            fruit.update()
            if fruit.is_off_screen():
                # 놓치면 게임 오버
                if not fruit.sliced:
                    self.game_over = True
            else:
                remaining_fruits.append(fruit)

        self.fruits = remaining_fruits

    def draw(self, surface):
        surface.fill((25, 28, 36))

        for fruit in self.fruits:
            fruit.draw(surface)

        if self.prev_index_pos is not None and not self.game_over:
            pygame.draw.circle(surface, (0, 255, 180), self.prev_index_pos, 8)

        font = pygame.font.SysFont(None, 36)
        score_text = font.render(f"Score: {self.score}", True, (255, 255, 255))
        surface.blit(score_text, (20, 20))

        if self.game_over:
            over_font = pygame.font.SysFont(None, 64)
            over_text = over_font.render("GAME OVER", True, (255, 80, 80))
            hint_text = font.render("Press R to Restart", True, (220, 220, 220))

            over_rect = over_text.get_rect(center=(self.width // 2, self.height // 2 - 20))
            hint_rect = hint_text.get_rect(center=(self.width // 2, self.height // 2 + 30))
            surface.blit(over_text, over_rect)
            surface.blit(hint_text, hint_rect)


def run_standalone():
    """단독 테스트 때 사용"""
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Slice Game Test")
    clock = pygame.time.Clock()

    game = SliceGame(800, 600, 60)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                game.reset()

        mouse_buttons = pygame.mouse.get_pressed()
        tip = pygame.mouse.get_pos() if mouse_buttons[0] else None

        game.update(tip)
        game.draw(screen)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    run_standalone()