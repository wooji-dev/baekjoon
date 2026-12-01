# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

num = int(input())
arr = list(map(int, input().split()))
flag = 0
answer = 0

for i in range(num):
    if arr[i] == 0:
        flag = 0
    else:
        answer += (arr[i] + flag)
        flag += 1

print(answer)