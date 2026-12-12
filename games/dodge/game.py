import pygame
from .player import Player
from .obstacle import ObstacleManager

WIDTH, HEIGHT = 640, 480


class DodgeGame:
    def __init__(self, input_source=None):
        # input_source: 호출하면 (move, jump)를 돌려주는 함수
        # None이면 키보드(←/→/Space)로 동작 (단독 테스트용)
        self.input_source = input_source
        self.reset()

    def reset(self):
        self.player = Player(WIDTH, HEIGHT)
        self.obstacles = ObstacleManager(WIDTH, HEIGHT)
        self.score = 0
        self.game_over = False

    def _read_input(self):
        if self.input_source is None:
            keys = pygame.key.get_pressed()
            move = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
            return move, bool(keys[pygame.K_SPACE])
        return self.input_source()

    def update(self):
        if self.game_over:
            return
        move, jump = self._read_input()
        self.player.update(move, jump)
        dodged = self.obstacles.update(self.score)
        self.score += dodged * 10
        if self.obstacles.collides_with(self.player.rect):
            self.game_over = True

    def draw(self, screen):
        screen.fill((20, 20, 30))
        # 바닥선
        pygame.draw.line(screen, (90, 90, 110), (0, HEIGHT - 50), (WIDTH, HEIGHT - 50), 2)
        self.player.draw(screen)
        self.obstacles.draw(screen)
        font = pygame.font.SysFont(None, 32)
        screen.blit(font.render(f"Score: {self.score}", True, (255, 255, 255)), (10, 10))
        if self.game_over:
            screen.blit(font.render("GAME OVER - Press R", True, (255, 255, 0)),
                        (WIDTH // 2 - 120, HEIGHT // 2))


def run(input_source=None):
    """MotionPlay 메뉴에서 호출. 종료 시 점수를 반환"""
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge")
    clock = pygame.time.Clock()
    game = DodgeGame(input_source)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game.reset()
                elif event.key == pygame.K_ESCAPE:   # 메뉴로 돌아가기
                    running = False
        game.update()
        game.draw(screen)
        pygame.display.flip()
        clock.tick(60)
    return game.score


if __name__ == "__main__":
    run()