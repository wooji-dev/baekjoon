# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def solution():
    m, n = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.sort()
    
    max = 0
    
    left = 1
    right = 1000000000
    
    while left <= right:
        sum = 0
        
        # 과자 길이
        mid = (left + right) // 2 
        
        for i in arr:
            sum += ( i // mid )

        if sum >= m:
            if (max < mid):
                max = mid;
            left = mid + 1
        else:
            right = mid - 1

    return max
        
print(solution())        