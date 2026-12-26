n = int(input())
s = input()
counter = 0
ans = 0
for i in range(n):
    if s[i] == 'x':
        counter += 1
        if counter == 3:
            ans += 1
            counter = 2
    else:
        counter = 0
print(ans)