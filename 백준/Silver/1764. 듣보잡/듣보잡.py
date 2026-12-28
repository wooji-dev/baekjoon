# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def solution():
    n, m = map(int, input().split())
    s1 = set([])
    s2 = set([])
    
    for i in range(n):
        s1.add(input().strip())
        
    for i in range(m):
        s2.add(input().strip())
        
    s3 = s1 & s2
    s3 = sorted(s3)
    
    print(len(s3))
    
    if len(s3) > 0:
        for i in s3:
            print(i)

solution()