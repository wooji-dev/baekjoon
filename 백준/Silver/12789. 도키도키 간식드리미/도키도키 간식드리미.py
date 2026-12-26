# 입력부터 출력까지 직접 작성해 보세요.
import sys
from collections import deque
input = sys.stdin.readline

def solution():
    num = int(input())
    dq = deque(list(map(int, input().split())))
    st = deque([])
    cur = 1
    
    while len(dq) > 0:
        nxt = dq.popleft()
            
        if nxt != cur:
            if len(st) > 0:
                if st[0] == cur:
                    st.popleft()
                    cur += 1
                    dq.appendleft(nxt)
                elif st[0] > nxt:
                    st.appendleft(nxt)
                else:
                    return "Sad"      
            else:
                st.appendleft(nxt)    
        else:
            cur += 1
            
    for i in st:
        if i != cur:
            return "Sad"
        else:
            cur += 1
              
    return "Nice"
    
print(solution())