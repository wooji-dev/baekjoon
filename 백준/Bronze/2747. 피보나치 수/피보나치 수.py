# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

num = int(input())
prev = 0
cur = 1

for i in range(2, num + 1):
    flag = cur
    cur = cur + prev
    prev = flag
    
print(cur)