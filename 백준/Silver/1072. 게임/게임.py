# 입력부터 출력까지 직접 작성해 보세요.
import sys, math
input = sys.stdin.readline

X, Y = map(int, input().split())

def solution(X,Y):
    Z = Y * 100 // X
    
    left = 1
    right = X
    answer = -1
    
    while left <= right:
        mid = (left + right) // 2
        cur = (Y + mid) * 100 // (X + mid)
        
        if cur > Z:
            answer = mid
            right = mid - 1
        else:
            left = mid + 1
            
    return answer
        
print(solution(X,Y))