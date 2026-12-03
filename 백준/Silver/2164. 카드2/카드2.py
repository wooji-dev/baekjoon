# 입력부터 출력까지 직접 작성해 보세요.
import sys
from collections import deque
input = sys.stdin.readline

n = int(input())

if n == 1:
    print(n)
else:
    dq = deque([i + 1 for i in range(n)])
    
    while(len(dq) > 1):
        dq.popleft()
        k = dq.popleft()
        dq.append(k)
        
    print(dq[0])
    