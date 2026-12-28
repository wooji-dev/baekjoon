# 입력부터 출력까지 직접 작성해 보세요.
import sys, heapq
input = sys.stdin.readline

def solution():
    n = int(input())
    crane = list(map(int, input().split()))
    
    m = int(input())
    box = list(map(int, input().split()))
    
    crane.sort(reverse = True)
    box.sort(reverse = True)
    
    if box[0] > crane[0]:
        return -1

    ans = 0
    
    pos = [0] * n
    visited = [False] * m
    count = 0
    
    while count < m:
        for i in range(n):
            for j in range(pos[i], m):
                pos[i] = j + 1
                
                if not visited[j] and box[j] <= crane[i]:
                    visited[j] = True
                    count += 1
                    break
        ans += 1
        
    return ans
    
print(solution())