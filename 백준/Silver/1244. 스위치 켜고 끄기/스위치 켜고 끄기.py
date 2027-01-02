# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def boy(arr, num):
    for i in range(num - 1, len(arr), num):
        arr[i] ^= 1 
    return arr

def girl(arr, num):
    left = num - 1
    right = num + 1
    arr[num] ^= 1
    
    while 0<=left<len(arr) and 0<=right<len(arr) and arr[left] == arr[right]:
        arr[left] ^= 1
        arr[right] ^= 1
        left -= 1
        right += 1        
    
    return arr

def solution():
    n = int(input())
    arr = list(map(int, input().split()))
    
    k = int(input())
    
    for i in range(k):
        t, num = map(int, input().split())
        if t == 1:
            arr = boy(arr, num)
        elif t == 2:
            arr = girl(arr, num-1)
    
    if len(arr)<=20:
        print(*arr[:len(arr)])
    else:
        for i in range(0, len(arr), 20):
            print(*arr[i : i + 20])
    
solution()