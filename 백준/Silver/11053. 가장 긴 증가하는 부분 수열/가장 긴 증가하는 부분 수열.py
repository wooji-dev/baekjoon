# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def solution():
    num = int(input())
    arr = list(map(int, input().split()))
    
    dp = [1 for _ in range(num)]
    
    for i in range(1, num):
        ans = []
        for j in range(i):
            if arr[j] < arr[i]:
                ans.append(dp[j] + 1)
        if len(ans) > 0:
            dp[i] = max(ans)
        
    return max(dp)
    
    
print(solution())