# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

# height, width
m, n = map(int, input().split())
dir = [[1,0],[-1,0],[0,1],[0,-1]]
mp = [list(input().strip()) for _ in range(m)]
answer = 1

for i in range(m):
    for j in range(n):
        if mp[i][j] == 'W':
            for d in dir:
                dx = j + d[0]
                dy = i + d[1]
                
                if 0 <= dx < n and 0 <= dy < m:
                    if mp[dy][dx] == 'S':
                        answer = 0 
                        print(answer)
                        break
                    elif mp[dy][dx] == '.':
                        mp[dy][dx] = 'D'

if answer != 0:
    print(answer)
    for i in mp:
        print("".join(i))