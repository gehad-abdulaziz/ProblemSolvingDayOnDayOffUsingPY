t = int(input())

for _ in range(t):
    n = int(input())
    a = input()
    b = input()

    same = True

    for i in range(n):
        if a[i] != b[i]:
            if a[i] == 'R' or b[i] == 'R':
                same = False
                break

    if same:
        print("YES")
    else:
        print("NO")
