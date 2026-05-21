def fun7(*a):
    print(sum(a))
    i=0;s=0;
    while i<len(a):
        if a[i]%2:
            s+=a[i]
        i+=1
    print(s)
fun7(1,3,6,7,20,13)