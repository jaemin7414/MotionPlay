class GestureController:
    def __init__(self):
        self.neutral_x = None
        self.jump_ready = True

    def update(self, result):
        if not result.pose_landmarks:
            return 0, False

        points = result.pose_landmarks[0]
        left_shoulder, right_shoulder = points[11], points[12]
        left_wrist, right_wrist = points[15], points[16]

        if min(left_shoulder.visibility, right_shoulder.visibility) < 0.5:
            return 0, False

        center_x = (left_shoulder.x + right_shoulder.x) / 2
        if self.neutral_x is None:
            self.neutral_x = center_x

        offset = center_x - self.neutral_x
        move = -1 if offset < -0.08 else 1 if offset > 0.08 else 0

        if min(left_wrist.visibility, right_wrist.visibility) < 0.5:
            return move, False

        hands_up = (
            left_wrist.y < left_shoulder.y
            and right_wrist.y < right_shoulder.y
        )
        hands_down = (
            left_wrist.y > left_shoulder.y + 0.03
            and right_wrist.y > right_shoulder.y + 0.03
        )

        if hands_down:
            self.jump_ready = True
        elif hands_up and self.jump_ready:
            self.jump_ready = False
            return move, True

        return move, False