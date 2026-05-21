def fun(*a):
    i=0
    s=0
    while i<len(a):
        if i%2==0:
            s+=a[i]
        i+=1
    print(s)
fun(10,20,30)