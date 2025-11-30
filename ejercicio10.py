def mcd(a, b):
    while a%b!=0:
        c=b
        b=a%b
        a=c
    return b
print(mcd(24,3))