# 입력부터 출력까지 직접 작성해 보세요.
import sys, heapq
input = sys.stdin.readline

def solution():
    num = int(input())
    arr = []
    
    for i in range(num):
        k = list(map(int, input().split()))
        for j in k:
            if len(arr) >= num:
                if j > arr[0]:
                    heapq.heappop(arr)
                    heapq.heappush(arr,j)
            else:
                heapq.heappush(arr,j)    
    
    return arr[0]
print(solution())        