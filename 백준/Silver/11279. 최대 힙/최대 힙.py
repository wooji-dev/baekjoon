# 입력부터 출력까지 직접 작성해 보세요.
import sys, heapq
input = sys.stdin.readline
num = int(input())        

def solution(num):
    nums = []
    heapq.heapify(nums)
    
    for i in range(num):
        ord = int(input()) 
        if ord == 0:
            if len(nums) == 0:
                print(0)
            else:
                print(-heapq.heappop(nums))
        else:
            heapq.heappush(nums, -ord)
            
solution(num)