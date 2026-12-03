# 입력부터 출력까지 직접 작성해 보세요.
import sys
input = sys.stdin.readline

n, w_len = map(int, input().split())
words = [input().strip() for _ in range(n)]
new_words = list(filter(lambda x : len(x) >= w_len, words))
dict = {}

for i in new_words:
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1

# 1. 단어 횟수 체크
# 2. 단어 길이
# 3. 사전
dict = sorted(dict.items(), key=lambda item: (- item[1], - len(item[0]), item[0] ))

for i in dict:
    print(i[0])

