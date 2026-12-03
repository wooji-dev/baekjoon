# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

num, award = map(int, input().split())
score = list(map(int, input().split()))
score.sort(reverse = True)

print(score[award - 1])