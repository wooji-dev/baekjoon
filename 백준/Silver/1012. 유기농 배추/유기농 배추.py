# 입력부터 출력까지 직접 작성해 보세요.
# 베추 지도 만들기
# DFS로 개수 출력 

import sys
input = sys.stdin.readline

num = int(input())
direction = [[1,0],[-1,0],[0,1],[0,-1]]

# test case
for i in range(num):
    m, n, k = map(int, input().split())
    map_cab = [[0] * m for _ in range(n)]
    visited = [[False] * m for _ in range(n)]
    answer = 0
    
    # dfs
    def dfs(x, y):
        stack = [(x, y)] 
        visited[y][x] = True
        
        while stack:
            x, y = stack.pop()

            for i in direction:
                dx = x + i[0]
                dy = y + i[1]
            
                if dx > -1 and dy > -1 and dx < m and dy < n and not visited[dy][dx] and map_cab[dy][dx] == 1:
                    visited[dy][dx] = True
                    stack.append((dx, dy))
    
    # set location of cabbage
    for i in range(k):
        x, y = map(int, input().split())
        map_cab[y][x] = 1
    
    for i in range(n):
        for j in range(m):
            if map_cab[i][j] == 1 and not visited[i][j]:
                answer += 1
                dfs(j, i)
    
    print(answer)
        