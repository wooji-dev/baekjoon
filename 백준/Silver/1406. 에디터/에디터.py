# 입력부터 출력까지 직접 작성해 보세요.
import sys
from collections import deque
input = sys.stdin.readline

def solution():
    left_s = deque(input().strip())
    right_s = deque([])
    num = int(input())
    
    for i in range(num):
        order = list(input().split())
        
        if len(order) != 1 and order[0] == 'P':
            left_s.append(order[1])
        else: 
            if order[0] == 'L' and len(left_s) > 0:
                c = left_s.pop()
                right_s.appendleft(c)
            elif order[0] == 'D' and len(right_s) > 0:
                c = right_s.popleft()
                left_s.append(c)
            elif order[0] == 'B' and len(left_s) > 0:
                left_s.pop()
                  
    return "".join(left_s) + "".join(right_s)
    
print(solution())