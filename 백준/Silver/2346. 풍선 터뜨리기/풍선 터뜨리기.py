# 입력부터 출력까지 직접 작성해 보세요.
import sys
from collections import deque
input = sys.stdin.readline

def solution():
    num = int(input())
    balls = deque([_ for _ in range(1, num+1)])
    orders = list(map(int, input().split()))
    
    answer = []    
    
    while len(balls) > 0:
        ans = balls.popleft()
        order = orders[ans - 1]
        
        if order > 0:
            balls.rotate(-(order-1))
        else:
            balls.rotate(-order)
        
        answer.append(ans)
    
    answer = map(str, answer)
    return " ".join(answer)
    

print(solution())