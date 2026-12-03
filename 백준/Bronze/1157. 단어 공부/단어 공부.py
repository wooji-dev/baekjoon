# 입력부터 출력까지 직접 작성해 보세요.
str = input().upper()
lis = list(str)
dict = {}

for c in lis:
    if c in dict:
        dict[c] += 1
    else:
        dict[c] = 1

# 등장 횟수가 많은 순서로 정렬
ranked = sorted(dict.items(), key=lambda item: item[1], reverse=True)

# 서로 다른 문자가 2개 이상일 때만 두 번째 항목 확인
if len(ranked) >= 2 and ranked[0][1] == ranked[1][1]:
    print('?')
else:
    print(ranked[0][0])
