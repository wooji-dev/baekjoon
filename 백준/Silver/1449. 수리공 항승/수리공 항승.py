# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def solution():
    n, l = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.sort()
    
    ans = 0
    
    if l == 1:
        ans = n
        return ans
    
    cur = 0    
    for i in arr:
        if cur <= i - 0.5:
            ans += 1
            cur = i - 0.5 + l
            
    return ans
    
print(solution())