# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline
from collections import deque

def solution():
    m = int(input())
    fish = [list(map(int, input().split())) for _ in range(m)]
    sum_ = 0
    
    for i in range(m):
        sum_ += sum(fish[i]) 
        for j in range(m):
            if fish[i][j] == 9:
                y, x = i, j
                fish[i][j] = 0
    
    if sum_ == 9:
        return 0
        
    size = 2
    ans = 0
    eat_count = 0
    dir = [(0,1), (-1,0), (1,0), (0,-1)]
    
    while True:
        dq = deque([(x, y, 0)])
        visited = [[False] * m for _ in range(m)]
        visited[y][x] = True
        candidates = []
        
        while dq:
            cur_x, cur_y, dist = dq.popleft()
            
            for i in dir:
                dx = cur_x + i[0]
                dy = cur_y + i[1]
                
                if 0 <= dx < m and 0 <= dy < m and not visited[dy][dx] and fish[dy][dx] <= size:
                    visited[dy][dx] = True
                    dq.append((dx, dy, dist + 1))
                    if 0 < fish[dy][dx] < size :
                        candidates.append((dist + 1, dy, dx)) 
                        
        if not candidates:
            break

        dist, y, x = min(candidates)
        ans += dist
        eat_count += 1
        if eat_count == size:
            size += 1
            eat_count = 0
        fish[y][x] = 0
    
    return ans
    
print(solution())