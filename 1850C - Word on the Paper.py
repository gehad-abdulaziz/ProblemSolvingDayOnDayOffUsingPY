t= int(input())
for _ in range (t):
    stirngg= []
    for i in range ( 8):
        c=input()
        for j in range ( 8):
            if c[j]!= '.':
                stirngg.append(c[j])
    print(''.join(stirngg))
