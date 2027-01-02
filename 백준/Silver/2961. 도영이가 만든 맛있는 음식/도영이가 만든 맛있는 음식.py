# 입력부터 출력까지 직접 작성해 보세요.
import sys
from itertools import combinations
input = sys.stdin.readline

def solution():
    n = int(input())
    arr = []
    ans = []
    
    if n == 1:
        s, b = map(int, input().split())  
        return abs(s-b)
        
    for i in range(n):
        s, b = map(int, input().split())         
        arr.append((s, b))
        
    for i in range(1, n+1):
        for comb in combinations(arr,i):
            s = 1
            b = 0
            for i in comb:
                s *= i[0]
                b += i[1]
                
            ans.append(abs(s-b))
    return min(ans)
        
print(solution())