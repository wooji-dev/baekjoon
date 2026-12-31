# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def cnt_bomb(x,y,n,m):
    cnt = 0
    dir_x = [0,0,-1,1,-1,1,-1,1]
    dir_y = [-1,1,0,0,-1,1,1,-1]
    
    for i in range(8):
        dx = x+dir_x[i]
        dy = y+dir_y[i]
        if 0<=dx<n and 0<=dy<n and m[dy][dx] != '.':
            cnt += int(m[dy][dx])
    if cnt >= 10:
        return 'M'
    return str(cnt)

def solution():
    n = int(input())
    m = [ list(input().strip()) for _ in range(n)]
    
    for i in range(n):
        ans = ''
        for j in range(n):
            if m[i][j] == '.':
                ans += cnt_bomb(j,i,n,m)
            else:
                ans += '*'
        print(ans)
        
solution()