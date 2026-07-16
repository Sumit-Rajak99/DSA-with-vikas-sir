# num = int(input("Enter any number: "))

# rv = 1

# for i in range(1,num+1):
#     rv = rv * i
#     print(rv,end=" ")
    
def fact(n):
    if n==1:
        return 1
    return n*fact(n-1)
    
print(fact(5))    
        