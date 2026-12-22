# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def solution():
    num = int(input())
    ans = set(["ChongChong"])
    
    for i in range(num):
        a, b = input().split()
        
        if a in ans:
            ans.add(b)
        if b in ans:
            ans.add(a)
    
    return len(ans)
    
print(solution())