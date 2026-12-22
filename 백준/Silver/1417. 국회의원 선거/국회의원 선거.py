# 입력부터 출력까지 직접 작성해 보세요.
import sys, heapq
input = sys.stdin.readline

def solution():
    num = int(input())
    
    # only candidate
    if num == 1:
        return 0
    
    target = int(input())
    candidates = []
    for i in range(1, num):
        heapq.heappush(candidates, -int(input()))
    
    cur = -heapq.heappop(candidates)
    
    ans = 0
    
    while target <= cur:
        if target > cur:
            return ans
        
        ans += 1
        target += 1
        cur -= 1
        
        heapq.heappush(candidates, -cur)
        cur = -heapq.heappop(candidates)
    
    return ans
    
print(solution())