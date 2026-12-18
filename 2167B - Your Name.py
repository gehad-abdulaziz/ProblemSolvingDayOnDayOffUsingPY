t= int(input())
for _ in range (t):
    x=int(input())
    s1, s2 = input().split()
    sorted_s1=sorted(s1)
    sorted_s2=sorted(s2)
    if sorted_s1 == sorted_s2:
        print("YES")        
    else:
        print("NO")
