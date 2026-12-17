# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

num = int(input())
arr = set([0])

#               3, 5
#          3+3, 3+5, 5+5
#   3+3+3, 3+3+5, 3+5+5, 5+5+5

def dp(arr, num):
    flag = 0
    
    while True:
        if min(arr) > num: 
            return -1
            
        flag += 1
        new_arr = set()
        
        for i in arr:
            if i + 3 == num or i + 5 == num:
                return flag
            new_arr.add(i+3)
            new_arr.add(i+5)
        arr = new_arr
        
print(dp(arr, num))    