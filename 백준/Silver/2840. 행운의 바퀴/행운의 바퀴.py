# 입력부터 출력까지 직접 작성해 보세요.
import sys
from collections import deque
input = sys.stdin.readline

def solution():
    n, k = map(int, input().split())
    ans = [0] * n
    idx = 0
    s = 0
    
    for i in range(k):
        cnt, w = input().split()
        cnt = int(cnt)
        s += int(cnt)       
        idx = (idx + cnt) % n
        
        if ans[idx] == w:
            continue
        if ans[idx] != 0 or w in ans:
            return '!'
            
        ans[idx] = w
            
    ans = deque(ans)
    ans.rotate(n - (s%n) - 1)
    ans.reverse()
    ans = deque(map(lambda x: '?' if x == 0 else x, ans))

    return ''.join(ans)

print(solution())    