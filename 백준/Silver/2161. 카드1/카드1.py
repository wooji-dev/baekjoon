# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline
from collections import deque

num = int(input())
dq = deque([_ for _ in range(1, num+1)])
answer = []

while len(dq) > 1:
    answer.append(str(dq.popleft()))
    dq.append(dq.popleft())

answer.append(str(dq.popleft()))
print(" ".join(answer))