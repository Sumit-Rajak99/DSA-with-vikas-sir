def rec(s,n):
    if s==n:
        return
    print(s,end=" ")
    return rec(s+1,n)
rec(1,11)