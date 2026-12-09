# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

words = []
max_len = 0
answer = ''

while True:
    word = input().strip()
       
    if word == "": 
        break
    
    max_len = max(max_len, len(word))
    words.append(list(word))
    
for i in range(max_len):
    for j in range(len(words)):
        cur_len = len(words[j])
        if i < cur_len:
            answer += words[j][i]

print(answer)