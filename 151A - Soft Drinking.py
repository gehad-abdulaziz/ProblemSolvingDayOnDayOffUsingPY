n, k, l, c, d, p, nl, np = map(int,input().split())
hmtnl=k*l/nl
hmtsalt=p/np
hmtli=c*d
get_min=min(hmtnl , hmtsalt , hmtli)
print(int(get_min/n))
