# MotionPlay

웹캠으로 조작하는 미니게임 두 가지가 들어 있습니다.

## 게임 화면

### 메뉴
![MotionPlay 메뉴에서 두 게임 선택](screenshots/menu.png)

### 장애물 피하기
![장애물 피하기 플레이 화면](screenshots/dodge.png)

### 과일 자르기
![과일 자르기 플레이 화면](screenshots/fruit-slice.png)

## 테스트 환경

Windows에서 Python 3.12로 두 게임의 웹캠 동작을 확인했습니다. 아래는 테스트 PC에 설치돼 있던 패키지 버전입니다.

| 패키지 | 설치된 버전 |
| --- | --- |
| `mediapipe` | `1.3.0` |
| `opencv-python` | `4.12.0.88` |
| `opencv-contrib-python` | `5.1.0.95` |
| `pygame` | `2.6.1` |

테스트 PC에는 OpenCV 패키지 두 종류가 함께 설치돼 있었습니다. 위 표는 설치 내역이며, 두 패키지를 함께 설치하라는 뜻은 아닙니다.

## 통합 실행 (Windows, Python 3.12)

1. PowerShell에서 `py -3.12 -m pip install opencv-python mediapipe pygame`을 실행합니다.
2. [자세 인식 모델](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task)과 [손 인식 모델](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task)을 `main.py` 옆에 저장합니다.
3. `py -3.12 .\main.py`를 실행하고 게임을 선택합니다.

- **1: 장애물 피하기**. 시작할 때 카메라 가운데에 서세요. 몸을 좌우로 움직이면 캐릭터가 이동하고 양손을 올리면 점프합니다. `R`로 다시 시작하면 가운데 위치도 다시 잡습니다.
- **2: 과일 자르기**. 검지를 움직여 과일 위로 지나가면 잘립니다.
- 게임 중 `R`: 다시 시작, `Esc`: 메뉴, `Q`: 종료.

## 웹캠으로 과일 자르기 (Windows)

PowerShell에서 아래 패키지를 설치하고, [손 인식 모델](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task)을 `play_slice.py` 옆에 `hand_landmarker.task`라는 이름으로 저장합니다. 이 게임에는 자세 인식 모델이 필요하지 않습니다.

```powershell
py -3.12 -m pip install opencv-python mediapipe pygame
py -3.12 .\play_slice.py
```

웹캠 앞에서 검지를 움직이면 게임 화면의 초록색 점이 따라옵니다. 과일 위로 검지를 지나가게 하면 과일이 잘립니다. `R`은 다시 시작, `Q` 또는 `Esc`는 종료입니다. 통합 메뉴에서 실행한 경우 `Esc`는 메뉴로 돌아갑니다. 카메라 테스트 창이 이미 열려 있으면 닫고 실행하세요.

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
