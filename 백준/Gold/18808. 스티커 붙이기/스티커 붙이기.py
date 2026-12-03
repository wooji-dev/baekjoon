import sys
from collections import deque

input = sys.stdin.readline


def check_pos(x, y, map_, sticker):
    n = len(sticker)
    m = len(sticker[0])

    for i in range(n):
        for j in range(m):
            if sticker[i][j] == 1 and map_[y + i][x + j] == 1:
                return False  # 하나라도 겹치면 즉시 False 반환
    return True


def stick_sticker(x, y, map_, sticker):
    n = len(sticker)
    m = len(sticker[0])

    for i in range(n):
        for j in range(m):
            if sticker[i][j] == 1:
                map_[y + i][x + j] = 1


def rotate_sticker(sticker):
    n = len(sticker)
    m = len(sticker[0])
    new_stickers = []

    for i in range(m):
        new_sticker = []
        for j in range(n - 1, -1, -1):
            new_sticker.append(sticker[j][i])
        new_stickers.append(new_sticker)

    return new_stickers


# 스티커 1개를 노트북에 붙이는 함수 (성공하면 return으로 모든 반복문 즉시 탈출)
def attach_one_sticker(laptop, sticker):
    lap_n = len(laptop)
    lap_m = len(laptop[0])

    for _ in range(4):  # 0도, 90도, 180도, 270도 순서대로 시도
        height = len(sticker)
        width = len(sticker[0])

        for i in range(lap_n - height + 1):
            for j in range(lap_m - width + 1):
                if check_pos(j, i, laptop, sticker):
                    stick_sticker(j, i, laptop, sticker)
                    return  # 붙였으면 함수 종료 (이중 for문 + 회전 루프 한 번에 탈출)

        sticker = rotate_sticker(sticker)


lap_n, lap_m, k = map(int, input().split())
laptop = [[0] * lap_m for _ in range(lap_n)]
stickers = deque()

for _ in range(k):
    n, m = map(int, input().split())
    sticker = [list(map(int, input().split())) for _ in range(n)]
    stickers.append(sticker)

while stickers:
    cur = stickers.popleft()
    attach_one_sticker(laptop, cur)

# 최종 붙은 칸 수 출력
ans = sum(sum(row) for row in laptop)
print(ans)
