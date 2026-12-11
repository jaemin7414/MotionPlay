import math

def point_to_segment_distance(px, py, x1, y1, x2, y2):
    """점 (px, py)와 선 (x1, y1)-(x2, y2) 사이 최단 거리 계산"""
    dx = x2 - x1
    dy = y2 - y1
    seg_len_sq = dx * dx + dy * dy
    if seg_len_sq == 0:
        return math.hypot(px - x1, py - y1)

    t = ((px - x1) * dx + (py - y1) * dy) / seg_len_sq
    t = max(0.0, min(1.0, t))
    proj_x = x1 + t * dx
    proj_y = y1 + t * dy
    return math.hypot(px - proj_x, py - proj_y)

def check_fruit_slice(fruit, prev_pos, curr_pos):
    """과일이 검지 이동 궤적 또는 현재 위치에 닿아 잘렸는지 판정"""
    if fruit.sliced or curr_pos is None:
        return False

    cx, cy = curr_pos
    # 현재 검지 끝이 과일 안에 있는지 확인
    if math.hypot(cx - fruit.x, cy - fruit.y) <= fruit.radius:
        return True

    # 이전 좌표가 있다면 이전 위치 -> 현재 위치 선분과 과일 중심 거리 확인
    if prev_pos is not None:
        px, py = prev_pos
        dist = point_to_segment_distance(fruit.x, fruit.y, px, py, cx, cy)
        if dist <= fruit.radius:
            return True

    return False