"""Select and run the MotionPlay webcam minigames."""

from pathlib import Path

import cv2
import pygame

from games.dodge.game import DodgeGame, WIDTH, HEIGHT
from motion.gesture import GestureController
from motion.pose_detector import create_pose_detector, detect_pose
from play_slice import main as play_slice


def choose_game():
    pygame.init()
    try:
        screen = pygame.display.set_mode((640, 480))
        pygame.display.set_caption("MotionPlay")
        title = pygame.font.Font(None, 70)
        font = pygame.font.Font(None, 34)
        lines = [
            (title.render("MotionPlay", True, (248, 250, 252)), 135),
            (font.render("1  Dodge", True, (96, 226, 255)), 225),
            (font.render("2  Fruit Slice", True, (114, 246, 160)), 275),
            (font.render("Q / Esc  Quit", True, (172, 185, 203)), 355),
        ]
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        return None
                    if event.key == pygame.K_1:
                        return "dodge"
                    if event.key == pygame.K_2:
                        return "slice"
            screen.fill((19, 27, 40))
            for line, y in lines:
                screen.blit(line, line.get_rect(center=(320, y)))
            pygame.display.flip()
            clock.tick(30)
    finally:
        pygame.quit()


def play_dodge():
    pygame.init()
    camera = None
    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("MotionPlay - Dodge")
        clock = pygame.time.Clock()
        camera = cv2.VideoCapture(0)
        if not camera.isOpened():
            raise SystemExit("웹캠을 열 수 없습니다. 다른 카메라 앱을 닫고 다시 실행하세요.")

        with create_pose_detector() as detector:
            gestures = GestureController()

            def input_source():
                ok, frame = camera.read()
                if not ok:
                    raise SystemExit("웹캠 화면을 읽을 수 없습니다.")
                result = detect_pose(detector, cv2.flip(frame, 1))
                return gestures.update(result)

            game = DodgeGame(input_source=input_source)
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            return True
                        if event.key == pygame.K_q:
                            return False
                        if event.key == pygame.K_r:
                            game.reset()
                            gestures = GestureController()
                game.update()
                game.draw(screen)
                pygame.display.flip()
                clock.tick(60)
    finally:
        if camera is not None:
            camera.release()
        pygame.quit()


def main():
    models = {"dodge": "pose_landmarker_lite.task", "slice": "hand_landmarker.task"}
    while True:
        choice = choose_game()
        if choice is None:
            return
        model = Path(__file__).resolve().with_name(models[choice])
        if not model.is_file():
            raise SystemExit(f"{model.name} 파일을 main.py 옆에 두세요. 다운로드 링크는 README에 있습니다.")
        if not (play_dodge() if choice == "dodge" else play_slice()):
            return


if __name__ == "__main__":
    main()
