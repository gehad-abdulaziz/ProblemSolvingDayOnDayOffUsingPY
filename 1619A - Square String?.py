t= int(input())
for _ in range(t):
    s= input()
    HL=s[0:len(s)//2]
    HR=s[len(s)//2:]
    if HL==HR:
        print("YES")
    else:
        print("NO")
