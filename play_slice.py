"""Run Fruit Slice with mirrored webcam hand tracking."""

import cv2
import pygame

from games.slice import SliceGame
from motion.hand_detector import create_hand_detector, detect_index_tip


def to_game_pixels(tip, width, height):
    if tip is None:
        return None
    x, y = tip
    return (
        max(0, min(width - 1, int(x * width))),
        max(0, min(height - 1, int(y * height))),
    )


def main():
    pygame.init()
    camera = None
    try:
        game = SliceGame()
        screen = pygame.display.set_mode((game.width, game.height))
        pygame.display.set_caption("MotionPlay - Fruit Slice")
        clock = pygame.time.Clock()

        camera = cv2.VideoCapture(0)
        if not camera.isOpened():
            raise SystemExit("웹캠을 열 수 없습니다. 다른 카메라 앱을 닫고 다시 실행하세요.")

        with create_hand_detector() as detector:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            return True
                        if event.key == pygame.K_q:
                            return False
                        if event.key == pygame.K_r:
                            game.reset()

                ok, frame = camera.read()
                if not ok:
                    raise SystemExit("웹캠 화면을 읽을 수 없습니다.")

                tip = detect_index_tip(detector, cv2.flip(frame, 1))
                game.update(to_game_pixels(tip, game.width, game.height))
                game.draw(screen)
                pygame.display.flip()
                clock.tick(game.fps)
    finally:
        if camera is not None:
            camera.release()
        pygame.quit()


if __name__ == "__main__":
    main()
