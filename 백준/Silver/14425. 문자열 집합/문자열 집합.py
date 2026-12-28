# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def solution():
    n, m = map(int, input().split())
    ans = 0
    dic = set([])
    
    for i in range(n):
        dic.add(input().strip())
        
    for i in range(m):
        word = input().strip()
        
        if word in dic:
            ans += 1
        
    return ans
    
print(solution())