# 입력부터 출력까지 직접 작성해 보세요.
import sys, heapq
input = sys.stdin.readline

def solution():
    n, k = map(int, input().split())
    sum = 0
    
    jams = [tuple(map(int, input().split())) for _ in range(n)]
    jams.sort()
    
    bags = [ int(input()) for _ in range(k) ]
    bags.sort()
     
    option = []
    idx = 0
    
    for i in bags:
        while idx < n and jams[idx][0] <= i:
            heapq.heappush(option, -jams[idx][1])
            idx += 1
                       
        if option:
            sum += -heapq.heappop(option)
            
    return sum
    
print(solution())
