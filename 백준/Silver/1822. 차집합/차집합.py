# 입력부터 출력까지 직접 작성해 보세요.
import sys, heapq
input = sys.stdin.readline

def solution():
    num_a, num_b = map(int, input().split())
    a = set(map(int, input().split()))
    b = set(map(int, input().split()))
    answer = list(a - b)
    
    answer.sort()
    
    print(len(answer))
    if len(answer) != 0:
        answer = map(str, answer)
        print(" ".join(answer))
        
solution()