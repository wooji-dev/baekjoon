# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline
from collections import deque

num, bridge_len, weight = map(int, input().split())
trucks = deque(list(map(int, input().split())))
bridge = deque([0] * bridge_len)
time = 0

while True:
    if sum(bridge) == 0 and len(trucks) == 0:
        break
        
    time += 1
    bridge.popleft()
    
    if len(trucks) > 0:
        cur = trucks.popleft()
        if sum(bridge) + cur <= weight:        
            bridge.append(cur)
        else:
            trucks.appendleft(cur)
            bridge.append(0)
    else:
        bridge.append(0)

print(time)