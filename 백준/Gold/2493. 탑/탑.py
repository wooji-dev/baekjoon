# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

def solution():
    num = int(input())
    tower = list(map(int, input().split()))
    st = []
    ans = [0] * num
    
    for i in range(num):
        while len(st) > 0 and st[-1][1] < tower[i]:
            st.pop()
        
        if st:
            ans[i] = st[-1][0] + 1
        
        st.append((i, tower[i]))
            
    return " ".join(list(map(str, ans)))
print(solution())