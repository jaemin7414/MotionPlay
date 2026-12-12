import cv2
from motion.hand_detector import create_hand_detector, detect_index_tip

camera = cv2.VideoCapture(0)

try:
    with create_hand_detector() as detector:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("웹캠 화면을 읽지 못했습니다.")
                break

            frame = cv2.flip(frame, 1)
            tip = detect_index_tip(detector, frame)

            if tip is not None:
                height, width = frame.shape[:2]
                x = int(tip[0] * width)
                y = int(tip[1] * height)
                cv2.circle(frame, (x, y), 9, (0, 255, 0), -1)

            cv2.imshow("Hand Tracking", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
finally:
    camera.release()
    cv2.destroyAllWindows()