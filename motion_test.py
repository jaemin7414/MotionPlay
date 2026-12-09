from motion.gesture import GestureController
import cv2
from motion.pose_detector import create_pose_detector, detect_pose
camera = cv2.VideoCapture(0)

try:
    with create_pose_detector() as pose:
        gestures = GestureController()
        jump_count = 0
        while True:
            ok, frame = camera.read()
            if not ok:
                print("웹캠 화면을 읽지 못했습니다.")
                break

            frame = cv2.flip(frame, 1)  # 거울처럼 좌우 반전
            result = detect_pose(pose, frame)

            if result.pose_landmarks:
                landmarks = result.pose_landmarks[0]
                height, width = frame.shape[:2]

                for i in (11, 12):  # 양쪽 어깨 번호
                    shoulder = landmarks[i]
                    if shoulder.visibility >= 0.5:
                        x = int(shoulder.x * width)
                        y = int(shoulder.y * height)
                        cv2.circle(frame, (x, y), 8, (0, 255, 0), -1)

            move, jump = gestures.update(result)
            direction = {-1: "LEFT", 0: "CENTER", 1: "RIGHT"}[move]
            if jump:
                jump_count += 1

            label = f"{direction} | move: {move} | jumps: {jump_count}"
            cv2.putText(frame, label, (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.imshow("Shoulder Tracking", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
finally:
    camera.release()
    cv2.destroyAllWindows()