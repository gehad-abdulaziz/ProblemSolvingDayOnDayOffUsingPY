t= int(input())
listt = list(map(int, input().split()))
lisstabs=[abs(i) for i in listt]
minn= min(lisstabs)
print(minn)
