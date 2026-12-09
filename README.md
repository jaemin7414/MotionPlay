# MotionPlay

## 웹캠 모션 입력 테스트 (Windows)

Python 3.12와 웹캠이 필요합니다. PowerShell에서 아래 명령으로 의존성을 설치합니다.

```powershell
py -3.12 -m pip install opencv-python mediapipe
```

아래 두 모델을 받아 저장소 최상단(테스트 스크립트와 같은 폴더)에 둡니다.

- [MediaPipe Pose Landmarker Lite](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task)
- [MediaPipe Hand Landmarker](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task)

```powershell
py -3.12 -u .\motion_test.py
py -3.12 -u .\hand_test.py
```

웹캠을 함께 사용하므로 하나씩 실행합니다. 창을 선택한 상태에서 `q`를 누르면 종료됩니다.

- 피하기 게임: `GestureController.update(result)`는 `(move, jump)`를 반환합니다. `move`는 좌/정지/우에 각각 `-1/0/1`이고 `jump`는 양손을 들어 올릴 때 한 프레임만 `True`입니다.
- 과일 자르기 게임: `detect_index_tip(detector, frame)`은 화면 너비·높이 기준 검지 끝 좌표 `(x, y)`를 반환합니다. 손을 놓치면 `None`을 반환하므로 이전 좌표를 초기화하세요.
