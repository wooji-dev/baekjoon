# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline
from collections import deque

compts = int(input())
len_ = int(input())

arr = [[] for _ in range(compts + 1)]
visited = [False] * (compts + 1)
answer = -1

for i in range(len_):
    a, b = map(int, input().split())
    arr[a].append(b)
    arr[b].append(a)

visited[1] = True
dq = deque(arr[1])

while dq:
    cur = dq.popleft()
    visited[cur] = True
    
    for i in arr[cur]:        
        if len(arr[i]) > 0 and not visited[i]:
            visited[i] = True
            dq.append(i)

for i in visited:
    if i == True:
        answer += 1
          
print(answer)        